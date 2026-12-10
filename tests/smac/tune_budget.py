"""Budgeted tuning of our GTM or of GNN v3 (9 Dec 2026): successive halving over seeds, proposals from a random
forest, today's setting as the one to beat, every run scored at its stagnation stop.

Why not SMAC (tests/smac/tune.py, in the git history): in the two tunings of 2-3 Dec the noise between
seeds of one setting was as large as the
spread between settings, and 94-99 % of the settings got a single seed, so the chosen ones were lucky draws (both lost
to today's setting; claude/gnn_final_bo.md). Runs are now 5-10x faster (the fast evaluation; they stop by stagnation
after ~5 s), so every setting that looks good can get many seeds.

1. Runs. One run = one setting, one seed, one tuning log (2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f), with the
   version's other columns (--version: GNN/versions/baseline_full_fast or gnn_v3_fast; final choice on the full log,
   fast evaluation, for GNN v3 its models and two mutations). It stops when the best tree has not improved for the
   stagnation limit (the setting's when the space has stagnation_limit, else --stagnation-limit, 50), or at
   --time-limit (60 s, the GTM paper's timeout), whichever comes first. Its score is GTM's objective of the returned
   tree on the full log.
2. Costs. Per log: (zero point - score) / unit, clipped to +-3 (a failed run: +3); the zero point and unit come from
   the first round's one-seed runs (the better half: its median and standard deviation, at least 0.25), as the SMAC
   tunings did.
   A setting's cost on a seed = the mean over the 5 logs; its cost = the mean over its seeds. Every setting uses the
   same seeds (7000, 7001, ...), so settings are compared on the same seeds.
3. Rounds. A round has --round-size new settings (round 0: today's setting and Sobol points over the space; later
   rounds: two thirds proposed by a random forest fitted on every (setting, seed) cost so far, the lowest predicted
   cost minus one standard deviation of the trees among 20,000 random settings and small steps around the 10 best,
   at least 0.02 apart in some dimension; one third at random). Successive halving: every new setting gets 1 seed, the
   best third of them 3, the best third of those 9, the best third of those 27. Today's setting always goes on (it has
   27 seeds after round 0 and costs nothing more).
4. Budget. Rounds go on while --hours allow (the measured time per run, all cores busy, with a margin); a stage that
   would not fit is not started. A stage whose runs are all done (a resumed study) always counts.
5. Check. The --check-top settings with the most seeds (27, else 9) and the lowest cost, plus today's setting, each
   with 11 new seeds (5000-5010) on the 5 logs. The chosen setting has the lowest mean check cost; summary.md gives
   its paired difference to today's setting (Wilcoxon over the (seed, log) costs). Whether it replaces today's setting
   is decided on the validation logs (tests/final/run_tuning.py), not here.
6. Continuing an earlier study (--warm-start DIR, a new --out-dir): DIR's runs (runs.csv), settings (the keys of its
   runs; round and origin from its configs.csv when there) and cost scale (normalization.json) become this study's
   history, so its settings are not run again: a setting's runs with seeds 7000+ are its search seeds, as before. The
   new space must have the same parameters in the same order, and every earlier setting must lie inside it (a wider
   space). No round 0: the rounds go on from DIR's last round number, the forest fitted on every earlier and new
   (setting, seed) cost; today's setting gets its 27 seeds first if it lacks them. The time used counts from 0 (DIR's
   time is not charged to --hours). The import happens once (when --out-dir has no state.json; warm_start.json keeps
   what was imported), so running the same command again resumes the new study as usual. DIR is only read.

Search space (--space, a JSON file in tests/smac/spaces): [min, max] per parameter, a third entry "log" or "int";
elite_share, random_share and tournament_share give the counts (smac_common.counts);
stagnation_limit (int; optional: without it every run uses --stagnation-limit); gnn_tau and gnn_eps (the GNN
chooser's temperature and exploration share of the action choice) and gnn_detail_tau and gnn_detail_eps (the same
for the detail models' choice of a move's or removal's details), each used by both of GNN v3's steps.

Outputs (--out-dir): runs.csv (every run; the cache: running the same command again goes on where it stopped),
settings.csv (every setting: round, origin, values), configs.csv (per setting: seeds, cost, rank), normalization.json,
state.json (time used, rounds started), check_summary.csv, best_parameters_bo.csv (the version's columns with the
chosen values and its stagnation_limit; a version folder for run_validation.py), settings.json, summary.md.

Usage (from the repository root; needs scikit-learn and scipy):
    python tests/smac/tune_budget.py --version GNN/versions/gnn_v3_fast --space tests/smac/spaces/stagnation_gnn.json \
        --hours 6 --out-dir tests/smac/results_budget_gnn
    python tests/smac/tune_budget.py --version GNN/versions/baseline_full_fast --space tests/smac/spaces/wide_gtm.json \
        --hours 6 --out-dir tests/smac/results_wide_gtm
"""
import argparse
import csv
import json
import math
import multiprocessing as mp
import os
import random
import resource
import signal
import statistics
import sys
import time
from collections import OrderedDict, defaultdict
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from concurrent.futures.process import BrokenProcessPool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import smac_common as S  # noqa: E402  (the tuning logs, the counts of a setting, bo_common)
C = S.C

STAGES = (1, 3, 9, 27)      # seeds of a setting after each stage of a round (--stages)
SEED_START = 7000
CHECK_SEED_START = 5000
SHARES = ("elite_share", "random_share", "tournament_share")
GTM_NAMES = ("population_size", "elite_share", "random_share", "tournament_share", "tournament_mutation_rate",
             "crossover_probability", "log_filtering", "coverage", "min_support", "activity_floor")
