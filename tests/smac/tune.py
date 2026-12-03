"""Standalone tuning of our version of GTM (src/) with SMAC3: one study per search space
(tests/smac/spaces/<space>.json). Nothing from earlier studies is used: no reference setting and no starting
incumbent.

The setting in best_parameters.csv is the restricted study tests/smac/results_lv_restricted, which ran as
tune_lv.py with the version of 1 Dec 2026 (first population from samples of the variants of the whole log L, repeats
replaced by mutations, "B_Lvariants"); the baseline then switched to samples of L_f with repeats kept
(tests/final/results_benchmark_first_population). Running this script again tunes the current code.

1. Trials. A trial is one setting with one seed on all 5 tuning logs (2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f):
   5 GTM runs (60 s, stagnation limit 50), each scored with GTM's objective on the full log. Its cost is the mean of
   the 5 per-log costs, so every log counts the same:
       per-log cost = (zero point of the log - objective) / unit of the log, between -3 and +3 (--cost-cap)
   A run that fails costs +3.
2. Start phase. The first --n-start trials (default 100) are settings spread over the whole space (Sobol), all with
   the same seed. They fix each log's zero point and unit: the better half of the log's start-phase runs, its median
   as the zero point and its standard deviation as the unit (at least --sd-floor objective points). So cost 0 = a
   typical good run of that log, -1 = one spread better. The zero points and units are then fixed for the whole
   study (normalization.json), and the start-phase trials are given to SMAC with these costs.
3. Search. SMAC (algorithm configuration facade: random forest, expected improvement, half of the new settings at
   random) proposes settings; racing over seeds: a new setting first gets one seed; it gets more seeds (up to
   --max-seeds, default 6 = 30 runs) only while it keeps up with the incumbent on the same seeds. --n-trials trials in
   total (default 1000 = 5,000 GTM runs, start phase included).
4. Check. The shortlist: the --check-top settings (default 5) with the lowest mean cost among those with at least
   --min-seeds seeds (default 3), plus the incumbent. Each is run again with --check-seeds new seeds (default 11:
   5000-5010) on the 5 tuning logs, with the pm4py metrics on the full log. The chosen setting has the lowest mean
   cost over these runs; if others are within --tie (default 0.2 cost units) of it, the most consistent of them
   (share of runs with F1 >= --threshold, default 0.85) is chosen.

Search spaces (tests/smac/spaces/*.json): [min, max] per hyperparameter, ["log"] as third entry for a log scale.
EliteCount, RandomCount and TournamentSize are searched as shares of the population, so that EliteCount +
RandomCount <= PopulationSize and 2 <= TournamentSize <= PopulationSize always hold:
    EliteCount = round(elite_share * PopulationSize)
    RandomCount = round(random_share * (PopulationSize - EliteCount))
    TournamentSize = 2 + round(tournament_share * (PopulationSize - 2))
    full         the given ranges (A_ext's)
    restricted   around the good runs of an earlier SMAC study (wider edges)
    custom       Daniel's own ranges
    random       the final tuning's ranges (Daniel's, 3 Dec 2026): restricted with population 20-50, tournament share
                 0.2-1, mutation 0.6-1, crossover 0-0.5; GTM's random choice
    gnn          GTM with the GNN choosing the mutations: random's ranges plus the GNN chooser's temperature gnn_tau
                 and exploration share gnn_eps (src/gnn/chooser.GNNChooser)
A space file may also search gnn_tau and gnn_eps, and set the chooser's other columns under "fixed" ("chooser":
"gnn", "gnn_model": the weights, "gnn_scope"); those columns then go into every run, runs.csv and
best_parameters_bo.csv. Without them GTM's random choice runs, as before.

Outputs (--out-dir, default tests/smac/results_tune_<space>; the 1 Dec 2026 studies are results_lv_<space>):
    runs.csv                 every tuning run (setting, seed, log, objective, generations, time, first population)
    trials.csv               every trial given to SMAC: setting, seed, cost, per-log cost and objective
    normalization.json       each log's zero point and unit (fixed after the start phase)
    smac/                    SMAC's state (to resume)
    configs.csv              every setting: seeds, mean cost, the incumbent and the shortlist marked
    check_runs.csv           the check's runs; check_summary.csv the shortlist's results
    best_parameters_bo.csv   the chosen setting (format of best_parameters.csv); incumbent_parameters.csv SMAC's
    settings.json            the study (so run_validation.py and run_convergence.py can use this folder as a version)
    summary.md               space, zero points, shortlist and chosen setting; a warning for values at a range's edge
Resumable: running the same command again continues (finished runs are kept; trials that were going are finished).

Usage (from the repository root):
    python tests/smac/tune.py --space full
    python tests/smac/tune.py --space restricted
    python tests/smac/tune.py --space custom
"""
import argparse
import json
import os
import statistics
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import smac_common as S  # noqa: E402  (tuning logs, full space, Pool, run_task, counts, SMAC state)
C = S.C

