"""Bayesian optimization of our version of GTM's hyperparameters with Optuna, on the three logs of the GTM paper's
hyperparameter search (2013-cp, 2012, Sepsis) and BPIC14_f (see bo_common.ALL_LOGS; --logs chooses fewer).

One JOINT study: every trial runs the same hyperparameters on all the logs with --seeds seeds each (default 3,
seeds trial * seeds ... trial * seeds + seeds - 1), and is scored on the mean over the logs of each log's mean score
over its seeds. Several seeds per trial make the score of a setting less noisy (one run of a setting varies by
1-2.5 points). A log's score is GTM's objective (0-100) of the
returned tree on the full log, as in the GTM paper's search (which ran one study per log instead). Each run has a 60-second time limit and a stagnation limit of 50 generations.

Our version of GTM (src/) is run in every trial; only its hyperparameters change.

Search space (see bo_common.SPACE):
    population_size 20-60, elite_rate / random_creation_rate / tournament_rate 0-1 each (scaled to sum to 1, as in
    the paper), tournament_size 0.10-0.30, log_filtering (initial sampling rate) 0-0.10,
    tournament_mutation_rate (mutation probability) 0.01-1.00, crossover_probability 0.00-1.00,
    coverage 0.00-1.00, min_support 0.000-0.010 and the activity floor 0-0.20 (variant filtering, see
    Filtering.filter_eventlog_rates).

Sampler (--sampler): tpe (default) is TPE as in the paper, multivariate (models the parameters together), the first
--startup trials random, "constant liar" so trials that run at the same time do not try nearly the same settings,
fixed sampler seed. gp is Optuna's GPSampler (Gaussian process with log expected improvement; it estimates the noise
of the runs; needs torch).

Parallel: one GTM run per core (all runs of all trials share one pool of that size). A trial has logs x seeds runs
(12 with 4 logs and 3 seeds), so --parallel-trials defaults to round(cores / runs per trial) (at least 1): with
24 cores, 2 trials (24 runs) are in flight, so the cores stay busy while a trial waits for its last runs.

Outputs in results_bo/ (next to this file):
    study.db          the Optuna study (SQLite). Running the same command again resumes it: finished trials are
                      kept, trials that were running when it stopped are run again, and it stops at --n-trials
                      finished trials.
    trials.csv        one row per finished trial: settings (as sampled and the scaled rates), mean score, and per
                      log the mean score and its standard deviation over the seeds, the mean objective on the
                      filtered log, mean generations, mean run time and how many runs the time limit stopped.
    runs.csv          one row per GTM run (logs x seeds per trial).
    run_log.txt       everything printed.
    settings.json     the settings used.

Usage (from the repository root, with the FastTokenBasedReplay package installed):
    python tests/bayesian_optimization/run_bo.py          (logs read from GNN/GNN_training/event_logs/test)
    python tests/bayesian_optimization/run_bo.py --n-trials 400 --parallel-trials 4
    python tests/bayesian_optimization/run_bo.py --n-trials 3 --startup 2 --time-limit 20   # quick test
Then: check_top.py (rerun the best settings with 11 seeds) and plot_bo.py (figures).
"""
import argparse
import json
import math
import statistics
import os
import sys
import threading
import time
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bo_common as C  # noqa: E402

C.limit_threads()  # inherited by the worker processes

import warnings  # noqa: E402
import optuna  # noqa: E402

LOG_KEYS = ("score", "score_sd", "filtered_objective", "generations", "time_s", "stopped_by_time")


def trial_fields():
    return (["trial", "seeds", "status", "score", "started", "finished", "duration_s"] + C.PARAMS
            + ["elite_rate_scaled", "random_creation_rate_scaled", "tournament_rate_scaled"]
            + [f"{log}_{k}" for log in C.LOGS for k in LOG_KEYS])
RUN_FIELDS = (["trial", "log", "seed", "status", "score", "filtered_objective", "generations", "time_s",
               "stopped_by", "error"] + C.PARAMS)


class Tee:
    def __init__(self, path):
        self.file = open(path, "a", encoding="utf-8")
        self.stdout = sys.stdout

    def write(self, s):
        self.stdout.write(s)
        self.file.write(s)
        self.file.flush()

    def flush(self):
        self.stdout.flush()
        self.file.flush()


def suggest(trial):
    p = {}
    for name, (lo, hi, kind) in C.SPACE.items():
        p[name] = trial.suggest_int(name, lo, hi) if kind == "int" else trial.suggest_float(name, lo, hi)
    return p