GNN_NAMES = ("gnn_tau", "gnn_eps", "gnn_detail_tau", "gnn_detail_eps")
KNOWN = GTM_NAMES + ("stagnation_limit",) + GNN_NAMES
RUN_FIELDS = ["key", "seed", "log", "status", "score", "filtered_objective", "generations", "run_s", "task_s",
              "stopped_by", "tree_nodes", "gnn_seconds", "rss_gb", "error"]


def write_csv(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


# ------------------------------------------------------------------------------------------------ space
def load_space(path):
    """{name: (min, max, kind)} with kind float, log or int; description."""
    with open(path, encoding="utf-8") as fh:
        raw = json.load(fh)
    space = {}
    for name, v in raw.items():
        if name == "description":
            continue
        if name not in KNOWN:
            sys.exit(f"{path}: unknown parameter {name} (known: {', '.join(KNOWN)})")
        kind = v[2] if len(v) == 3 else ("int" if name in ("population_size", "stagnation_limit") else "float")
        lo, hi = float(v[0]), float(v[1])
        if not lo < hi or kind not in ("float", "log", "int") or (kind == "log" and lo <= 0):
            sys.exit(f"{path}: bad range for {name}: {v}")
        space[name] = (lo, hi, kind)
    missing = [n for n in GTM_NAMES if n not in space]
    if missing:
        sys.exit(f"{path}: missing {missing}")
    return raw.get("description", ""), space


def to_value(space, name, u):
    lo, hi, kind = space[name]
    u = min(max(float(u), 0.0), 1.0)
    if kind == "log":
        return float(f"{math.exp(math.log(lo) + u * (math.log(hi) - math.log(lo))):.6g}")
    if kind == "int":
        return int(round(lo + u * (hi - lo)))
    return float(f"{lo + u * (hi - lo):.6g}")


def to_unit(space, name, value):
    lo, hi, kind = space[name]
    if kind == "log":
        return (math.log(value) - math.log(lo)) / (math.log(hi) - math.log(lo))
    return (float(value) - lo) / (hi - lo)


def setting_of(space, units):
    return {n: to_value(space, n, u) for n, u in zip(space, units)}


def key_of(space, params):
    return "|".join(f"{params[n]:.6g}" for n in space)


def incumbent_of(space, row):
    """Today's setting (the version's row) in the space's terms: counts back to shares, stagnation 50, tau / eps."""
    ps = int(float(row["population_size"]))
    elite, rand, ts = (int(float(row[k])) for k in ("elite_count", "random_count", "tournament_size"))
    p = {"population_size": ps, "elite_share": elite / ps, "random_share": rand / max(ps - elite, 1),
         "tournament_share": (ts - 2) / max(ps - 2, 1), "stagnation_limit": int(float(row.get("stagnation_limit")
                                                                                       or 50))}
    for k in ("tournament_mutation_rate", "crossover_probability", "log_filtering", "coverage", "min_support",
              "activity_floor") + GNN_NAMES:
        if k in space:
            p[k] = float(row.get(k) or 0.1)
    out = {}
    for n in space:
        lo, hi, kind = space[n]
        v = min(max(p[n], lo), hi)
        out[n] = int(round(v)) if kind == "int" else float(f"{v:.6g}")
    row_back = row_of(space, out, row)
    for k in ("population_size", "elite_count", "random_count", "tournament_size"):
        if int(float(row_back[k])) != int(float(row[k])):
            sys.exit(f"today's setting does not map back exactly ({k}: {row[k]} -> {row_back[k]})")
    return out


def row_of(space, params, base, stagnation=50):
    """The version's row (base) with a setting's values: counts as in smac_common.counts, stagnation_limit (the
    setting's, else `stagnation`), the GNN's temperatures and exploration shares."""
    c = S.counts({n: params[n] for n in GTM_NAMES})
    row = dict(base)
    row.update({k: (float(f"{v:.6g}") if isinstance(v, float) else v) for k, v in c.items()})
    row["stagnation_limit"] = int(params.get("stagnation_limit", stagnation))
    for k in GNN_NAMES:
        if k in params:
            row[k] = params[k]
    return row


# ------------------------------------------------------------------------------------------------ one run
_LOGS = OrderedDict()   # per worker: log name -> (event log, its full-log objective); the last LOG_CACHE used
LOG_CACHE = [5]


def _init_worker(log_cache=5):
    C.limit_threads()
    signal.signal(signal.SIGINT, signal.SIG_IGN)
    LOG_CACHE[0] = log_cache


def _log(task):
    from src.FileLoader import FileLoader
    from src.Objective import Objective
    from src.SupressPrints import SuppressPrints
    name = task["log"]
    if name in _LOGS:
        _LOGS.move_to_end(name)
        return _LOGS[name]
    while len(_LOGS) >= LOG_CACHE[0]:
        _LOGS.popitem(last=False)
    with SuppressPrints():
        el = FileLoader.load_eventlog(task["path"])
        judge = Objective(dict(C.OBJECTIVE), direct=True, fast=True)   # the same scores as through pm4py, faster
        judge.set_event_log(el)
    _LOGS[name] = (el, judge)
    return _LOGS[name]


def run_task(task):
    """One GTM run (see the module text) -> its row of runs.csv."""
    t_start = time.time()
    import numpy as np
    from src.GeneticAlgorithm import GeneticAlgorithm, call_with_big_stack
    from src.SupressPrints import SuppressPrints
    from src.utils import build_hyperparameters, hyperparameters_from_row
    out = {"key": task["key"], "seed": task["seed"], "log": task["log"], "status": "ok", "error": ""}
    try:
        el, judge = _log(task)
        random.seed(task["seed"])
        np.random.seed(task["seed"])
        hp = build_hyperparameters(**hyperparameters_from_row(task["row"]))
        ga = GeneticAlgorithm()
        ga.monitor = _Monitor()   # the tuning needs no population of every generation (memory)
        t0 = time.time()
        with SuppressPrints():
            tree = ga.run(eventlog=el, stagnation_limit=task["stagnation_limit"], time_limit=task["time_limit"],
                          **hp)
        out["run_s"] = round(time.time() - t0, 2)
        out["generations"] = len(ga.monitor.generations)
        out["stopped_by"] = "stagnation" if ga.stagnation_counter >= task["stagnation_limit"] else "time"
        out["tree_nodes"] = C.tree_size(tree)[0]
        fitness = tree.get_fitness()
        out["filtered_objective"] = round(fitness, 4) if fitness is not None else ""
        mutator = hp["mutator"]
        if hasattr(mutator.chooser, "summary"):
            out["gnn_seconds"] = round(mutator.gnn_summary().get("seconds", 0), 3)
        with SuppressPrints():
            out["score"] = round(call_with_big_stack(judge.fitness, tree), 4)
    except Exception as e:  # noqa: BLE001  (the run costs +3)
        out["status"] = "error"
        out["error"] = f"{type(e).__name__}: {e}"[:300]
    out["task_s"] = round(time.time() - t_start, 2)
    out["rss_gb"] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024 ** 2, 2)   # the worker's peak
    return out