NAMES = list(S.SPACE)  # the searched hyperparameters: GTM's 10, plus the chooser's if the space names them (main)
INT_NAMES = {"population_size"}
CHECK_SEED_START = 5000
INFO_FIELDS = ["stopped_by", "tree_nodes", "tree_depth", "chooser_seconds"]   # since 3 Dec 2026
CHECK_FIELDS = (["key", "config_id", "seed", "log", "status", "score", "filtered_objective", "f1", "fitness",
                 "precision", "simplicity", "generalization", "generations", "time_s", "first_inductive",
                 "first_repeats", "error", "finished"] + INFO_FIELDS)


def run_fields():
    return (["key", "config_id", "seed", "log", "status", "score", "filtered_objective", "generations", "time_s",
             "first_inductive", "first_repeats", "error", "finished"] + NAMES
            + ["elite_count", "random_count", "tournament_size"] + INFO_FIELDS)


# ------------------------------------------------------------------------------------------------ space
def load_space(path):
    """(description, space, fixed): space = {name: (min, max, log)} for GTM's 10 hyperparameters and the chooser's
    searched ones (gnn_tau, gnn_eps, optional); fixed = the chooser's fixed columns ("fixed": {"chooser": "gnn",
    "gnn_model": ..., "gnn_scope": ...}; none: GTM's random choice)."""
    with open(path, encoding="utf-8") as fh:
        raw = json.load(fh)
    unknown = [k for k in raw if k not in S.FULL_SPACE and k not in ("description", "fixed")]
    if unknown:
        sys.exit(f"{path}: unknown entries {unknown} (allowed: {list(S.FULL_SPACE)}, description, fixed)")
    space = {}
    for name in list(S.SPACE) + [n for n in S.CHOOSER_SPACE if n in raw]:
        v = raw.get(name)
        if not isinstance(v, list) or len(v) not in (2, 3):
            sys.exit(f"{path}: {name} needs [min, max] (or [min, max, \"log\"]), not {v!r}")
        lo, hi = float(v[0]), float(v[1])
        log = len(v) == 3 and v[2] == "log"
        full_lo, full_hi, _ = S.FULL_SPACE[name]
        if not lo < hi:
            sys.exit(f"{path}: {name} min {lo} must be below max {hi}")
        if lo < full_lo or hi > full_hi:
            sys.exit(f"{path}: {name} [{lo}, {hi}] goes outside what the code allows [{full_lo}, {full_hi}]")
        if log and lo <= 0:
            sys.exit(f"{path}: {name} on a log scale needs min > 0")
        space[name] = (lo, hi, log)
    fixed = raw.get("fixed") or {}
    bad = [k for k in fixed if k not in S.CHOOSER_COLS or k in space]
    if bad:
        sys.exit(f"{path}: fixed may only set the chooser's columns that are not searched ({S.CHOOSER_COLS}), not {bad}")
    searched = [n for n in S.CHOOSER_SPACE if n in space]
    if searched and str(fixed.get("chooser", "")).lower() != "gnn":
        sys.exit(f"{path}: {searched} are the GNN chooser's; fixed needs \"chooser\": \"gnn\" and its \"gnn_model\"")
    if str(fixed.get("chooser", "")).lower() == "gnn":
        model = fixed.get("gnn_model") or ""
        if not os.path.exists(model if os.path.isabs(model) else os.path.join(S.ROOT, model)):
            sys.exit(f"{path}: the GNN's weights {model!r} do not exist (export them with GNN/export.py)")
    return raw.get("description", ""), space, fixed


def config_space(space, seed):
    from ConfigSpace import ConfigurationSpace, Float, Integer
    cs = ConfigurationSpace(seed=seed)
    cs.add([Integer(n, (int(lo), int(hi)), log=log) if n in INT_NAMES else Float(n, (lo, hi), log=log)
            for n, (lo, hi, log) in space.items()])
    return cs