def main():
    ap = argparse.ArgumentParser(description="Bayesian optimization of GTM (our version) with Optuna.")
    ap.add_argument("--logs-dir", default=os.path.join(C.ROOT, "GNN", "GNN_training", "event_logs", "test"),
                    help="folder with the .xes files of the BO's logs (bo_common.LOGS)")
    ap.add_argument("--out-dir", default=os.path.join(HERE, "results_bo"))
    ap.add_argument("--n-trials", type=int, default=400, help="finished trials to reach (default 400)")
    ap.add_argument("--startup", type=int, default=40, help="random trials before TPE takes over (default 40)")
    ap.add_argument("--time-limit", type=float, default=60, help="seconds per GTM run (default 60)")
    ap.add_argument("--stagnation-limit", type=int, default=50)
    ap.add_argument("--logs", nargs="+", choices=list(C.ALL_LOGS), default=list(C.ALL_LOGS),
                    help="the BO's logs (default all four: 2013-cp 2012 Sepsis BPIC14_f; the paper's: 2013-cp 2012 Sepsis)")
    ap.add_argument("--seeds", type=int, default=3, help="seeds per log in every trial (default 3)")
    ap.add_argument("--parallel-trials", type=int, default=0,
                    help="trials at the same time (default: round(cores / (logs x seeds)), at least 1)")
    ap.add_argument("--sampler-seed", type=int, default=0)
    ap.add_argument("--sampler", choices=("tpe", "gp"), default="tpe",
                    help="tpe: multivariate TPE with constant liar (default, as the GTM paper); gp: Optuna's GPSampler "
                         "(Gaussian process, models the noise; needs torch, and Optuna >= 5.0 for running trials)")
    ap.add_argument("--study-name", default="gtm_bo")
    args = ap.parse_args()
    args.logs_dir = os.path.abspath(args.logs_dir)
    os.makedirs(args.out_dir, exist_ok=True)
    sys.stdout = Tee(os.path.join(args.out_dir, "run_log.txt"))

    earlier_logs = C.logs_of(args.out_dir, args.logs)
    if sorted(earlier_logs) != sorted(args.logs):
        sys.exit(f"{args.out_dir} holds a study on the logs {earlier_logs}; use another --out-dir")
    C.set_logs(args.logs)
    print(f"logs: {', '.join(C.LOGS)}")
    for name, file in C.LOGS.items():
        if not os.path.exists(os.path.join(args.logs_dir, file)):
            sys.exit(f"missing log {name}: {os.path.join(args.logs_dir, file)}")
    import FastTokenBasedReplay  # noqa: F401  (fail early if the package is not installed)

    cores, usable = C.physical_cores()
    runs_per_trial = len(C.LOGS) * args.seeds
    parallel = args.parallel_trials or max(1, round(cores / runs_per_trial))
    print(f"\n=== {time.strftime('%Y-%m-%d %H:%M:%S')}  {usable} usable vCPUs, {cores} cores -> {cores} GTM runs at a "
          f"time; {runs_per_trial} runs per trial ({len(C.LOGS)} logs x {args.seeds} seeds), {parallel} trials at a time")
    settings = {k: v for k, v in vars(args).items()}
    settings.update(space=C.SPACE, objective=C.OBJECTIVE, logs=C.LOGS, parallel_trials_used=parallel,
                    physical_cores=cores)
    with open(os.path.join(args.out_dir, "settings.json"), "w") as fh:
        json.dump(settings, fh, indent=2)

    warnings.filterwarnings("ignore", category=optuna.exceptions.ExperimentalWarning)
    optuna.logging.set_verbosity(optuna.logging.WARNING)
    storage = optuna.storages.RDBStorage(f"sqlite:///{os.path.join(args.out_dir, 'study.db')}",
                                         engine_kwargs={"connect_args": {"timeout": 120}})
    if args.sampler == "gp":
        try:
            import torch  # noqa: F401  (GPSampler needs it; without it every trial would fail)
        except ImportError:
            sys.exit("--sampler gp needs torch: pip install torch --index-url https://download.pytorch.org/whl/cpu")
        sampler = optuna.samplers.GPSampler(n_startup_trials=args.startup, seed=args.sampler_seed)
    else:
        sampler = optuna.samplers.TPESampler(n_startup_trials=args.startup, multivariate=True, constant_liar=True,
                                             seed=args.sampler_seed)
    print(f"sampler: {args.sampler} (Optuna {optuna.__version__})")
    study = optuna.create_study(study_name=args.study_name, storage=storage, sampler=sampler, direction="maximize",
                                load_if_exists=True)

    # trials that were running when an earlier run stopped: mark them failed and run their settings again
    for t in study.get_trials(deepcopy=False, states=(optuna.trial.TrialState.RUNNING,)):
        storage.set_trial_state_values(t._trial_id, optuna.trial.TrialState.FAIL)
        study.enqueue_trial(t.params)
        print(f"trial {t.number} was interrupted earlier: it is run again")

    def finished():
        return len(study.get_trials(deepcopy=False, states=(optuna.trial.TrialState.COMPLETE,)))

    done = finished()
    print(f"{done} of {args.n_trials} trials finished so far")
    if done >= args.n_trials:
        print("nothing to do")
        return

    lock = threading.Lock()
    pool = ProcessPoolExecutor(max_workers=cores, mp_context=mp.get_context("spawn"))

    def objective(trial):
        p = suggest(trial)
        seeds = [trial.number * args.seeds + k for k in range(args.seeds)]
        started = time.time()
        tasks = [dict(log=log, params=p, seed=seed, logs_dir=args.logs_dir, time_limit=args.time_limit,
                      stagnation_limit=args.stagnation_limit)
                 for log in C.LOGS for seed in seeds]
        results = list(pool.map(C.run_one, tasks))
        ok = all(r["status"] == "ok" for r in results)
        per_log = {}
        for log in C.LOGS:
            rs = [r for r in results if r["log"] == log and r["status"] == "ok"]
            if not rs:
                per_log[log] = {}
                continue
            sc = [r["score"] for r in rs]
            per_log[log] = {"score": round(statistics.mean(sc), 4),
                            "score_sd": round(statistics.pstdev(sc), 4),
                            "filtered_objective": round(statistics.mean(fo), 4) if (fo := [
                                r["filtered_objective"] for r in rs if r["filtered_objective"] != ""]) else "",
                            "generations": round(statistics.mean(r["generations"] for r in rs), 1),
                            "time_s": round(statistics.mean(r["time_s"] for r in rs), 2),
                            "stopped_by_time": sum(r["stopped_by"] == "time" for r in rs)}
        score = statistics.mean(per_log[log]["score"] for log in C.LOGS) if ok else float("nan")
        for log in C.LOGS:
            for k, v in per_log[log].items():
                trial.set_user_attr(f"{log}_{k}", v)
        elite, rand_rate, tour = C.normalized_rates(p)
        row = dict(trial=trial.number, seeds=f"{seeds[0]}-{seeds[-1]}", status="ok" if ok else "error",
                   score=round(score, 4) if ok else "", started=time.strftime("%H:%M:%S", time.localtime(started)),
                   finished=time.strftime("%H:%M:%S"), duration_s=round(time.time() - started, 1),
                   elite_rate_scaled=round(elite, 4), random_creation_rate_scaled=round(rand_rate, 4),
                   tournament_rate_scaled=round(tour, 4), **p)
        for log in C.LOGS:
            for k in LOG_KEYS:
                row[f"{log}_{k}"] = per_log[log].get(k, "")
        with lock:
            C.append_rows(os.path.join(args.out_dir, "trials.csv"), trial_fields(), [row])
            C.append_rows(os.path.join(args.out_dir, "runs.csv"), RUN_FIELDS,
                          [dict(trial=trial.number, **p, **r) for r in results])
            n = finished() + 1
            try:
                best = study.best_value
            except ValueError:
                best = float("nan")
            if ok:
                best = max(best, score) if not math.isnan(best) else score
            logs_txt = "  ".join(f"{log} {per_log[log].get('score', float('nan')):.2f}"
                                 f"\u00b1{per_log[log].get('score_sd', float('nan')):.2f}"
                                 f" ({per_log[log].get('generations', '?')} gens)" for log in C.LOGS)
            errors = "; ".join(sorted({r["error"] for r in results if r["error"]}))
            print(f"[{time.strftime('%H:%M:%S')}] trial {trial.number:4d} ({n}/{args.n_trials}): "
                  f"{'score %.3f' % score if ok else 'ERROR ' + errors}  |  {logs_txt}  |  best {best:.3f}", flush=True)
        return score

    def stop_when_done(study_, trial_):
        if finished() >= args.n_trials:
            study_.stop()

    try:
        study.optimize(objective, n_trials=None, n_jobs=parallel, callbacks=[stop_when_done], catch=(Exception,),
                       gc_after_trial=False)
    finally:
        pool.shutdown(wait=True, cancel_futures=True)
    best = study.best_trial
    print(f"\nDone: {finished()} trials. Best trial {best.number}: score {best.value:.3f}")
    for k, v in best.params.items():
        print(f"  {k}: {v}")
    print("Next: python tests/bayesian_optimization/check_top.py")


if __name__ == "__main__":
    main()