class _Monitor:
    """GeneticAlgorithm's monitor without the populations: the generations and the best objective of each."""

    def __init__(self):
        self.generations, self.best_fitnesses = [], []

    def observe(self, generation, population):
        self.generations.append(generation)
        self.best_fitnesses.append(population.get_best_tree().get_fitness())


class Runner:
    """Runs tasks in worker processes that keep their logs (tasks sorted by log); runs.csv is the cache.

    The pool gets fresh processes between batches after --tasks-per-worker runs per worker (not with
    ProcessPoolExecutor's max_tasks_per_child: in Python 3.11-3.13 it hangs once workers are replaced while many tasks
    are queued, CPython issue 115634). If no run finishes for --stall-minutes, the processes are killed and the
    unfinished runs start again in a new pool; a run that was running when its pool broke or stalled twice counts as
    failed (+3)."""

    def __init__(self, args, cache, run=run_task):
        self.args, self.cache, self.run_fn = args, cache, run
        self.workers = args.workers or C.physical_cores()[0]
        self.path = os.path.join(args.out_dir, "runs.csv")
        self.pool = None
        self.pool_runs = 0   # runs finished by the current pool's processes

    def _pool(self):
        if self.pool is not None and self.pool_runs >= self.workers * self.args.tasks_per_worker:
            self.close()   # fresh processes now and then (memory); only between batches
        if self.pool is None:
            self.pool = ProcessPoolExecutor(max_workers=self.workers, mp_context=mp.get_context("spawn"),
                                            initializer=_init_worker, initargs=(self.args.log_cache,))
            self.pool_runs = 0
        return self.pool

    def _kill(self):
        """Stop the pool now: kill its processes (a stalled or broken pool)."""
        if self.pool is None:
            return
        for proc in list(getattr(self.pool, "_processes", {}).values()):
            try:
                proc.kill()
            except Exception:  # noqa: BLE001
                pass
        try:
            self.pool.shutdown(wait=False, cancel_futures=True)
        except Exception:  # noqa: BLE001
            pass
        self.pool = None

    def run(self, tasks):
        """Every task's row (from the cache or run now). Returns (rows, wall seconds spent on new runs)."""
        todo = [t for t in tasks if (t["key"], t["seed"], t["log"]) not in self.cache]
        t0 = time.time()
        if todo:
            todo.sort(key=lambda t: (t["log"], t["key"], t["seed"]))
            if self.run_fn is not run_task:   # tests: run in this process; the time used is the runs' task_s
                rows = [self.run_fn(t) for t in todo]
                for row in rows:
                    self._done(row)
                return ([self.cache[(t["key"], t["seed"], t["log"])] for t in tasks],
                        sum(float(r["task_s"]) for r in rows) / self.workers)
            self._run_pool(todo)
        spent = time.time() - t0 if todo else 0.0
        return [self.cache[(t["key"], t["seed"], t["log"])] for t in tasks], spent

    def _fail(self, t, why):
        self._done({"key": t["key"], "seed": t["seed"], "log": t["log"], "status": "error", "error": why,
                    "task_s": 0})

    def _run_pool(self, todo):
        tries = defaultdict(int)
        pending = list(todo)
        stall_s = self.args.stall_minutes * 60
        while pending:
            pool = self._pool()
            futures = {pool.submit(run_task, t): t for t in pending}
            pending = []
            running = set()   # ids of the tasks seen running in this pool
            restart = None
            last = time.time()
            while futures:
                done, _ = wait(list(futures), timeout=15, return_when=FIRST_COMPLETED)
                for fut, t in futures.items():
                    if fut.running():
                        running.add(id(t))
                if not done:
                    if time.time() - last > stall_s:
                        restart = f"no run finished for {self.args.stall_minutes:g} minutes"
                        break
                    continue
                last = time.time()
                for fut in done:
                    t = futures.pop(fut)
                    try:
                        self._done(fut.result())
                        self.pool_runs += 1
                    except BrokenProcessPool:   # a worker died (e.g. out of memory): every running task is lost
                        restart = "a worker process died"
                        futures[fut] = t
                if restart:
                    break
            if restart:
                self._kill()
                for t in futures.values():
                    if id(t) in running:
                        tries[id(t)] += 1
                    if tries[id(t)] >= 2:
                        self._fail(t, f"{restart}, twice while this run was running")
                    else:
                        pending.append(t)
                print(f"[{time.strftime('%H:%M:%S')}] {restart}: new worker processes; {len(pending)} runs again",
                      flush=True)

    def _done(self, row):
        self.cache[(row["key"], int(row["seed"]), row["log"])] = row
        C.append_rows(self.path, RUN_FIELDS, [row])

    def close(self):
        if self.pool is not None:
            self.pool.shutdown(wait=True, cancel_futures=True)
            self.pool = None