def params_of(config):
    return {n: (int(config[n]) if n in INT_NAMES else float(config[n])) for n in NAMES}


def key_of(params):
    """The same setting gets the same key (runs.csv is the cache of finished runs)."""
    return "|".join(f"{params[n]:.10g}" for n in NAMES)


def make_task(args, log, params, seed, metrics=False):
    folder, file = S.TUNING_LOGS[log]
    return dict(log=log, file=file, logs_dir=os.path.join(args.event_logs_dir, folder), space=params,
                params=S.counts(params, args.fixed),
                seed=seed, time_limit=args.time_limit, stagnation_limit=args.stagnation_limit,
                pm4py_metrics=metrics, eval_timeout=args.eval_timeout)


# ------------------------------------------------------------------------------------------------ costs
def normalization(args, runs):
    """Per log: zero point and unit from the better half of the start-phase runs."""
    norm = {"cost_cap": args.cost_cap, "sd_floor": args.sd_floor, "n_start": args.n_start, "logs": {}}
    for lg in args.logs:
        scores = sorted((float(r["score"]) for r in runs if r["log"] == lg and r["status"] == "ok"
                         and r.get("score") not in (None, "")), reverse=True)
        if len(scores) < 4:
            sys.exit(f"start phase: only {len(scores)} finished runs on {lg}; cannot set its zero point")
        better = scores[:(len(scores) + 1) // 2]
        sd = statistics.stdev(better)
        norm["logs"][lg] = {"runs": len(scores), "zero": statistics.median(better), "sd_better_half": sd,
                            "unit": max(sd, args.sd_floor), "best": scores[0], "median_all": statistics.median(scores)}
    return norm


def run_cost(norm, log, row):
    cap = norm["cost_cap"]
    if row is None or row.get("status") not in ("ok", "eval_timeout") or row.get("score") in (None, ""):
        return cap
    n = norm["logs"][log]
    return min(max((n["zero"] - float(row["score"])) / n["unit"], -cap), cap)


# ------------------------------------------------------------------------------------------------ tuning
class Trial:
    def __init__(self, info, args, cache):
        self.info, self.seed = info, int(info.seed) % (2 ** 31)
        self.params = params_of(info.config)
        self.key = key_of(self.params)
        self.results = {lg: cache[(self.key, self.seed, lg)] for lg in args.logs if (self.key, self.seed, lg) in cache}
        self.todo = [lg for lg in args.logs if lg not in self.results]

    def complete(self, args):
        return all(lg in self.results for lg in args.logs)


def tune(args, space, run=True):
    from smac import AlgorithmConfigurationFacade as ACF, Scenario
    from smac.initial_design import SobolInitialDesign
    from smac.runhistory.dataclasses import TrialValue
    from smac.runhistory.enumerations import StatusType
    from smac.runhistory.dataclasses import TrialInfo

    cs = config_space(space, args.seed)
    S.restore_state(args)
    scenario = Scenario(cs, name="smac", output_directory=args.out_dir, deterministic=False, n_trials=10 ** 9,
                        seed=args.seed, crash_cost=args.cost_cap)
    smac = ACF(scenario, target_function=lambda config, seed: 0.0,
               intensifier=ACF.get_intensifier(scenario, max_config_calls=args.max_seeds),
               initial_design=SobolInitialDesign(scenario, n_configs=args.n_start, max_ratio=1.0),
               logging_level=40, overwrite=False)
    rh = smac.runhistory
    runs_path, trials_path = os.path.join(args.out_dir, "runs.csv"), os.path.join(args.out_dir, "trials.csv")
    norm_path = os.path.join(args.out_dir, "normalization.json")
    cache = {(r["key"], int(r["seed"]), r["log"]): r for r in C.read_csv(runs_path)}
    norm = json.load(open(norm_path)) if os.path.exists(norm_path) else None
    told = sum(1 for v in rh._data.values() if v.status != StatusType.RUNNING)
    active = [Trial(TrialInfo(config=rh.get_config(k.config_id), instance=k.instance, seed=k.seed, budget=k.budget),
                    args, cache) for k, v in rh._data.items() if v.status == StatusType.RUNNING]
    if norm is None and told:
        sys.exit(f"{norm_path} is missing but SMAC already has {told} finished trials; start a new --out-dir")
    if not run:
        return smac, norm
    print(f"SMAC: {told} trials finished before ({len(active)} to finish), {args.n_trials} in total "
          f"({args.n_start} in the start phase); at most {args.max_seeds} seeds per setting", flush=True)
    trial_fields = (["config_id", "seed", "phase", "cost"] + [f"cost_{lg}" for lg in args.logs]
                    + [f"score_{lg}" for lg in args.logs] + ["told"] + NAMES)
    pool = S.Pool(args)
    queue = []  # (trial, log)

    def add(trial):
        active.append(trial)
        queue.extend((trial, lg) for lg in trial.todo)

    for t in active:
        queue.extend((t, lg) for lg in t.todo)

    def tell(trial, phase):
        nonlocal told
        costs = {lg: run_cost(norm, lg, trial.results[lg]) for lg in args.logs}
        cost = statistics.mean(costs.values())
        ok = all(trial.results[lg].get("status") == "ok" for lg in args.logs)
        smac.tell(trial.info, TrialValue(cost=cost, status=StatusType.SUCCESS if ok else StatusType.CRASHED,
                                         time=sum(float(trial.results[lg].get("time_s") or 0) for lg in args.logs)))
        told += 1
        cid = rh.get_config_id(trial.info.config)
        C.append_rows(trials_path, trial_fields, [dict(
            config_id=cid, seed=trial.seed, phase=phase, cost=round(cost, 4),
            told=time.strftime("%Y-%m-%d %H:%M:%S"), **trial.params,
            **{f"cost_{lg}": round(c, 4) for lg, c in costs.items()},
            **{f"score_{lg}": trial.results[lg].get("score", "") for lg in args.logs})])
        inc = smac.intensifier.get_incumbent()
        inc_txt = (f"incumbent {rh.get_config_id(inc)} ({rh.get_cost(inc):+.2f}, {len(rh.get_trials(inc))} seeds)"
                   if inc is not None else "no incumbent yet")
        print(f"[{time.strftime('%H:%M:%S')}] trial {told}/{args.n_trials} setting {cid} seed {trial.seed}: cost "
              f"{cost:+.2f} (" + " ".join(f"{lg} {c:+.1f}" for lg, c in costs.items()) + f") | {inc_txt}",
              flush=True)

    def run_until(stop):
        """Runs the queue; calls finished(trial) when all its runs are in. stop() ends the loop."""
        while not stop():
            while queue and pool.has_room(make_task(args, queue[0][1], queue[0][0].params, queue[0][0].seed)):
                trial, lg = queue.pop(0)
                task = make_task(args, lg, trial.params, trial.seed)
                task["trial"] = trial
                pool.submit(task)
            if not pool.running:
                return
            for task, res in pool.wait_one():
                trial = task["trial"]
                row = dict(res, key=trial.key, config_id=rh.get_config_id(trial.info.config), seed=trial.seed,
                           log=task["log"], finished=time.strftime("%Y-%m-%d %H:%M:%S"), **trial.params,
                           **{k: task["params"][k] for k in ("elite_count", "random_count", "tournament_size")})
                C.append_rows(runs_path, run_fields(), [row])
                cache[(trial.key, trial.seed, task["log"])] = row
                trial.results[task["log"]] = row
                yield trial

    try:
        # ---- start phase: n_start settings spread over the space, one seed; then the zero points
        if norm is None:
            while len(active) < args.n_start and args.n_trials > 0:
                add(Trial(smac.ask(), args, cache))
            S.save_state(smac, args)
            print(f"start phase: {len(active)} settings x {len(args.logs)} logs", flush=True)
            for _ in run_until(lambda: False):
                pass
            if active:
                start_rows = [t.results[lg] for t in active for lg in args.logs if lg in t.results]
                norm = normalization(args, start_rows)
                with open(norm_path, "w") as fh:
                    json.dump(norm, fh, indent=1)
                print("zero points (unit): " + ", ".join(f"{lg} {n['zero']:.2f} ({n['unit']:.2f})"
                                                         for lg, n in norm["logs"].items()), flush=True)
                for t in active:
                    tell(t, "start")
                active.clear()
                S.save_state(smac, args)
        # ---- trials left over from an earlier start (all their runs may already be in runs.csv)
        for t in [t for t in active if t.complete(args)]:
            active.remove(t)
            tell(t, "start" if told < args.n_start else "search")
        if norm is None:
            return smac, norm
        S.save_state(smac, args)

        # ---- search
        def refill():
            asked = False
            while told + len(active) < args.n_trials and sum(len(t.todo) for t in active) < pool.workers + 5:
                t = Trial(smac.ask(), args, cache)
                asked = True
                if t.complete(args):
                    tell(t, "search")
                else:
                    add(t)
            if asked:
                S.save_state(smac, args)

        while True:
            refill()
            if not queue and not pool.running:
                break
            for trial in run_until(lambda: False):
                trial.todo = [lg for lg in args.logs if lg not in trial.results]
                if trial.complete(args) and trial in active:
                    active.remove(trial)
                    tell(trial, "start" if told < args.n_start else "search")
                    S.save_state(smac, args)
                refill()
    finally:
        S.save_state(smac, args)
        pool.close()
    return smac, norm


# ------------------------------------------------------------------------------------------------ check
def shortlist(args, smac):
    rh = smac.runhistory
    inc = smac.intensifier.get_incumbent()
    ranked = sorted((c for c in rh.get_configs() if len(rh.get_trials(c)) >= args.min_seeds), key=rh.get_cost)
    short = ranked[:args.check_top]
    if inc is not None and inc not in short:
        short.append(inc)
    return short


def check(args, smac, norm, short, run=True):
    """Runs the shortlist with new seeds (pm4py metrics too) and chooses the setting."""
    rh = smac.runhistory
    path = os.path.join(args.out_dir, "check_runs.csv")
    seeds = list(range(CHECK_SEED_START, CHECK_SEED_START + args.check_seeds))
    done = {(r["key"], int(r["seed"]), r["log"]) for r in C.read_csv(path) if r["status"] in ("ok", "eval_timeout")}
    todo = []
    for config in short:
        p = params_of(config)
        k = key_of(p)
        for seed in seeds:
            for lg in args.logs:
                if (k, seed, lg) not in done:
                    t = make_task(args, lg, p, seed, metrics=not args.no_metrics)
                    t.update(key=k, config_id=rh.get_config_id(config))
                    todo.append(t)
    if todo and run:
        print(f"check: {len(todo)} runs ({len(short)} settings x {len(seeds)} new seeds x {len(args.logs)} logs)",
              flush=True)
        pool = S.Pool(args)
        try:
            n = 0
            while todo or pool.running:
                while todo and pool.has_room(todo[0]):
                    pool.submit(todo.pop(0))
                for task, res in pool.wait_one():
                    n += 1
                    C.append_rows(path, CHECK_FIELDS, [dict(res, key=task["key"], config_id=task["config_id"],
                                                            seed=task["seed"], log=task["log"],
                                                            finished=time.strftime("%Y-%m-%d %H:%M:%S"))])
                    print(f"  check {n}: setting {task['config_id']} {task['log']} seed {task['seed']}: "
                          f"{res.get('status')} objective {res.get('score', '-')} F1 {res.get('f1', '-')}", flush=True)
        finally:
            pool.close()
    rows = C.read_csv(path)
    out = []
    for config in short:
        k = key_of(params_of(config))
        mine = {}
        for r in rows:  # the last row of a run counts (a rerun after an error)
            if r["key"] == k and int(r["seed"]) in seeds:
                mine[(int(r["seed"]), r["log"])] = r
        costs = [run_cost(norm, lg, mine.get((s, lg))) for s in seeds for lg in args.logs]
        f1s = [float(r["f1"]) if r.get("f1") not in (None, "") else None for r in mine.values()]
        res = dict(config_id=rh.get_config_id(config), seeds_tuning=len(rh.get_trials(config)),
                   cost_tuning=round(rh.get_cost(config), 4), runs=len(mine), cost_check=round(statistics.mean(costs), 4),
                   mean_f1=round(statistics.mean([f for f in f1s if f is not None]), 4) if any(f is not None for f in f1s) else "",
                   consistency=round(sum(1 for f in f1s if f is not None and f >= args.threshold)
                                     / max(len(seeds) * len(args.logs), 1), 4) if not args.no_metrics else "")
        for lg in args.logs:
            sc = [float(r["score"]) for (s, l), r in mine.items() if l == lg and r.get("score") not in (None, "")]
            res[f"objective_{lg}"] = round(statistics.mean(sc), 3) if sc else ""
        res.update(S.as_best_parameters(params_of(config), args.fixed))
        out.append(res)
    best = min(r["cost_check"] for r in out)
    close = [r for r in out if r["cost_check"] <= best + args.tie]
    if args.no_metrics:
        chosen = min(close, key=lambda r: r["cost_check"])
    else:
        chosen = max(close, key=lambda r: (r["consistency"], -r["cost_check"]))
    for r in out:
        r["chosen"] = "yes" if r is chosen else ""
    _write(os.path.join(args.out_dir, "check_summary.csv"), out)
    return out, chosen


def _write(path, rows):
    import csv
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


# ------------------------------------------------------------------------------------------------ outputs
def edges(space, params):
    """Hyperparameters whose value is within 5% of its range from an edge of this space (in the searched units)."""
    import math
    out = []
    for n, (lo, hi, log) in space.items():
        v = params[n]
        if log:
            pos = (math.log(v) - math.log(lo)) / (math.log(hi) - math.log(lo))
        else:
            pos = (v - lo) / (hi - lo)
        full_lo, full_hi, _ = S.FULL_SPACE[n]
        if pos <= 0.05:
            out.append((n, "lower", lo, lo > full_lo))
        elif pos >= 0.95:
            out.append((n, "upper", hi, hi < full_hi))
    return out


def outputs(args, smac, norm, space, description, checked):
    rh = smac.runhistory
    inc = smac.intensifier.get_incumbent()
    short_ids = {r["config_id"] for r in checked[0]} if checked else set()
    rows = []
    for config in rh.get_configs():
        n = len(rh.get_trials(config))
        cid = rh.get_config_id(config)
        rows.append(dict(config_id=cid, seeds=n, mean_cost=round(rh.get_cost(config), 4) if n else "",
                         incumbent="yes" if config == inc else "", shortlist="yes" if cid in short_ids else "",
                         **{f"space_{k}": round(v, 6) for k, v in params_of(config).items()},
                         **S.as_best_parameters(params_of(config), args.fixed)))
    rows.sort(key=lambda r: (-r["seeds"], r["mean_cost"] if r["mean_cost"] != "" else 1e9))
    if rows:
        _write(os.path.join(args.out_dir, "configs.csv"), rows)
    if inc is not None:
        _write(os.path.join(args.out_dir, "incumbent_parameters.csv"), [S.as_best_parameters(params_of(inc), args.fixed)])
    chosen_row = checked[1] if checked else None
    if chosen_row is None and inc is not None and args.skip_check:
        chosen_row = dict(config_id=rh.get_config_id(inc), **S.as_best_parameters(params_of(inc), args.fixed))
    if chosen_row is not None:
        _write(os.path.join(args.out_dir, "best_parameters_bo.csv"),
               [{k: chosen_row[k] for k in S.param_cols(args.fixed, NAMES)}])
    with open(os.path.join(args.out_dir, "settings.json"), "w") as fh:
        json.dump({"logs": list(args.logs), "tuner": "SMAC3 2.4.1 (algorithm configuration facade), standalone",
                   "space": args.space_name,
                   "space_ranges": {n: list(v) for n, v in space.items()}, "fixed": args.fixed,
                   "n_trials": args.n_trials,
                   "unit": "trials", "n_start": args.n_start, "max_seeds": args.max_seeds,
                   "chosen": chosen_row["config_id"] if chosen_row else None,
                   "incumbent": rh.get_config_id(inc) if inc is not None else None}, fh, indent=1)

    trials = C.read_csv(os.path.join(args.out_dir, "trials.csv"))
    lines = [f"# Standalone SMAC tuning of our GTM: space `{args.space_name}`", "", description, "",
             f"{len(trials)} trials of {args.n_trials} (each one setting with one seed on {len(args.logs)} logs), "
             f"{len(rh.get_configs())} settings tried. Cost per log = (zero point - objective) / unit, between "
             f"-{args.cost_cap:g} and +{args.cost_cap:g}; a trial's cost is the mean over the logs (negative = better "
             f"than a typical good run of the start phase).", "",
             "| Hyperparameter | Range | Scale |", "|---|---|---|"]
    for n, (lo, hi, log) in space.items():
        lines.append(f"| {n} | {lo:g} - {hi:g} | {'log' if log else 'linear'} |")
    if args.fixed:
        lines += ["", "Fixed: " + ", ".join(f"{k} = {v}" for k, v in args.fixed.items())]
    if norm:
        lines += ["", f"Zero points and units from the start phase ({norm['n_start']} settings, one seed):", "",
                  "| Log | Runs | Best | Median (all) | Zero point | Unit |", "|---|---|---|---|---|---|"]
        for lg, n in norm["logs"].items():
            lines.append(f"| {lg} | {n['runs']} | {n['best']:.2f} | {n['median_all']:.2f} | {n['zero']:.2f} | "
                         f"{n['unit']:.2f} |")
    if inc is not None:
        lines += ["", f"SMAC's incumbent: setting {rh.get_config_id(inc)}, mean cost {rh.get_cost(inc):+.3f} over "
                      f"{len(rh.get_trials(inc))} seeds."]
    if checked:
        out, chosen = checked
        lines += ["", f"## Check: the shortlist with {args.check_seeds} new seeds "
                      f"({CHECK_SEED_START}-{CHECK_SEED_START + args.check_seeds - 1})", "",
                  "| Setting | Seeds (tuning) | Cost (tuning) | Cost (check) | Mean F1 | Consistency | "
                  + " | ".join(args.logs) + " | |", "|" + "---|" * (7 + len(args.logs))]
        for r in sorted(out, key=lambda r: r["cost_check"]):
            lines.append(f"| {r['config_id']} | {r['seeds_tuning']} | {r['cost_tuning']:+.3f} | {r['cost_check']:+.3f} "
                         f"| {r['mean_f1']} | {r['consistency']} | "
                         + " | ".join(str(r[f'objective_{lg}']) for lg in args.logs)
                         + f" | {'**chosen**' if r['chosen'] else ''} |")
        lines += ["", f"Chosen (lowest check cost; within {args.tie} of it the most consistent): setting "
                      f"{chosen['config_id']}", "", "| Hyperparameter | Value |", "|---|---|"]
        for k in S.param_cols(args.fixed, NAMES):
            lines.append(f"| {k} | {chosen[k]} |")
        cfg = [c for c in rh.get_configs() if rh.get_config_id(c) == chosen["config_id"]][0]
        mine = [r for r in C.read_csv(os.path.join(args.out_dir, "check_runs.csv"))
                if r["key"] == key_of(params_of(cfg)) and r.get("time_s") not in (None, "")]
        spent = [float(r["chooser_seconds"]) for r in mine if r.get("chooser_seconds") not in (None, "")]
        if spent:   # the GNN chooser's time inside the runs' 60 s
            lines += ["", f"The chooser's share of the run time (chosen setting, check runs): "
                          f"{100 * sum(spent) / sum(float(r['time_s']) for r in mine):.1f} %"]
        nodes = [float(r["tree_nodes"]) for r in mine if r.get("tree_nodes") not in (None, "")]
        if nodes:
            lines += ["", f"Final trees (chosen setting, check runs): {statistics.mean(nodes):.0f} nodes on average, "
                          f"at most {max(nodes):.0f}; depth at most "
                          f"{max(float(r['tree_depth']) for r in mine if r.get('tree_depth') not in (None, '')):.0f}"]
        warn = edges(space, params_of(cfg))
        if warn:
            lines += ["", "**At the edge of the space** (within 5% of the range):", ""]
            for n, side, bound, narrowed in warn:
                lines.append(f"- {n} at the {side} edge ({bound:g})" + (
                    ": this edge is narrower than the full space, so it may have been too tight" if narrowed else
                    " (also the edge of the full space)"))
        else:
            lines += ["", "No value of the chosen setting is at the edge of the space."]
    with open(os.path.join(args.out_dir, "summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


# ------------------------------------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description="Standalone SMAC tuning of our GTM for one search space.")
    ap.add_argument("--space", default="full",
                    help="full, restricted, custom (tests/smac/spaces/<name>.json) or the path of a space file")
    ap.add_argument("--out-dir", default=None, help="default tests/smac/results_tune_<space>")
    ap.add_argument("--event-logs-dir", default=os.path.join(S.ROOT, "GNN", "GNN_training", "event_logs"),
                    help="folder with test/ and bo_candidates/")
    ap.add_argument("--logs", nargs="+", default=list(S.TUNING_LOGS), help=f"tuning logs (default {list(S.TUNING_LOGS)})")
    ap.add_argument("--n-trials", type=int, default=1000, help="trials in total, start phase included (default 1000)")
    ap.add_argument("--n-start", type=int, default=100, help="start-phase trials (default 100)")
    ap.add_argument("--max-seeds", type=int, default=6, help="most seeds of one setting (default 6)")
    ap.add_argument("--cost-cap", type=float, default=3.0, help="largest |cost| of one run (default 3)")
    ap.add_argument("--sd-floor", type=float, default=0.25, help="smallest unit of a log (objective points; 0.25)")
    ap.add_argument("--check-top", type=int, default=5, help="settings on the shortlist besides the incumbent (5)")
    ap.add_argument("--min-seeds", type=int, default=3, help="seeds a setting needs for the shortlist (default 3)")
    ap.add_argument("--check-seeds", type=int, default=11, help="new seeds of the check (default 11: 5000-5010)")
    ap.add_argument("--tie", type=float, default=0.2, help="cost units within which consistency decides (0.2)")
    ap.add_argument("--threshold", type=float, default=0.85, help="F1 of a consistent run (default 0.85)")
    ap.add_argument("--eval-timeout", type=float, default=900, help="seconds per pm4py metric in the check (900)")
    ap.add_argument("--no-metrics", action="store_true", help="check without the pm4py metrics (cost only)")
    ap.add_argument("--skip-check", action="store_true", help="no check; the incumbent becomes the chosen setting")
    ap.add_argument("--time-limit", type=float, default=60)
    ap.add_argument("--stagnation-limit", type=int, default=50)
    ap.add_argument("--seed", type=int, default=0, help="SMAC's seed (default 0)")
    ap.add_argument("--workers", type=int, default=0, help="GTM runs at the same time (default: all cores)")
    ap.add_argument("--memory-gb", type=float, default=0, help="memory to plan with (default: the job's limit)")
    ap.add_argument("--memory-share", type=float, default=0.8)
    ap.add_argument("--mem-factor", type=float, default=35, help="estimated memory of a run = .xes size times this")
    ap.add_argument("--summary-only", action="store_true", help="only rebuild the outputs")
    args = ap.parse_args()
    path = args.space if args.space.endswith(".json") else os.path.join(HERE, "spaces", f"{args.space}.json")
    args.space_name = os.path.splitext(os.path.basename(path))[0]
    description, space, args.fixed = load_space(path)
    NAMES[:] = list(space)   # GTM's 10 hyperparameters, then the chooser's searched ones (gnn_tau, gnn_eps)
    unknown = [lg for lg in args.logs if lg not in S.TUNING_LOGS]
    if unknown:
        sys.exit(f"unknown tuning logs {unknown}; choose from {list(S.TUNING_LOGS)}")
    for lg in args.logs:
        folder, file = S.TUNING_LOGS[lg]
        if not os.path.exists(os.path.join(args.event_logs_dir, folder, file)):
            sys.exit(f"missing log {lg}: {os.path.join(args.event_logs_dir, folder, file)}")
    args.out_dir = os.path.abspath(args.out_dir or os.path.join(HERE, f"results_tune_{args.space_name}"))
    os.makedirs(args.out_dir, exist_ok=True)
    saved = os.path.join(args.out_dir, "space.json")
    this = {n: list(v) for n, v in space.items()}
    if args.fixed:
        this["fixed"] = args.fixed
    if os.path.exists(saved):
        with open(saved) as fh:
            if json.load(fh) != this:
                sys.exit(f"{path} differs from the space this study started with ({saved}); use a new --out-dir")
    else:
        with open(saved, "w") as fh:
            json.dump(this, fh, indent=1)
    t0 = time.time()
    smac, norm = tune(args, space, run=not args.summary_only)
    checked = None
    if norm and not args.skip_check and not args.summary_only:
        checked = check(args, smac, norm, shortlist(args, smac))
    elif norm and args.summary_only and os.path.exists(os.path.join(args.out_dir, "check_runs.csv")):
        checked = check_summary_only(args, smac, norm)
    outputs(args, smac, norm, space, description, checked)
    print(f"\nDone in {(time.time() - t0) / 3600:.1f} hours. The chosen setting: {args.out_dir}/best_parameters_bo.csv")


def check_summary_only(args, smac, norm):
    """The check's results from check_runs.csv without new runs: the shortlist is the settings in it."""
    rh = smac.runhistory
    keys = {r["key"] for r in C.read_csv(os.path.join(args.out_dir, "check_runs.csv"))}
    short = [c for c in rh.get_configs() if key_of(params_of(c)) in keys]
    return check(args, smac, norm, short, run=False) if short else None


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nStopped. The state is saved: run the same command again to continue.")