# ------------------------------------------------------------------------------------------------ costs
def normalization(rows, logs, cap, floor):
    norm = {"cost_cap": cap, "sd_floor": floor, "logs": {}}
    for lg in logs:
        scores = sorted((float(r["score"]) for r in rows if r["log"] == lg and r["status"] == "ok"
                         and r.get("score") not in (None, "")), reverse=True)
        if len(scores) < 4:
            sys.exit(f"round 0: only {len(scores)} finished runs on {lg}; cannot set its zero point")
        better = scores[:(len(scores) + 1) // 2]
        sd = statistics.stdev(better)
        norm["logs"][lg] = {"runs": len(scores), "zero": statistics.median(better), "unit": max(sd, floor),
                            "best": scores[0], "median_all": statistics.median(scores)}
    return norm


def run_cost(norm, row):
    cap = norm["cost_cap"]
    if row is None or row.get("status") != "ok" or row.get("score") in (None, ""):
        return cap
    n = norm["logs"][row["log"]]
    return min(max((n["zero"] - float(row["score"])) / n["unit"], -cap), cap)


# ------------------------------------------------------------------------------------------------ warm start
def params_of_key(space, key):
    """A setting from its key (the values in the space's order, as key_of writes them)."""
    parts = key.split("|")
    if len(parts) != len(space):
        raise ValueError(f"{len(parts)} values, the space has {len(space)} parameters: the two search different "
                         f"parameters")
    return {n: (int(float(v)) if space[n][2] == "int" else float(v)) for n, v in zip(space, parts)}


def import_earlier(src, out_dir, space, logs):
    """Copies an earlier study's runs and cost scale into out_dir and writes warm_start.json (its settings in the order
    of their first run, with round and origin) and state.json (no time used; rounds go on from src's last). Stops with
    a message if src is not a study of these parameters and logs, or a setting lies outside the space."""
    runs_path, norm_path = os.path.join(src, "runs.csv"), os.path.join(src, "normalization.json")
    for p in (runs_path, norm_path):
        if not os.path.exists(p):
            sys.exit(f"--warm-start {src}: missing {os.path.basename(p)} (a study that finished its round 0)")
    with open(norm_path) as fh:
        norm = json.load(fh)
    if sorted(norm["logs"]) != sorted(logs):
        sys.exit(f"--warm-start {src}: its logs {sorted(norm['logs'])} are not this study's {sorted(logs)}")
    runs = C.read_csv(runs_path)
    info = {}
    configs = os.path.join(src, "configs.csv")
    if os.path.exists(configs):
        for r in C.read_csv(configs):
            info[r["key"]] = (int(r["round"]), r["origin"])
    keys, seen, outside = [], set(), []
    for r in runs:
        k = r["key"]
        if k in seen:
            continue
        seen.add(k)
        try:
            p = params_of_key(space, k)
        except ValueError as e:
            sys.exit(f"--warm-start {src}: setting {k} does not fit this space ({e})")
        if key_of(space, p) != k:
            sys.exit(f"--warm-start {src}: setting {k} reads back as {key_of(space, p)} in this space")
        if any(not (space[n][0] - 1e-12 <= p[n] <= space[n][1] + 1e-12) for n in space):
            outside.append(k)
        keys.append(k)
    if outside:
        sys.exit(f"--warm-start {src}: {len(outside)} settings lie outside this space (it must contain the earlier "
                 f"one), e.g. {outside[0]}")
    state = {"elapsed_s": 0.0, "rounds_started": 0}
    if os.path.exists(os.path.join(src, "state.json")):
        with open(os.path.join(src, "state.json")) as fh:
            state.update(json.load(fh))
    rounds = int(state["rounds_started"])
    warm = {"from": os.path.normpath(src), "rounds": rounds, "runs": len(runs),
            "hours": round(float(state["elapsed_s"]) / 3600, 3),
            "settings": [[k, *info.get(k, (max(rounds - 1, 0), "earlier"))] for k in keys]}
    os.makedirs(out_dir, exist_ok=True)
    write_csv(os.path.join(out_dir, "runs.csv"), RUN_FIELDS, runs)
    with open(os.path.join(out_dir, "normalization.json"), "w") as fh:
        json.dump(norm, fh, indent=1)
    with open(os.path.join(out_dir, "warm_start.json"), "w") as fh:
        json.dump(warm, fh, indent=1)
    with open(os.path.join(out_dir, "state.json"), "w") as fh:
        json.dump({"elapsed_s": 0.0, "rounds_started": rounds}, fh, indent=1)
    print(f"continuing {src}: {len(keys)} settings, {len(runs):,} runs, {rounds} rounds ({warm['hours']:.2f} h there)",
          flush=True)


# ------------------------------------------------------------------------------------------------ the study
class Study:
    def __init__(self, args, run=run_task):
        self.args = args
        self.description, self.space = load_space(args.space)
        self.names = list(self.space)
        with open(os.path.join(args.version, "best_parameters_bo.csv"), newline="") as fh:
            self.base = next(csv.DictReader(fh))
        if any(n in self.space for n in GNN_NAMES) and (self.base.get("chooser") or "").strip().lower() != "gnn":
            sys.exit(f"{[n for n in GNN_NAMES if n in self.space]} are searched, but the version has no GNN chooser")
        self.logs = list(args.logs)
        os.makedirs(args.out_dir, exist_ok=True)
        self.state_path = os.path.join(args.out_dir, "state.json")
        warm_path = os.path.join(args.out_dir, "warm_start.json")
        src = getattr(args, "warm_start", None)
        if src and not os.path.exists(self.state_path):
            if C.read_csv(os.path.join(args.out_dir, "runs.csv")):
                sys.exit(f"--warm-start: {args.out_dir} already has runs of another study; use a new --out-dir")
            import_earlier(src, args.out_dir, self.space, self.logs)
        self.warm = None
        if os.path.exists(warm_path):
            with open(warm_path) as fh:
                self.warm = json.load(fh)
            if src and os.path.normpath(src) != self.warm["from"]:
                sys.exit(f"--warm-start {src}: {args.out_dir} continues {self.warm['from']}")
        self.cache = {}
        for r in C.read_csv(os.path.join(args.out_dir, "runs.csv")):
            self.cache[(r["key"], int(r["seed"]), r["log"])] = r
        self.runner = Runner(args, self.cache, run)
        self.state = {"elapsed_s": 0.0, "rounds_started": 0}
        if os.path.exists(self.state_path):
            with open(self.state_path) as fh:
                self.state.update(json.load(fh))
        self.params = {}    # key -> setting
        self.info = {}      # key -> (round, origin)
        self.norm = None
        if self.warm:       # the earlier study's settings and cost scale (warm_start.json, normalization.json)
            for k, rnd, origin in self.warm["settings"]:
                self.params[k] = params_of_key(self.space, k)
                self.info[k] = (int(rnd), origin)
            with open(os.path.join(args.out_dir, "normalization.json")) as fh:
                self.norm = json.load(fh)
        self.incumbent = incumbent_of(self.space, self.base)
        self.inc_key = key_of(self.space, self.incumbent)
        self.stagnation = int(getattr(args, "stagnation_limit", None) or 50)   # when the space does not search it
        self.budget_s = args.hours * 3600
        self.stages = tuple(getattr(args, "stages", None) or STAGES)
        if len(self.stages) < 2 or list(self.stages) != sorted(set(self.stages)):
            sys.exit(f"--stages needs at least two increasing numbers of seeds, not {self.stages}")

    # --- bookkeeping
    def save_state(self):
        with open(self.state_path, "w") as fh:
            json.dump(self.state, fh, indent=1)

    def add(self, params, rnd, origin):
        key = key_of(self.space, params)
        if key not in self.params:
            self.params[key] = params
            self.info[key] = (rnd, origin)
        return key

    def task(self, key, seed, log):
        folder, file = S.TUNING_LOGS[log]
        params = self.params[key]
        return {"key": key, "seed": seed, "log": log, "path": os.path.join(self.args.event_logs_dir, folder, file),
                "row": row_of(self.space, params, self.base, self.stagnation),
                "stagnation_limit": int(params.get("stagnation_limit", self.stagnation)),
                "time_limit": self.args.time_limit}

    def evaluate(self, keys, seeds):
        """Runs (or reads) every key x seed x log; adds the wall time of new runs to the time used."""
        tasks = [self.task(k, s, lg) for k in keys for s in seeds for lg in self.logs]
        new = sum(1 for t in tasks if (t["key"], t["seed"], t["log"]) not in self.cache)
        rows, spent = self.runner.run(tasks)
        if spent:
            self.state["elapsed_s"] += spent
            self.save_state()
            rss = [float(r["rss_gb"]) for r in rows if r.get("rss_gb") not in (None, "")]
            print(f"[{time.strftime('%H:%M:%S')}] {len(keys)} settings x {len(seeds)} seeds: {new} runs in "
                  f"{spent / 60:.1f} min; {self.state['elapsed_s'] / 3600:.2f} of {self.args.hours:g} h used"
                  + (f"; largest worker {max(rss):.1f} GB" if rss else ""), flush=True)

    def seed_costs(self, key, seeds):
        return [statistics.mean(run_cost(self.norm, self.cache.get((key, s, lg))) for lg in self.logs)
                for s in seeds]

    def cost(self, key, seeds):
        return statistics.mean(self.seed_costs(key, seeds))

    def done_seeds(self, key):
        n = 0
        while all((key, SEED_START + n, lg) in self.cache for lg in self.logs):
            n += 1
        return n

    def task_seconds(self):
        """Wall seconds per run with every worker busy (from the runs so far; 10 s before any)."""
        ts = [float(r["task_s"]) for r in self.cache.values() if r.get("task_s") not in (None, "")]
        return (statistics.mean(ts[-2000:]) if ts else 10.0) / self.runner.workers

    def fits(self, keys, seeds, reserve):
        """A stage fits in the budget, or costs nothing (all its runs are done)."""
        new = sum(1 for k in keys for s in seeds for lg in self.logs if (k, s, lg) not in self.cache)
        if not new:
            return True
        need = new * self.task_seconds() * self.args.margin
        return self.state["elapsed_s"] + need + reserve <= self.budget_s

    def check_reserve(self):
        return (self.args.check_top + 1) * self.args.check_seeds * len(self.logs) * self.task_seconds() \
            * self.args.margin

    # --- proposals
    def sobol(self, n):
        from scipy.stats import qmc
        m = max(1, math.ceil(math.log2(max(n, 2))))
        pts = qmc.Sobol(d=len(self.names), scramble=True, seed=self.args.seed).random_base2(m)[:n]
        return [setting_of(self.space, u) for u in pts]

    def propose(self, rnd, n):
        """Round rnd >= 1: two thirds from the random forest (lowest prediction minus one sd of its trees), one third
        at random; deterministic for the same history (a resumed study proposes the same settings)."""
        import numpy as np
        from sklearn.ensemble import RandomForestRegressor
        rng = np.random.default_rng(self.args.seed * 1000 + rnd)
        X, y = [], []
        for key, p in self.params.items():
            u = [to_unit(self.space, nm, p[nm]) for nm in self.names]
            for c in self.seed_costs(key, [SEED_START + i for i in range(self.done_seeds(key))]):
                X.append(u)
                y.append(c)
        forest = RandomForestRegressor(n_estimators=200, min_samples_leaf=3, max_features=0.6,
                                       random_state=rnd).fit(np.array(X), np.array(y))
        d = len(self.names)
        n_seeds = self.stages[-2]
        ranked = sorted((k for k in self.params if self.done_seeds(k) >= n_seeds),
                        key=lambda k: self.cost(k, [SEED_START + i for i in range(n_seeds)]))[:10]
        local = []
        for k in ranked:
            u0 = np.array([to_unit(self.space, nm, self.params[k][nm]) for nm in self.names])
            local.append(np.clip(u0 + rng.normal(0, 0.05, size=(200, d)), 0, 1))
        cand = np.vstack([rng.random((20000, d))] + local)
        preds = np.stack([t.predict(cand) for t in forest.estimators_])
        score = preds.mean(axis=0) - preds.std(axis=0)
        taken = [np.array([to_unit(self.space, nm, p[nm]) for nm in self.names]) for p in self.params.values()]
        out, n_model = [], int(round(n * 2 / 3))
        for i in np.argsort(score):
            if len(out) >= n_model:
                break
            u = cand[i]
            if all(np.max(np.abs(u - t)) >= 0.02 for t in taken):
                p = setting_of(self.space, u)
                if key_of(self.space, p) not in self.params:
                    out.append(p)
                    taken.append(u)
        while len(out) < n:
            p = setting_of(self.space, rng.random(d))
            if key_of(self.space, p) not in self.params and all(key_of(self.space, p) != key_of(self.space, q)
                                                                for q in out):
                out.append(p)
        return out

    # --- the search
    def run(self):
        a = self.args
        self.add(self.incumbent, 0, "today")
        rnd = self.warm["rounds"] if self.warm else 0
        if self.warm:   # no round 0; today's setting with all its seeds (cached when the earlier study had them)
            self.evaluate([self.inc_key], [SEED_START + i for i in range(self.stages[-1])])
        stop = False
        while not stop:
            if rnd >= self.state["rounds_started"]:
                if rnd > 0 and not self.fits(["?"] * a.round_size, [SEED_START], self.check_reserve()):
                    break
                self.state["rounds_started"] = rnd + 1
                self.save_state()
            if rnd == 0:
                new = [self.add(p, 0, "sobol") for p in self.sobol(a.round_size - 1)]
            else:
                new = [self.add(p, rnd, "forest" if i < int(round(a.round_size * 2 / 3)) else "random")
                       for i, p in enumerate(self.propose(rnd, a.round_size))]
            group = new + ([self.inc_key] if rnd == 0 else [])
            seeds = [SEED_START + i for i in range(self.stages[0])]
            if rnd > 0 and not self.fits(group, seeds, self.check_reserve()):   # round 0 always runs
                break
            self.evaluate(group, seeds)
            if self.norm is None:
                self.norm = normalization([self.cache[(k, s, lg)] for k in group for s in seeds for lg in self.logs],
                                          self.logs, a.cost_cap, a.sd_floor)
                with open(os.path.join(a.out_dir, "normalization.json"), "w") as fh:
                    json.dump(self.norm, fh, indent=1)
            alive = list(new)
            for prev, nxt in zip(self.stages, self.stages[1:]):
                alive = sorted(alive, key=lambda k: self.cost(k, seeds))[:max(1, math.ceil(len(alive) / 3))]
                keys = alive + ([self.inc_key] if rnd == 0 else [])
                seeds = [SEED_START + i for i in range(nxt)]
                if not self.fits(keys, seeds, self.check_reserve()):
                    stop = True
                    break
                self.evaluate(keys, seeds)
            self.report_round(rnd)
            rnd += 1
        self.write_configs()
        self.check()

    # --- outputs
    def ranked(self, min_seeds):
        keys = [k for k in self.params if k != self.inc_key and self.done_seeds(k) >= min_seeds]
        return sorted(keys, key=lambda k: self.cost(k, [SEED_START + i for i in range(self.done_seeds(k))]))

    def report_round(self, rnd):
        top = self.ranked(self.stages[-1])
        inc = self.cost(self.inc_key, [SEED_START + i for i in range(self.done_seeds(self.inc_key))])
        n = self.stages[-1]
        best = (f"best with {n} seeds {self.cost(top[0], [SEED_START + i for i in range(n)]):+.3f}" if top
                else f"none with {n} seeds yet")
        print(f"[{time.strftime('%H:%M:%S')}] round {rnd} done: {len(self.params)} settings, today's setting "
              f"{inc:+.3f}, {best}; {self.state['elapsed_s'] / 3600:.2f} of {self.args.hours:g} h used", flush=True)

    def write_configs(self):
        rows = []
        for k, p in self.params.items():
            n = self.done_seeds(k)
            if not n:
                continue
            cs = self.seed_costs(k, [SEED_START + i for i in range(n)])
            rows.append(dict(key=k, round=self.info[k][0], origin=self.info[k][1], seeds=n,
                             cost=round(statistics.mean(cs), 4),
                             cost_sd=round(statistics.stdev(cs), 4) if n > 1 else "", **p))
        rows.sort(key=lambda r: (-r["seeds"], r["cost"]))
        fields = ["key", "round", "origin", "seeds", "cost", "cost_sd"] + self.names
        write_csv(os.path.join(self.args.out_dir, "configs.csv"), fields, rows)

    def check(self):
        a = self.args
        short = self.ranked(self.stages[-1])[:a.check_top]
        if len(short) < a.check_top:
            short += [k for k in self.ranked(self.stages[-2]) if k not in short][:a.check_top - len(short)]
        keys = short + [self.inc_key]
        seeds = [CHECK_SEED_START + i for i in range(a.check_seeds)]
        self.evaluate(keys, seeds)
        results = []
        for k in keys:
            per = {lg: [run_cost(self.norm, self.cache[(k, s, lg)]) for s in seeds] for lg in self.logs}
            scores = {lg: [float(self.cache[(k, s, lg)]["score"]) for s in seeds
                           if self.cache[(k, s, lg)].get("status") == "ok"] for lg in self.logs}
            results.append({"key": k, "today": int(k == self.inc_key), "search_seeds": self.done_seeds(k),
                            "search_cost": round(self.cost(k, [SEED_START + i for i in range(self.done_seeds(k))]),
                                                 4),
                            "check_cost": round(statistics.mean(c for v in per.values() for c in v), 4),
                            **{f"objective_{lg}": round(statistics.mean(v), 3) if v else "" for lg, v in
                               scores.items()},
                            "time_s": round(statistics.mean(float(self.cache[(k, s, lg)].get("run_s") or 0)
                                                            for s in seeds for lg in self.logs), 2),
                            "stopped_by_time": sum(self.cache[(k, s, lg)].get("stopped_by") == "time"
                                                   for s in seeds for lg in self.logs),
                            **self.params[k]})
        results.sort(key=lambda r: r["check_cost"])
        fields = list(results[0])
        write_csv(os.path.join(a.out_dir, "check_summary.csv"), fields, results)
        chosen = results[0]["key"]
        row = row_of(self.space, self.params[chosen], self.base, self.stagnation)
        with open(os.path.join(a.out_dir, "best_parameters_bo.csv"), "w", newline="") as fh:
            fields = list(self.base) + [k for k in row if k not in self.base]
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            w.writerow({k: row.get(k, "") for k in fields})
        label = os.path.basename(os.path.normpath(a.version))
        with open(os.path.join(a.out_dir, "settings.json"), "w") as fh:
            json.dump({"label": f"{label}, tuned ({os.path.basename(a.out_dir)})",
                       "note": f"{label} with the setting chosen by tests/smac/tune_budget.py ({a.space}; "
                               f"{a.hours:g} h; runs stop at the stagnation limit"
                               f"{'' if 'stagnation_limit' in self.space else f' ({self.stagnation})'} or "
                               f"{a.time_limit:g} s)",
                       "version": a.version, "space": a.space, "logs": self.logs}, fh, indent=1)
        self.summary(results, chosen, seeds)

    def summary(self, results, chosen, seeds):
        a = self.args
        from scipy.stats import wilcoxon
        diffs = [run_cost(self.norm, self.cache[(chosen, s, lg)]) - run_cost(self.norm, self.cache[(self.inc_key, s,
                                                                                                    lg)])
                 for s in seeds for lg in self.logs]
        p = wilcoxon(diffs).pvalue if any(diffs) else 1.0
        by_round = defaultdict(list)
        for k, (r, _) in self.info.items():
            by_round[r].append(k)
        runs = list(self.cache.values())
        stop_at = ("the setting's stagnation limit" if "stagnation_limit" in self.space
                   else f"the stagnation limit {self.stagnation} (not searched)")
        lines = [f"# Budgeted tuning: {os.path.basename(os.path.normpath(a.version))} ({a.space})", "",
                 f"{self.description}", "",
                 f"{len(self.params)} settings in {self.state['rounds_started']} rounds, {len(runs):,} runs, "
                 f"{self.state['elapsed_s'] / 3600:.2f} h of {a.hours:g} h; runs stop at {stop_at} or "
                 f"{a.time_limit:g} s ({sum(r.get('stopped_by') == 'time' for r in runs):,} at the time "
                 f"limit). Cost per log = (zero point - objective) / unit, clipped to +-{a.cost_cap:g}; negative = "
                 f"better (normalization.json). Seeds per stage: {', '.join(map(str, self.stages))}.", ""]
        if self.warm:
            w = self.warm
            lines += [f"Continued from {w['from']}: its {len(w['settings']):,} settings and {w['runs']:,} runs "
                      f"(rounds 0-{w['rounds'] - 1}, in that study's space; its {w['hours']:.2f} h are not counted "
                      f"above) and its cost scale; the rounds from {w['rounds']} on are this study's.", ""]
        lines += [f"## Check ({a.check_seeds} new seeds on the tuning logs)", "",
                 "| Setting | Today's | Search seeds | Search cost | Check cost | Time (s) | Stopped by time |",
                 "|---|---|---|---|---|---|---|"]
        for r in results:
            lines.append(f"| {r['key']} | {'yes' if r['today'] else ''} | {r['search_seeds']} | "
                         f"{r['search_cost']:+.3f} | {r['check_cost']:+.3f} | {r['time_s']} | {r['stopped_by_time']} |")
        chosen_row = next(r for r in results if r["key"] == chosen)
        today_row = next(r for r in results if r["today"])
        which = "today's" if chosen == self.inc_key else "a new"
        lines += ["", f"Chosen: {which} setting. Check cost minus today's: "
                      f"{chosen_row['check_cost'] - today_row['check_cost']:+.3f} (Wilcoxon over {len(diffs)} "
                      f"(seed, log) pairs: p = {p:.3g}). Objective on the full log per tuning log (chosen / today):",
                  ""]
        for lg in self.logs:
            lines.append(f"- {lg}: {chosen_row[f'objective_{lg}']} / {today_row[f'objective_{lg}']}")
        lines += ["", "| Parameter | Chosen | Today | Range |", "|---|---|---|---|"]
        for n in self.names:
            lo, hi, kind = self.space[n]
            v = self.params[chosen][n]
            edge = " (near the edge)" if min(abs(to_unit(self.space, n, v)), abs(1 - to_unit(self.space, n, v))) \
                < 0.05 else ""
            lines.append(f"| {n} | {v}{edge} | {self.incumbent[n]} | {lo:g}-{hi:g}{' log' if kind == 'log' else ''} |")
        lines += ["", "## Rounds", "", f"| Round | New settings | Best cost with {self.stages[-1]} seeds so far |",
                  "|---|---|---|"]
        best = None
        for r in sorted(by_round):
            for k in by_round[r]:
                if k != self.inc_key and self.done_seeds(k) >= self.stages[-1]:
                    c = self.cost(k, [SEED_START + i for i in range(self.stages[-1])])
                    best = c if best is None else min(best, c)
            lines.append(f"| {r} | {len(by_round[r])} | {'' if best is None else f'{best:+.3f}'} |")
        n_inc = min(self.stages[-1], self.done_seeds(self.inc_key))
        lines.append(f"\nToday's setting: {self.cost(self.inc_key, [SEED_START + i for i in range(n_inc)]):+.3f} with "
                     f"{n_inc} seeds.")
        with open(os.path.join(a.out_dir, "summary.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
        print("\n".join(lines), flush=True)


def main():
    ap = argparse.ArgumentParser(description="Budgeted tuning: successive halving over seeds, stagnation stop.")
    ap.add_argument("--version", required=True, help="the version folder whose other columns are kept "
                                                     "(GNN/versions/baseline_full_fast or gnn_v3_fast)")
    ap.add_argument("--space", required=True, help="the search space (tests/smac/spaces/stagnation_*.json)")
    ap.add_argument("--hours", type=float, required=True, help="the time this tuning may use (the check included)")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--logs", nargs="+", default=list(S.TUNING_LOGS), choices=list(S.TUNING_LOGS))
    ap.add_argument("--event-logs-dir", default=os.path.join(S.ROOT, "GNN", "GNN_training", "event_logs"))
    ap.add_argument("--time-limit", type=float, default=60, help="seconds per run at most (60, the paper's)")
    ap.add_argument("--round-size", type=int, default=81, help="new settings per round (81)")
    ap.add_argument("--stages", type=int, nargs="+", default=list(STAGES),
                    help="seeds of a setting after each stage (default 1 3 9 27; the best third goes on)")
    ap.add_argument("--check-top", type=int, default=5)
    ap.add_argument("--check-seeds", type=int, default=11)
    ap.add_argument("--cost-cap", type=float, default=3.0)
    ap.add_argument("--sd-floor", type=float, default=0.25)
    ap.add_argument("--margin", type=float, default=1.25, help="the budget counts a stage's estimated time x this")
    ap.add_argument("--workers", type=int, default=0, help="runs at the same time (default: all cores)")
    ap.add_argument("--tasks-per-worker", type=int, default=200,
                    help="runs per worker before the pool gets fresh processes, between batches (200)")
    ap.add_argument("--log-cache", type=int, default=2, help="logs a worker process keeps loaded (2; the runs go log "
                                                             "by log; 5 keeps all)")
    ap.add_argument("--stall-minutes", type=float, default=10,
                    help="new worker processes if no run finishes for this long (10)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--stagnation-limit", type=int, default=50,
                    help="generations without improvement that stop a run, when the space does not search it (50)")
    ap.add_argument("--warm-start", default=None,
                    help="an earlier study's folder to continue from (its runs, settings and cost scale; the space "
                         "must contain it); needs a new --out-dir")
    args = ap.parse_args()
    args.version = os.path.normpath(args.version)
    for lg in args.logs:
        folder, file = S.TUNING_LOGS[lg]
        if not os.path.exists(os.path.join(args.event_logs_dir, folder, file)):
            sys.exit(f"missing log {lg}: {os.path.join(args.event_logs_dir, folder, file)}")
    study = Study(args)
    print(f"tuning {args.version} in {args.space} for {args.hours:g} h with {study.runner.workers} workers "
          f"({study.state['elapsed_s'] / 3600:.2f} h used before) -> {args.out_dir}", flush=True)
    try:
        study.run()
    finally:
        study.runner.close()


if __name__ == "__main__":
    main()
