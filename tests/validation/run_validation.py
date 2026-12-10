"""Validation of tuned settings on logs that are in neither the tuning nor the benchmark, so choosing between settings
does not use the test set; with --log-set benchmark the same on the 10 benchmark logs. Each version is a study folder
with best_parameters_bo.csv (e.g. tests/smac/results_budget_gtm from tests/smac/tune_budget.py) and is run with
exactly that setting and the repository's src/; the first version is the base of the paired tests.

Versions (--versions NAME=FOLDER ..., FOLDER relative to the repository, to tests/bayesian_optimization for the old
Optuna studies, or absolute). Default: restricted=tests/smac/results_lv_restricted (the setting of best_parameters.csv).
Columns of earlier versions' settings (first_sample, first_population) are ignored: the code is fixed to the
baseline.
Settings files of the versions before 24 Nov 2026 (rates instead of counts) are no longer run.

Validation logs (event_logs/bo_candidates): BPIC15_1f, 2f, 4f, 5f (BPI Challenge 2015 municipalities, filtered by
Augusto et al. 2019; 65-82 activities), Receipt (WABO receipt phase; 27 activities) and Hospital Billing (100,000
cases). BPIC15_3f is a tuning log since the SMAC tuning (--logs chooses). Runs: --seeds seeds (default 11), 60 s time
limit, stagnation limit 50, pm4py metrics on the full log (30-minute timeout per metric by default).

Outputs (--out-dir; default results_validation or results_benchmark next to this file):
    table_runs.csv                      one row per run (resumable: running the command again skips finished runs)
    trees.jsonl                         each run's tree (bo_common.tree_record), so its metrics can be computed again
    table_summary_mean/median.csv/.md   per log and version, with the best F1 of the runs and how far the runs are
                                        below it (mean or median gap, and the largest)
    stats.md                            the settings of each version; paired Wilcoxon tests against the first version
                                        and for each pair of --pairs A:B (same log and seed); mean rank on F1;
                                        variants kept per log; first population
    variants_kept.png                   variants each version keeps per log
    rules.csv, rules_<version>.png      what coverage, cap and floor keep on each log, per version
The versions are compared first on GTM's objective on the full log, which every run has; F1 and pm4py's other metrics
are over the runs whose metrics finished within --eval-timeout (status eval_timeout: they did not; their number is in
the tables). --recompute-timeouts [SECONDS] computes those metrics again from the saved trees with that limit per step
(none without SECONDS), one tree at a time with its token replay spread over the cores (--replay-workers; the same
numbers as pm4py's, bo_common.replay_metrics), and updates table_runs.csv in both folders (recompute_limit_s,
recompute_s); runs from before 8 Dec 2026 have no saved tree. Since 8 Dec 2026 fitness and generalization come from
one token replay (before, pm4py replayed the log once for each), on a net that makes pm4py's numbers the same every
time (bo_common.pm4py_net; before, a tree with many silent transitions could get a different fitness from one
evaluation to the next), and a run's metrics stop when they add more than --eval-memory-gb (default 2 GB) to its
process, like past --eval-timeout: the replay of a big tree grows slowly for as long as it runs (the first mutation
job's timed-out runs reached 3-15 GB in 30 minutes, and the second ran the machine out of memory).
Each run has no time limit: it stops after --stagnation-limit generations without improvement. Its outputs go to
<out-dir>_no_limit, and the same run stopped at --time-limit (60 s) goes to <out-dir>: the tree it had then (the best
on L_f after the last generation that ended by then; with final_selection full the champion the budgeted final choice
picks from the champions found by then, the search ending 2.5 % of the time limit early and the candidates judged
within that budget, as a run with the time limit does), its metrics and the generations by then. A run that stopped
before the time limit gives the same row in both (with final_selection full: its candidates judged within the budget).
table_runs.csv says whether a run went past the time limit (passed_cut). --timed-runs runs with a real time limit
instead (one folder, as before 7 Dec 2026).

Memory: every run gets a fresh process, and runs are only started while their estimated memory fits the budget
(--memory-gb x --memory-share): a log's highest measured peak (its finished runs, or --memory-from) x --mem-margin.

Usage (from the repository root):
    python tests/validation/run_validation.py --logs BPIC15_1f BPIC15_2f BPIC15_4f BPIC15_5f Receipt HospBilling
    python tests/validation/run_validation.py --log-set benchmark --versions a=tests/smac/results_lv_restricted b=FOLDER
    python tests/validation/run_validation.py --plot-only
    python tests/validation/run_validation.py --out-dir FOLDER --versions ... --recompute-timeouts
"""
import argparse
import copy
import csv
import json
import os
import random
import statistics
import sys
import time
import multiprocessing as mp
from multiprocessing.connection import wait as wait_any

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tests", "bayesian_optimization"))
import bo_common as C  # noqa: E402  (pm4py metrics, core count, csv helpers)

C.limit_threads()

VALIDATION_LOGS = {
    "BPIC15_1f": "BPIC15_1f.xes", "BPIC15_2f": "BPIC15_2f.xes", "BPIC15_3f": "BPIC15_3f.xes",
    "BPIC15_4f": "BPIC15_4f.xes", "BPIC15_5f": "BPIC15_5f.xes",
    "Receipt": "Receipt phase of an environmental permit application process (\u2018WABO\u2019), CoSeLoG project.xes",
    "HospBilling": "Hospital Billing - Event Log.xes",
}
BENCHMARK_LOGS = {
    "2020-rfp": "RequestForPayment.xes", "2020-dd": "DomesticDeclarations.xes",
    "2013-op": "BPI_Challenge_2013_open_problems.xes", "2020-ptc": "PrepaidTravelCost.xes",
    "RTF": "Road_Traffic_Fine_Management_Process.xes", "2020-id": "InternationalDeclarations.xes",
    "2020-pl": "PermitLog.xes", "2013-i": "BPI_Challenge_2013_incidents.xes",
    "2019": "BPI_Challenge_2019.xes", "2017": "BPI Challenge 2017.xes",
}
LOG_SETS = {"validation": (VALIDATION_LOGS, "bo_candidates", "results_validation"),
            "benchmark": (BENCHMARK_LOGS, "test", "results_benchmark")}
FILES = dict(VALIDATION_LOGS, **BENCHMARK_LOGS)  # every log's file name (worker processes look up here)
LOGS = dict(VALIDATION_LOGS)  # the logs of this run (--log-set); set in main()
RULE_LOGS = dict(LOGS)
RULE_FIELDS = ["log", "version", "coverage_rate", "min_support", "floor_rate", "cases", "variants",
               "coverage", "cap", "floor", "kept"]
DEFAULT_VERSIONS = ["restricted=tests/smac/results_lv_restricted"]
PALETTE = ["#2a78d6", "#eb6834", "#1baf7a", "#e87ba4", "#7a5af5", "#c9a227"]
MARKERS = ["o", "s", "^", "D", "v", "P"]
# filled in main() from --versions
VERSIONS, LABEL, COLOR, MARKER = {}, {}, {}, {}
BASE, NEWS = None, ()
PAIRS = []   # (a, b): b tested against a; every version against the first, plus --pairs (pairs_of)
NO_LIMIT_SUFFIX = "_no_limit"   # the folder of the same test without a time limit: <out-dir>_no_limit
TREES_FILE = "trees.jsonl"   # per folder: one line per run, {log, version, seed, tree: bo_common.tree_record}
PM4PY_METRICS = ("f1", "fitness", "precision", "simplicity", "generalization")


def pairs_of(versions, extra):
    """The paired comparisons: every version against the first, then each extra "A:B" (B against A)."""
    pairs = [(versions[0], v) for v in versions[1:]]
    for spec in extra or []:
        a, _, b = spec.partition(":")
        if a not in versions or b not in versions or a == b:
            sys.exit(f"--pairs takes A:B with two of the versions {versions}, not {spec!r}")
        if (a, b) not in pairs:
            pairs.append((a, b))
    return pairs
TABLE_FIELDS = ["log", "version", "seed", "status", "f1", "fitness", "precision", "generalization", "simplicity",
                "objective", "variants_kept", "generations", "time_s", "children", "peak_mem_gb", "error",
                "full_objective", "tournaments",
                "rejected_same_as_parent", "rejected_duplicate", "first_inductive", "first_repeats",
                "tree_nodes", "tree_depth",   # the final tree's size (not in results files from before 3 Dec 2026)
                # final_selection full: the champions, how many were judged on the full log, the chosen one's position
                # counted back from the last (0: the best on L_f), its gain on the full log over the last one, seconds
                "final_champions", "final_judged", "final_position", "final_gain", "final_seconds", "final_reserve",
                # the budgeted final choice (final_selection full): the full log's setup and whether it was skipped
                "final_setup", "final_skipped",
                # mutation_count (GNN v3: 2): mutated children made with k mutations, of them evaluated, of those
                # better than their best parent (src/MutationCount.py)
                "children_k1", "children_k2", "children_k3", "evaluated_k1", "evaluated_k2", "evaluated_k3",
                "improved_k1", "improved_k2", "improved_k3",
                # a row of <out-dir> cut from a run without a time limit: the time limit (s) and whether the run went
                # past it (empty: a run with a real time limit, or a row of <out-dir>_no_limit)
                "cut_s", "passed_cut",
                # --recompute-timeouts: pm4py's metrics computed again from the saved tree after a timeout, with this
                # limit per metric (0: none), and the seconds they took then
                "recompute_limit_s", "recompute_s",
                # 1: the search of a run without a time limit stopped at --max-run-s (GeneticAlgorithm max_seconds)
                "capped"]
# what a row cut at the time limit leaves empty when the run went past it (counted over the whole run)
CUT_BLANK = ("children", "tournaments", "rejected_same_as_parent", "rejected_duplicate", "children_k1", "children_k2",
             "children_k3", "evaluated_k1", "evaluated_k2", "evaluated_k3", "improved_k1", "improved_k2",
             "improved_k3")
# per log and version: the best F1 of the runs and how far the runs are below it (the mean or median gap, and the
# largest: the worst run)
BEST_COL = "Best F1"
GAP_COLS = {"mean": "Gap to best F1 (mean)", "median": "Gap to best F1 (median)"}
WORST_COL = "Gap to best F1 (largest)"
NO_F1_COL = "Runs without F1"   # runs whose pm4py metrics timed out (status eval_timeout)
# wins / losses of the paired tests: a difference of more than this (full objective: the gain GTM counts as better)
TIE = {"full_objective": 0.05}


def wins_losses(diffs, metric):
    tie = TIE.get(metric, 1e-9)
    return f"{sum(d > tie for d in diffs)} / {sum(d < -tie for d in diffs)}"
# objective: GTM's objective of the final tree on the version's own filtered log (only comparable within a version);
# full_objective: the same objective on the full log (comparable between versions; empty in older result files)
# The versions are compared first on full_objective, which every run has; pm4py's metrics (F1 ...) only where they
# finished within --eval-timeout
METRICS = ["full_objective", "f1", "fitness", "precision", "generalization", "simplicity", "objective", "time_s"]
HEAD = {"f1": "F1-score", "fitness": "Fitness", "precision": "Precision", "generalization": "Generalization",
        "simplicity": "Simplicity", "full_objective": "Objective (full log)", "objective": "Objective (filtered log)",
        "time_s": "Time (s)"}
# the columns of a setting (best_parameters.csv)
SETTING_KEYS = ["population_size", "elite_count", "random_count", "tournament_size", "tournament_mutation_rate",
                "crossover_probability", "log_filtering", "coverage", "min_support", "activity_floor",
                # the mutation chooser (optional; src/utils.CHOOSER_KEYS): none = GTM's random choice
                "chooser", "gnn_model", "gnn_tau", "gnn_eps", "gnn_detail_model", "gnn_detail_tau",
                "gnn_detail_eps", "gnn_detail_share",
                # the final tree (optional; src/utils.FINAL_KEYS): filtered (as GTM was) or full
                "final_selection",
                # mutations per mutated child (optional; src/utils.MUTATION_KEYS): empty or 1 (as GTM was), 2, 3
                "mutation_count",
                # the models of a child's second and later mutations (optional; src/utils.STEP_KEYS; GNN v3)
                "gnn_step_model", "gnn_step_detail_model",
                # how a tree is evaluated (optional; src/utils.EVALUATION_KEYS): pm4py (as GTM was), direct or fast
                "evaluation",
                # the version's own stagnation limit (optional; tests/smac/tune_budget.py): replaces --stagnation-limit
                # for its runs
                "stagnation_limit",
                # the GTM paper's published code (algorithm = original; tests/original_gtm/original.py)
                "algorithm", "random_creation_rate", "elite_rate", "generator", "tournament_rate"]
RULE_KEYS = ("coverage", "min_support", "activity_floor")   # our filter (not the original's)


def original_module():
    """tests/original_gtm/original.py: runs the GTM paper's published code (versions with algorithm = original)."""
    sys.path.insert(0, os.path.join(ROOT, "tests", "original_gtm"))
    import original
    return original


def has_rules(settings):
    return all(settings.get(k) not in (None, "") for k in RULE_KEYS)


def load_settings(path, version):
    """The chosen setting of a study (best_parameters_bo.csv): the CSV row with the known columns, as text."""
    from src.utils import check_removed
    with open(path, newline="", encoding="utf-8") as fh:
        row = next(csv.DictReader(fh))
    try:   # a setting of an option that was removed (src/utils.REMOVED_SETTINGS) is not run as something else
        check_removed(row)
    except ValueError as e:
        sys.exit(f"{path}: {e}")
    return {k: row[k] for k in SETTING_KEYS if row.get(k) not in (None, "")}


def stagnation_of(settings, default):
    """A version's stagnation limit: its stagnation_limit column (a tuned version), else the script's."""
    v = str(settings.get("stagnation_limit") or "").strip()
    return int(float(v)) if v else default


def hp_arguments(settings):
    """The arguments of src/utils.build_hyperparameters for a setting (from load_settings)."""
    from src.utils import hyperparameters_from_row
    return hyperparameters_from_row(settings)


def study_folder(version, folder):
    """A version's study folder: absolute, relative to the repository, or (the old Optuna studies) relative to
    tests/bayesian_optimization."""
    if "@" in folder:
        sys.exit(f"version {version}: running another copy of the code (@CODE) is no longer supported; the frozen "
                 f"baselines were removed (check out the old commit instead)")
    if os.path.isabs(folder):
        return folder
    for base in (ROOT, os.path.join(ROOT, "tests", "bayesian_optimization")):
        if os.path.isdir(os.path.join(base, folder)):
            return os.path.join(base, folder)
    return os.path.join(ROOT, folder)


def rate_rule_parts(el, coverage, min_support, activity_floor):
    """How many variants each part of the variant filtering keeps on its own, and all together (for the figures):
        variants  all variants of the log
        coverage  the most frequent variants until they cover `coverage` of the cases (no cap)
        cap       the variants that each cover at least `min_support` of the cases
        floor     the activity floor alone (started from no kept variants)
        kept      the whole filter (Filtering.filter_eventlog_rates)"""
    from src.Filtering import Filtering
    order, trace_freq, _ = Filtering._variants(el)
    total = len(el.traces)
    return {"cases": total, "variants": len(order),
            "coverage": len(Filtering._coverage_list(order, trace_freq, total, coverage, 0.0)),
            "cap": sum(1 for k in order if trace_freq[k] >= min_support * total),
            "floor": len(Filtering._apply_floor([], order, trace_freq, activity_floor)),
            "kept": len(Filtering._apply_floor(Filtering._coverage_list(order, trace_freq, total, coverage, min_support),
                                               order, trace_freq, activity_floor))}


def run_rules(task):
    """Variants each part of the rate rule keeps on one log, for every version (in a worker process)."""
    from src.FileLoader import FileLoader
    from src.SupressPrints import SuppressPrints
    out = {"kind": "rules", "log": task["log"], "status": "ok", "error": "", "rows": []}
    try:
        with SuppressPrints():
            el = FileLoader.load_eventlog(os.path.join(task["logs_dir"], FILES[task["log"]]))
        for v, s in task["all_settings"].items():
            if not has_rules(s):   # the original's filter has no such rule
                continue
            s = {k: float(s[k]) for k in RULE_KEYS}  # settings are text
            parts = rate_rule_parts(el, s["coverage"], s["min_support"], s["activity_floor"])
            out["rows"].append(dict(log=task["log"], version=v, coverage_rate=s["coverage"],
                                    min_support=s["min_support"], floor_rate=s["activity_floor"],
                                    **parts))
    except Exception as e:
        out["status"] = "error"
        out["error"] = f"{type(e).__name__}: {e}"[:300]
    return out


def watch_run(ga):
    """Notes after every generation the time (seconds since the run's start) and, when the best tree so far changed,
    (generation, seconds, objective on L_f, the tree): the champions of our GTM (GeneticAlgorithm.champions) and the
    same for the paper's GTM. Returns (changes, generation times), filled while the run goes."""
    changes, times = [], []
    best = {"fitness": None}
    observe = ga.monitor.observe

    def watch(generation, population, *rest):
        observe(generation, population, *rest)
        elapsed = time.time() - ga.start_time
        times.append(elapsed)
        tree = population.get_best_tree()
        f = tree.get_fitness()
        if f is not None and (best["fitness"] is None or f > best["fitness"]):
            best["fitness"] = f
            changes.append((len(times) - 1, elapsed, f, tree))
    ga.monitor.observe = watch
    return changes, times


def cut_choice(changes, times, cut, selection, judge_tree, setup):
    """What a run with a time limit of `cut` seconds would have returned, from the record of a run without one
    (watch_run): (index into changes, generations by then, whether the run went past the limit, final-choice fields,
    seconds of the final choice). The search of a run with final_selection full ends FINAL_BUDGET_SHARE of the time
    limit early; then, as GeneticAlgorithm._final_choice_budget, the candidates of the champions found by then are
    judged in their order within the budget (setup: the full log's setup, measured in the run; judge_tree(tree): the
    full-log objective or None), and the best is picked (ties to the newer). Other versions: the best tree on L_f
    after the last generation that ended within the limit (at least the first generation)."""
    from src.GeneticAlgorithm import FINAL_BUDGET_SHARE, FINAL_SETUP_SHARE, final_candidates
    full = selection == "full"
    search = cut - FINAL_BUDGET_SHARE * cut if full else cut
    n = max(1, sum(1 for c in changes if c[1] <= search))
    generations = max(1, sum(1 for t in times if t <= search))
    passed = bool(times) and times[-1] > search
    if not full:
        return n - 1, generations, passed, {}, 0.0
    budget = FINAL_BUDGET_SHARE * cut
    order = final_candidates(n)
    skipped = setup > FINAL_SETUP_SHARE * budget
    judged, elapsed = {}, setup
    if not skipped:
        for k, i in enumerate(order):
            if k > 0 and elapsed >= budget:
                break
            t0 = time.perf_counter()
            judged[i] = judge_tree(changes[i][3])
            elapsed += time.perf_counter() - t0
    scored = [i for i in order if judged.get(i) is not None]
    pick = max(scored, key=lambda i: (judged[i], i)) if scored else n - 1
    newest = judged.get(n - 1)
    info = dict(final_champions=n, final_judged=len(scored), final_position=n - 1 - pick,
                final_gain=round(judged[pick] - newest, 4) if scored and newest is not None else "",
                final_seconds=round(elapsed, 3), final_setup=round(setup, 3), final_skipped=int(skipped))
    return pick, generations, passed, info, elapsed


def cut_row(task, out, ga, hp, el, original, changes, times, final_tree, full_objective):
    """The row of <out-dir>: the run (without a time limit) stopped at task["cut"] seconds (cut_choice)."""
    from src.GeneticAlgorithm import GeneticAlgorithm, call_with_big_stack
    from src.SupressPrints import SuppressPrints
    cut = task["cut"]
    row = {k: v for k, v in out.items() if not k.startswith("_")}
    row["cut_s"] = cut
    if out["status"] == "error" or not changes:
        return row
    selection = None if original is not None else hp.get("final_selection")
    judge = None
    if selection == "full":
        with SuppressPrints():
            judge = GeneticAlgorithm._full_log_objective(hp["objective"], el, lean=True)
    setup = float((getattr(ga, "final_choice", None) or {}).get("setup") or 0.0)

    def judge_tree(tree):
        return call_with_big_stack(GeneticAlgorithm._judge, judge, tree)
    pick, generations, passed, info, seconds = cut_choice(changes, times, cut, selection, judge_tree, setup)
    row.update(info)
    row["passed_cut"] = int(passed)
    row["generations"] = generations
    row["objective"] = round(changes[pick][2], 4)
    if passed:
        row["time_s"] = cut
        for k in CUT_BLANK:
            row[k] = ""
    elif selection == "full":
        row["time_s"] = round(times[-1] + seconds, 2)
    tree = changes[pick][3]
    tree = original.to_our_tree(tree) if original is not None else tree
    if tree is final_tree or str(tree) == str(final_tree):
        row["_tree"] = out.get("_tree")
        return row   # the run's own final tree: its metrics
    for k in PM4PY_METRICS:
        row[k] = ""
    row["status"], row["error"] = "ok", ""
    try:
        row["_tree"] = C.tree_record(tree)
        row["tree_nodes"], row["tree_depth"] = C.tree_size(tree)
        with SuppressPrints():
            row["full_objective"] = round(call_with_big_stack(full_objective.fitness, tree), 4)
        row.update(C._pm4py_metrics(el, tree, task["eval_timeout"], memory_gb=task.get("eval_memory_gb")))
    except Exception as e:
        row["status"] = "error"
        row["error"] = f"{type(e).__name__}: {e}"[:300]
    return row


def run(task):
    """One GTM run, or the rules counts of one log (in a worker process). With task["cut"] (a run without a time
    limit): also the row of the same run stopped at that many seconds, as out["_cut"] (cut_row)."""
    if task.get("kind") == "rules":
        return run_rules(task)
    if task.get("kind") == "metrics":
        return recompute_metrics(task)
    import numpy as np
    from src.FileLoader import FileLoader
    from src.Objective import Objective
    from src.utils import build_hyperparameters
    from src.GeneticAlgorithm import GeneticAlgorithm, call_with_big_stack
    from src.SupressPrints import SuppressPrints

    out = {"log": task["log"], "version": task["version"], "seed": task["seed"], "status": "ok", "error": ""}
    try:
        with SuppressPrints():
            el = FileLoader.load_eventlog(os.path.join(task["logs_dir"], FILES[task["log"]]))
        random.seed(task["seed"])
        np.random.seed(task["seed"])
        original = original_module() if str(task["settings"].get("algorithm", "")).lower() == "original" else None
        cut = task.get("cut")
        if original is not None:   # the GTM paper's published code; its tree is scored like every other version's
            ga, hp = original.new_run(task["settings"])
            mutator = hp["mutator"]
            changes, times = watch_run(ga) if cut else (None, None)
            t0 = time.time()
            with SuppressPrints():
                tree_o = original.run_ga(ga, hp, el, task["time_limit"], task["stagnation_limit"])
            out["time_s"] = round(time.time() - t0, 2)
            tree = original.to_our_tree(tree_o)
        else:
            hp = build_hyperparameters(**hp_arguments(task["settings"]))
            mutator = hp["mutator"]
            ga = GeneticAlgorithm()
            changes, times = watch_run(ga) if cut else (None, None)
            t0 = time.time()
            with SuppressPrints():
                tree = ga.run(eventlog=el, stagnation_limit=task["stagnation_limit"], time_limit=task["time_limit"],
                              max_seconds=task.get("max_run_s") if task["time_limit"] is None else None, **hp)
            out["time_s"] = round(time.time() - t0, 2)
            out["capped"] = int(ga.capped)
        out["generations"] = len(ga.monitor.generations)
        chooser = getattr(mutator, "chooser", None)
        if hasattr(chooser, "summary"):   # the GNN chooser: its time and calls (gnn_stats.csv)
            out["_gnn"] = dict(mutator.gnn_summary() if hasattr(mutator, "gnn_summary") else chooser.summary(),
                               run_seconds=out["time_s"])   # with a step chooser (GNN v3d): both added up
        fitness = tree.get_fitness()
        out["objective"] = round(fitness, 4) if fitness is not None else ""
        out["tree_nodes"], out["tree_depth"] = C.tree_size(tree)
        full = Objective(dict(C.OBJECTIVE))
        with SuppressPrints():   # with GTM's big stack: a very deep final tree must not end in a RecursionError
            full.set_event_log(el)
            out["full_objective"] = round(call_with_big_stack(full.fitness, tree), 4)
        out["variants_kept"] = (original.variants_kept(hp) if original is not None
                                else len(ga.filtered_eventlog.traces))
        choice = getattr(ga, "final_choice", None) if original is None else None
        if choice:   # final_selection full (src/GeneticAlgorithm._final_choice_budget)
            out.update(final_champions=choice["champions"], final_judged=choice["judged"],
                       final_position=choice["position"], final_gain=choice["gain"], final_seconds=choice["seconds"],
                       final_reserve=round(ga.final_reserve, 3) if ga.final_reserve is not None else "",
                       final_setup=choice.get("setup", ""), final_skipped=int(choice["skipped"]) if "skipped" in
                       choice else "")
        out.update({k: getattr(mutator, "ours_stats", {}).get(k, "") for k in (
            "children", "tournaments", "rejected_same_as_parent", "rejected_duplicate", "first_inductive", "first_repeats")})
        count = getattr(mutator, "mutation_count", None)
        if count is not None:   # GNN v3: two mutations per mutated child
            out.update({k: v for k, v in count.summary().items() if k in TABLE_FIELDS})
        out["_tree"] = C.tree_record(tree)   # trees.jsonl
        out.update(C._pm4py_metrics(el, tree, task["eval_timeout"], memory_gb=task.get("eval_memory_gb")))
        if cut:
            out["_cut"] = cut_row(task, out, ga, hp, el, original, changes, times, tree, full)
    except Exception as e:
        out["status"] = "error"
        out["error"] = f"{type(e).__name__}: {e}"[:300]
        if task.get("cut") and "_cut" not in out:
            out["_cut"] = dict({k: v for k, v in out.items() if not k.startswith("_")}, cut_s=task["cut"])
    try:
        import resource
        out["peak_mem_gb"] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024 ** 2, 2)  # KB on Linux
        if "_cut" in out:
            out["_cut"]["peak_mem_gb"] = out["peak_mem_gb"]
    except Exception:
        pass
    return out


def recompute_metrics(task):
    """pm4py's metrics of a saved tree on the full log (--recompute-timeouts; in a worker process), with
    task["eval_timeout"] seconds per metric (0: no limit)."""
    from src.FileLoader import FileLoader
    from src.SupressPrints import SuppressPrints
    out = {"kind": "metrics", "job": task["job"], "log": task["log"], "status": "ok", "error": ""}
    try:
        with SuppressPrints():
            el = FileLoader.load_eventlog(os.path.join(task["logs_dir"], FILES[task["log"]]))
        tree = C.tree_from_record(task["tree"])
        t0 = time.time()
        out.update(C._pm4py_metrics(el, tree, task["eval_timeout"], task.get("replay_workers", 1),
                                    task.get("eval_memory_gb"), task.get("worker_memory_gb")))
        out["seconds"] = round(time.time() - t0, 1)
    except Exception as e:
        out["status"] = "error"
        out["error"] = f"{type(e).__name__}: {e}"[:300]
    try:
        import resource
        out["peak_mem_gb"] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024 ** 2, 2)
    except Exception:
        pass
    return out


def run_key(r):
    return r["log"], r["version"], str(r["seed"])


def append_tree(out_dir, row, record):
    """One run's tree to <out_dir>/trees.jsonl."""
    with open(os.path.join(out_dir, TREES_FILE), "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"log": row["log"], "version": row["version"], "seed": row["seed"], "tree": record},
                            ensure_ascii=False) + "\n")


def read_trees(out_dir):
    """(log, version, seed) -> the tree record of the latest line of <out_dir>/trees.jsonl."""
    trees, path = {}, os.path.join(out_dir, TREES_FILE)
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                if line.strip():
                    d = json.loads(line)
                    trees[run_key(d)] = d["tree"]
    return trees


def update_rows(path, changes):
    """Rewrites table_runs.csv with the latest row of each run in changes ((log, version, seed) -> values) updated;
    the other rows as they were, new columns at the end."""
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        fields, rows = list(reader.fieldnames or []), list(reader)
    fields += [k for vals in changes.values() for k in vals if k not in fields and k in TABLE_FIELDS]
    fields = list(dict.fromkeys(fields))
    last = {run_key(r): i for i, r in enumerate(rows)}
    for k, vals in changes.items():
        if k in last:
            rows[last[k]].update(vals)
    tmp = path + ".tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, path)


def recompute_timeouts(args, tests):
    """--recompute-timeouts: pm4py's metrics again for the runs whose metrics timed out (status eval_timeout), from
    their saved trees, with args.recompute_timeouts seconds per step (0: no limit); each distinct tree once, one at a
    time, its token replay spread over --replay-workers processes (bo_common.replay_metrics: pm4py's numbers). Each
    result goes into table_runs.csv of every folder with that tree at once (a stop loses only the tree running)."""
    limit = args.recompute_timeouts
    cores, _ = C.physical_cores()
    replay_workers = args.replay_workers or cores
    # one tree at a time: half the budget for the replay processes together, half for the process that runs the rest
    budget = (args.memory_gb or memory_limit_gb()) * args.memory_share
    memory = dict(eval_memory_gb=budget / 2, worker_memory_gb=budget / 2 / replay_workers)
    jobs, places, missing = {}, {}, []
    own_rows = []
    for test in tests:
        path = os.path.join(test.out_dir, "table_runs.csv")
        rows = latest(C.read_csv(path), run_key)
        own_rows += rows
        trees = read_trees(test.out_dir)
        for r in rows:
            if r["status"] != "eval_timeout":
                continue
            record = trees.get(run_key(r))
            if record is None:
                missing.append((test.out_dir, run_key(r)))
                continue
            job = (r["log"], json.dumps(record, ensure_ascii=False))
            if job not in jobs:
                jobs[job] = dict(kind="metrics", job=len(jobs), log=r["log"], logs_dir=args.logs_dir, tree=record,
                                 eval_timeout=limit, nodes=len(record), replay_workers=replay_workers, **memory)
            places.setdefault(jobs[job]["job"], []).append((path, run_key(r)))
    if missing:
        print(f"{len(missing)} timed-out runs have no saved tree (made before 8 Dec 2026, or a run that stopped "
              f"early): left as they are", flush=True)
    tasks = sorted(jobs.values(), key=lambda t: -t["nodes"])   # the biggest trees (the slowest) first
    if not tasks:
        print("no timed-out runs with a saved tree")
        return
    start_memory(args, own_rows)
    print(f"{len(tasks)} trees of {sum(len(p) for p in places.values())} timed-out rows to compute again "
          f"({'no limit' if not limit else f'{limit:.0f} s per step'}), one at a time, each replay over "
          f"{replay_workers} processes (at most {memory['worker_memory_gb']:.1f} GB more each)", flush=True)

    def handle(r, i):
        values = {k: "" for k in PM4PY_METRICS}
        values.update({k: r[k] for k in PM4PY_METRICS if k in r})
        # ok, or eval_timeout again (within a limit); an error keeps the timeout and says why the second try failed
        values.update(status="eval_timeout" if r["status"] == "error" else r["status"], error=r["error"],
                      recompute_limit_s=f"{limit:g}", recompute_s=r.get("seconds", ""))
        by_path = {}
        for path, key in places[r["job"]]:
            by_path.setdefault(path, {})[key] = values
        for path, changes in by_path.items():
            update_rows(path, changes)
        print(f"[{time.strftime('%H:%M:%S')}] {i}/{len(tasks)} {r['log']} ({len(places[r['job']])} rows): "
              f"{values['status']} F1 {values.get('f1') or '-'} in {r.get('seconds', '?')} s {r['error']}", flush=True)
    run_tasks(tasks, args, 1, budget, handle)


def _rss_gb(pid):
    """A process's resident memory in GB (0 if it is gone or there is no /proc)."""
    try:
        with open(f"/proc/{pid}/statm") as fh:
            return int(fh.read().split()[1]) * os.sysconf("SC_PAGE_SIZE") / 1024 ** 3
    except (OSError, ValueError, AttributeError):
        return 0.0


def _task_process(fn, task, conn):
    """A worker process: fn(task) sent back through conn."""
    try:
        result = fn(task)
    except BaseException as e:   # fn records its own errors; this is for what escapes it
        result = {"kind": task.get("kind"), "job": task.get("job"), "log": task.get("log"),
                  "version": task.get("version"), "seed": task.get("seed"), "rows": [], "status": "error",
                  "error": f"{type(e).__name__}: {e}"[:300]}
    conn.send(result)
    conn.close()


def run_tasks(tasks, args, workers, budget, handle, fn=None, stopped=None):
    """Runs tasks with fn (default run) in a fresh spawned process each, at most `workers` at a time, starting each
    (in order) while the estimated memory of those running fits the budget (a big one waits until enough is free);
    handle(result, i) for each result as it comes. A GTM run (a task without a kind) whose process grows past
    --run-memory-gb, or is still going --run-kill-s seconds after it started, is stopped (killed) and
    stopped(task, reason, i) is called (default: printed), so one runaway run cannot take the whole job past the
    machine's memory (8 Dec 2026: one run of the second mutation job grew until UCloud killed the job)."""
    fn = fn or run
    ctx = mp.get_context("spawn")
    pending, running, i = list(tasks), {}, 0   # running: connection -> (process, task, memory estimate, start)
    memory_cap, kill_after = getattr(args, "run_memory_gb", 0) or 0, getattr(args, "run_kill_s", 0) or 0
    while pending or running:
        j = 0
        while j < len(pending) and len(running) < workers:
            need = estimate_gb(pending[j], args)
            if not running or sum(r[2] for r in running.values()) + need <= budget:
                task = pending.pop(j)
                receive, send = ctx.Pipe(duplex=False)
                process = ctx.Process(target=_task_process, args=(fn, task, send))
                process.start()
                send.close()
                running[receive] = (process, task, need, time.time())
            else:
                j += 1
        for conn in wait_any(list(running), timeout=2.0):
            process, task, _, _ = running.pop(conn)
            try:
                result = conn.recv()
            except EOFError:   # the process ended without a result (killed from outside, a crash)
                result = None
            conn.close()
            process.join()
            i += 1
            if result is None:
                reason = f"the run's process ended without a result (exit code {process.exitcode})"
                (stopped or _print_stopped)(task, reason, i)
            else:
                handle(result, i)
        now = time.time()
        for conn, (process, task, _, start) in list(running.items()):
            if task.get("kind"):
                continue
            reason = None
            if kill_after and now - start > kill_after:
                reason = f"stopped after {kill_after:g} s (--run-kill-s)"
            elif memory_cap:
                gb = _rss_gb(process.pid)
                if gb > memory_cap:
                    reason = f"stopped at {gb:.1f} GB, past --run-memory-gb {memory_cap:g}"
            if reason:
                process.kill()
                process.join()
                conn.close()
                running.pop(conn)
                i += 1
                (stopped or _print_stopped)(task, reason, i)


def _print_stopped(task, reason, i):
    print(f"[{time.strftime('%H:%M:%S')}] {i} {task.get('log')} {task.get('version')} seed {task.get('seed')}: "
          f"{reason}", flush=True)


def memory_limit_gb():
    """Memory this job may use: the container's limit (cgroup), else the machine's memory."""
    for path in ("/sys/fs/cgroup/memory.max", "/sys/fs/cgroup/memory/memory.limit_in_bytes"):
        try:
            with open(path) as fh:
                v = fh.read().strip()
            if v != "max" and int(v) < 1 << 60:
                return int(v) / 1024 ** 3
        except (OSError, ValueError):
            pass
    try:
        with open("/proc/meminfo") as fh:
            for line in fh:
                if line.startswith("MemTotal:"):
                    return int(line.split()[1]) / 1024 ** 2
    except OSError:
        pass
    return 16.0


MEASURED = {}  # log -> the highest peak memory (GB) of its finished runs (learn_memory)


def learn_memory(rows):
    """Note the peak memory of finished runs (peak_mem_gb of table_runs.csv rows)."""
    for r in rows:
        try:
            gb = float(r.get("peak_mem_gb") or "")
        except (TypeError, ValueError):
            continue
        if r.get("log"):
            MEASURED[r["log"]] = max(MEASURED.get(r["log"], 0.0), gb)


def estimate_gb(task, args):
    """Estimated memory of a run: the highest peak of the log's finished runs times --mem-margin, or, before any run
    of the log has finished, .xes size times --mem-factor (about right for 2019, 25 % too high for 2017)."""
    if task.get("kind") != "rules" and task["log"] in MEASURED:
        return MEASURED[task["log"]] * getattr(args, "mem_margin", 1.05) + 0.2
    size_gb = os.path.getsize(os.path.join(task["logs_dir"], FILES[task["log"]])) / 1024 ** 3
    return 0.4 + size_gb * args.mem_factor


def add_memory_options(ap):
    ap.add_argument("--memory-gb", type=float, default=0, help="memory to plan with (default: the job's limit)")
    ap.add_argument("--memory-share", type=float, default=0.8, help="share of that memory runs may use (default 0.8)")
    ap.add_argument("--mem-factor", type=float, default=35,
                    help="estimated memory of a run before one of its log has finished = .xes size times this (35)")
    ap.add_argument("--mem-margin", type=float, default=1.05,
                    help="estimated memory of a run = the highest measured peak of its log times this (1.05)")
    ap.add_argument("--memory-from", nargs="*", default=[],
                    help="table_runs.csv files of earlier runs whose measured peak memory to start from")


def start_memory(args, own_rows):
    """The measured peaks to start with: --memory-from files and this run's own finished runs."""
    for path in args.memory_from:
        if os.path.exists(path):
            learn_memory(C.read_csv(path))
    learn_memory(own_rows)
    if MEASURED:
        print("estimated memory per run from measured peaks: " + ", ".join(
            f"{lg} {gb * args.mem_margin + 0.2:.1f} GB" for lg, gb in sorted(MEASURED.items(), key=lambda x: -x[1])
            if gb >= 1), flush=True)


# ------------------------------------------------------------------------------------------------ outputs
def latest(rows, key):
    last = {}
    for r in rows:
        last[key(r)] = r
    return list(last.values())


def finished_rows(args):
    """The latest row of each finished run: ok, or eval_timeout (pm4py's metrics missing; the objective there)."""
    return [r for r in latest(C.read_csv(os.path.join(args.out_dir, "table_runs.csv")),
                              lambda r: (r["log"], r["version"], r["seed"]))
            if r["status"] in ("ok", "eval_timeout") and (r.get("f1") or r.get("full_objective"))]


def has(r, m):
    return r.get(m) not in (None, "")


def table_outputs(args, rows):
    logs = [lg for lg in LOGS if any(r["log"] == lg for r in rows)]
    missing_f1 = any(not has(r, "f1") for r in rows)
    for agg_name, agg in (("mean", statistics.mean), ("median", statistics.median)):
        out, per_version = [], {}
        for log in logs:
            for v in VERSIONS:
                rs = [r for r in rows if r["log"] == log and r["version"] == v]
                if not rs:
                    continue
                row = {"Log Name": log, "Discovery Method": LABEL[v], "Runs": len(rs)}
                f1s = [float(r["f1"]) for r in rs if has(r, "f1")]
                if missing_f1:
                    row[NO_F1_COL] = len(rs) - len(f1s)
                for m in METRICS:
                    vals = [float(r[m]) for r in rs if has(r, m)]
                    row[HEAD[m]] = round(agg(vals), 4) if vals else ""
                best = max(f1s) if f1s else None
                row[BEST_COL] = round(best, 4) if f1s else ""
                row[GAP_COLS[agg_name]] = round(agg([best - f for f in f1s]), 4) if f1s else ""
                row[WORST_COL] = round(best - min(f1s), 4) if f1s else ""
                out.append(row)
                per_version.setdefault(v, []).append(row)
        for v, vs in per_version.items():
            row = {"Log Name": "Average over all event logs", "Discovery Method": LABEL[v], "Runs": ""}
            if missing_f1:
                row[NO_F1_COL] = sum(r[NO_F1_COL] for r in vs)   # all the logs' runs without F1
            for c in [HEAD[m] for m in METRICS] + [BEST_COL, GAP_COLS[agg_name], WORST_COL]:
                vals = [r[c] for r in vs if r[c] != ""]
                row[c] = round(statistics.mean(vals), 4) if vals else ""
            out.append(row)
        stem = os.path.join(args.out_dir, f"table_summary_{agg_name}")
        fields = list(out[0].keys())
        with open(stem + ".csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            w.writerows(out)
        md = ["| " + " | ".join(fields) + " |", "|" + "---|" * len(fields)]
        last = None
        for r in out:
            cells = [r["Log Name"] if r["Log Name"] != last else "", r["Discovery Method"], str(r["Runs"])]
            last = r["Log Name"]
            for c in fields[3:]:
                v = r[c]
                cells.append("-" if v == "" else str(v) if c == NO_F1_COL else
                             f"{v:.1f}" if c.startswith("Time") else f"{v:.2f}" if c.startswith("Objective") else
                             f"{v:.3f}")
            md.append("| " + " | ".join(cells) + " |")
        note = (f"Each cell is the {agg_name.upper()} over the runs of that log and version "
                f"({limit_text(args)}). Best F1 = the highest F1 of those runs; Gap to best F1 = how far a run's F1 is "
                f"below that best ({agg_name} over the runs; largest = the worst run). "
                f"Objective (full log) = GTM's objective of the final tree on the whole log (comparable between "
                f"versions; every run has it); Objective (filtered log) = on the version's own filtered log "
                f"(comparable only within a version). Average = mean of the per-log values."
                + (f" {NO_F1_COL} = runs whose pm4py metrics did not finish within the time limit per metric "
                   f"(eval_timeout): F1 and pm4py's other metrics, and Best F1 and the gaps, are over the other runs "
                   f"only, the objective over all (Average: the sum)." if missing_f1 else ""))
        with open(stem + ".md", "w", encoding="utf-8") as fh:
            fh.write("\n".join(md) + "\n\n" + note + "\n")
        if agg_name == "mean":
            print("\n" + "\n".join(md))


def append_gnn_stats(out_dir, row, gnn):
    """One run's GNN chooser statistics (src/gnn/chooser.GNNChooser.summary) to gnn_stats.csv."""
    gnn = dict(gnn)
    kinds = gnn.pop("kinds", {})
    stat = dict({k: row[k] for k in ("log", "version", "seed")},
                **{k: (round(v, 4) if isinstance(v, float) else v) for k, v in gnn.items()},
                **{f"kind_{k}": n for k, n in kinds.items()})
    C.append_rows(os.path.join(out_dir, "gnn_stats.csv"), list(stat), [stat])


def gnn_summary(out_dir, logs):
    """gnn_summary.md: per log and version with the GNN chooser, its share of the run time (scoring, sampling,
    model loading, the log's context), its time per call, the trees it scored and took from its cache, and the
    random fallbacks (from gnn_stats.csv)."""
    stats = C.read_csv(os.path.join(out_dir, "gnn_stats.csv"))
    if not stats:
        return
    lines = ["# The GNN chooser's time", "", "Means over the seeds. Share = the GNN's seconds (scoring, sampling, "
             "model loading and the log's context) / the run's seconds.", "",
             "| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | "
             "Fallbacks |", "|---|---|---|---|---|---|---|---|---|"]
    order = list(logs)
    keys = sorted({(r["log"], r["version"]) for r in stats},
                  key=lambda k: (order.index(k[0]) if k[0] in order else len(order), k[1]))
    shares = {}
    for log, v in keys:
        rs = [r for r in stats if r["log"] == log and r["version"] == v]

        def m(f):
            return statistics.mean(float(r[f]) for r in rs)
        share = statistics.mean((float(r["seconds"]) + float(r["setup_seconds"])) / max(float(r["run_seconds"]), 1e-9)
                                for r in rs)
        shares.setdefault(v, []).append(share)
        lines.append(f"| {log} | {v} | {len(rs)} | {100 * share:.1f} % | {m('ms_per_call'):.2f} | {m('calls'):.0f} | "
                     f"{m('scored'):.0f} | {m('cache_hits'):.0f} | {m('fallbacks'):.1f} |")
    for v, sh in shares.items():
        lines.append(f"| Mean over the logs | {v} | | {100 * statistics.mean(sh):.1f} % (highest "
                     f"{100 * max(sh):.1f} %) | | | | | |")
    with open(os.path.join(out_dir, "gnn_summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"wrote {os.path.join(out_dir, 'gnn_summary.md')}")


def wilcoxon_p(diffs):
    try:
        from scipy.stats import wilcoxon
        return wilcoxon(diffs).pvalue if any(abs(d) > 1e-12 for d in diffs) else 1.0
    except Exception:
        return float("nan")


def stats_outputs(args, rows, settings):
    lines = [f"# {'Benchmark' if LOGS is not None and 'RTF' in LOGS else 'Validation'} of tuned settings", ""]
    timeouts = [r for r in rows if not has(r, "f1")]
    lines += ["The versions are compared first on full_objective, GTM's objective of the final tree on the full log, "
              "which every run has; F1 and pm4py's other metrics only over the runs whose metrics finished within "
              f"the time limit per metric{f' ({len(timeouts)} runs without them: see the end)' if timeouts else ''}.",
              ""]
    lines += ["## Settings used (best_parameters_bo.csv of each study)", "",
              "| Version | " + " | ".join(SETTING_KEYS) + " |", "|---|" + "---|" * len(SETTING_KEYS)]
    for v, s in settings.items():
        lines.append(f"| {v} | " + " | ".join(str(s.get(k, "")) for k in SETTING_KEYS) + " |")
    by = {(r["log"], r["seed"], r["version"]): r for r in rows}
    pairs = PAIRS or [(BASE, new) for new in NEWS]
    lines += ["", f"## Paired tests (version minus the one it is tested against; same log and seed, "
                  f"{limit_text(args)})", "", "Wins / losses: pairs where the version is higher / lower (full "
              f"objective: by more than {TIE['full_objective']}, the gain GTM counts as better).", "",
              "| Version | Against | Metric | Mean difference | Pairs | Wins / losses | p (Wilcoxon) |",
              "|---|---|---|---|---|---|---|"]
    for old, new in pairs:
        for m in ("full_objective", "f1", "precision", "fitness", "simplicity", "generalization"):
            diffs = []
            for (lg, sd, v), r in by.items():
                if v == old and (lg, sd, new) in by:
                    a, b = r.get(m), by[(lg, sd, new)].get(m)
                    if a not in (None, "") and b not in (None, ""):
                        diffs.append(float(b) - float(a))
            if diffs:
                lines.append(f"| {new} | {old} | {m} | {statistics.mean(diffs):+.4f} | {len(diffs)} | "
                             f"{wins_losses(diffs, m)} | {wilcoxon_p(diffs):.3f} |")
    for old, new in pairs:
        lines += ["", f"### {new} against {old}, per log (same seed; wins / losses = pairs where {new} is higher / "
                  f"lower, full objective by more than {TIE['full_objective']})", "",
                  "| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | "
                  "F1 pairs | F1: difference | F1: wins / losses | F1: p |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for lg in LOGS:
            cells = []
            n = 0
            for m in ("full_objective", "f1"):
                diffs = []
                for sd in sorted({k[1] for k in by if k[0] == lg}):
                    a, b = by.get((lg, sd, old)), by.get((lg, sd, new))
                    if a and b and a.get(m) not in (None, "") and b.get(m) not in (None, ""):
                        diffs.append(float(b[m]) - float(a[m]))
                if m == "f1":
                    cells.append(str(len(diffs)))
                n = max(n, len(diffs))
                if diffs:
                    cells += [f"{statistics.mean(diffs):+.4f}", wins_losses(diffs, m), f"{wilcoxon_p(diffs):.3f}"]
                else:
                    cells += ["-", "-", "-"]
            if n:
                lines.append(f"| {lg} | {n} | " + " | ".join(cells) + " |")
    # mean rank per log (1 = best) on the mean full objective and on the mean F1, over the logs every version has
    for m, what in (("full_objective", "the full objective"), ("f1", "F1 (runs with pm4py's metrics)")):
        logs = [lg for lg in LOGS if all(any(r["log"] == lg and r["version"] == v and has(r, m) for r in rows)
                                         for v in VERSIONS)]
        if not logs:
            continue
        table = [[statistics.mean(float(r[m]) for r in rows if r["log"] == lg and r["version"] == v and has(r, m))
                  for lg in logs] for v in VERSIONS]
        ranks = {v: [] for v in VERSIONS}
        for j in range(len(logs)):
            order = sorted(range(len(VERSIONS)), key=lambda k: -table[k][j])
            for i, k in enumerate(order, 1):
                ranks[list(VERSIONS)[k]].append(i)
        lines += ["", f"## Mean rank on the mean of {what} over {len(logs)} logs (1 = best)", ""]
        lines += [f"- {LABEL[v]}: {statistics.mean(ranks[v]):.2f}" for v in VERSIONS]
        try:
            from scipy.stats import friedmanchisquare
            lines.append(f"- Friedman test over the logs: p = {friedmanchisquare(*table).pvalue:.3f}")
        except Exception:
            pass
    lines += ["", "## Variants kept per log", "", "| Log | " + " | ".join(LABEL[v] for v in VERSIONS) + " |",
              "|---|" + "---|" * len(VERSIONS)]
    for lg in LOGS:
        cells = []
        for v in VERSIONS:
            ks = sorted({int(r["variants_kept"]) for r in rows if r["log"] == lg and r["version"] == v
                         and r.get("variants_kept")})
            cells.append("/".join(map(str, ks)) if ks else "-")
        if any(c != "-" for c in cells):
            lines.append(f"| {lg} | " + " | ".join(cells) + " |")
    if any(r.get("first_repeats") not in (None, "") for r in rows):
        lines += ["", "## First population: different trees of the inductive miner / repeats among its runs "
                  "(mean over the runs)", "", "| Log | " + " | ".join(LABEL[v] for v in VERSIONS) + " |",
                  "|---|" + "---|" * len(VERSIONS)]
        for lg in LOGS:
            cells = []
            for v in VERSIONS:
                rs = [r for r in rows if r["log"] == lg and r["version"] == v
                      and r.get("first_repeats") not in (None, "")]
                cells.append(f"{statistics.mean(float(r['first_inductive']) for r in rs):.1f} / "
                             f"{statistics.mean(float(r['first_repeats']) for r in rs):.1f}" if rs else "-")
            if any(c != "-" for c in cells):
                lines.append(f"| {lg} | " + " | ".join(cells) + " |")
    if timeouts:
        lines += ["", "## Runs without pm4py's metrics (status eval_timeout)", "",
                  "A metric did not finish within the time limit per metric (--eval-timeout; --recompute-timeouts "
                  "computes them again from the saved trees). These runs count in the full objective, not in F1. "
                  "Their mean full objective against the version's other runs on the log, and the mean size of "
                  "their trees:", "", "| Log | Version | Runs without | of | Full objective: them / the others | "
                  "Tree nodes: them / the others |", "|---|---|---|---|---|---|"]
        for lg in LOGS:
            for v in VERSIONS:
                rs = [r for r in rows if r["log"] == lg and r["version"] == v]
                out = [r for r in rs if not has(r, "f1")]
                if not out:
                    continue
                rest = [r for r in rs if has(r, "f1")]

                def mean(group, m, fmt):
                    vals = [float(r[m]) for r in group if has(r, m)]
                    return format(statistics.mean(vals), fmt) if vals else "-"
                lines.append(f"| {lg} | {v} | {len(out)} | {len(rs)} | {mean(out, 'full_objective', '.2f')} / "
                             f"{mean(rest, 'full_objective', '.2f')} | {mean(out, 'tree_nodes', '.0f')} / "
                             f"{mean(rest, 'tree_nodes', '.0f')} |")
    failed = [r for r in latest(C.read_csv(os.path.join(args.out_dir, "table_runs.csv")), run_key)
              if r["status"] not in ("ok", "eval_timeout")]
    capped = [r for r in rows if str(r.get("capped", "")) == "1"]
    if failed or capped:
        lines += ["", "## Runs without a result, and runs stopped by the safety cap", "",
                  "Without a result (left out above; run again when the command runs again): "
                  + ("; ".join(f"{r['log']} {r['version']} seed {r['seed']}: {r['status']}, {r['error']}"
                               for r in failed) or "none") + ".", "",
                  "Search stopped at --max-run-s (counted above with the tree it had then): "
                  + (", ".join(f"{r['log']} {r['version']} seed {r['seed']}" for r in capped) or "none") + "."]
    text = "\n".join(lines) + "\n"
    with open(os.path.join(args.out_dir, "stats.md"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print("\n" + text)


def variants_figure(args, rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    kept = {}
    for r in rows:
        if r.get("variants_kept"):
            kept.setdefault((r["log"], r["version"]), int(r["variants_kept"]))
    logs = [lg for lg in LOGS if any((lg, v) in kept for v in VERSIONS)]
    if not logs:
        return
    fig, ax = plt.subplots(figsize=(9.5, 4.8), dpi=200)
    for v in VERSIONS:
        xs = [i for i, lg in enumerate(logs) if (lg, v) in kept]
        ax.plot(xs, [kept[(logs[i], v)] for i in xs], color=COLOR[v], marker=MARKER[v], lw=2, ms=5.5,
                label=LABEL[v], markeredgecolor="white", markeredgewidth=0.8)
    ax.set_yscale("log")
    ax.set_xticks(range(len(logs)))
    ax.set_xticklabels(logs, rotation=35, ha="right")
    ax.set_ylabel("Variants kept (log scale)")
    ax.grid(axis="y", color="#e4e3dd", lw=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, fontsize=9)
    ax.set_title("Variants each version keeps per log", loc="left", fontsize=11.5)
    fig.tight_layout()
    fig.savefig(os.path.join(args.out_dir, "variants_kept.png"))
    plt.close(fig)


def current_rule_rows(args, settings):
    """rules.csv rows made with the current settings of each version (older rows are ignored)."""
    rows = latest(C.read_csv(os.path.join(args.out_dir, "rules.csv")), lambda r: (r["log"], r["version"]))
    out = []
    for r in rows:
        s = settings.get(r["version"])
        if s and all(
                abs(float(r[a]) - float(s[b])) < 1e-12 for a, b in (("coverage_rate", "coverage"),
                                                               ("min_support", "min_support"),
                                                               ("floor_rate", "activity_floor"))):
            out.append(r)
    return out


def rules_figures(args, settings):
    rows = current_rule_rows(args, settings)
    if not rows:
        return
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 10})
    for v, s in settings.items():
        rs = {r["log"]: r for r in rows if r["version"] == v}
        if not rs:
            continue
        s = {k: float(s[k]) for k in ("coverage", "min_support", "activity_floor")}  # settings are text
        logs = sorted(rs, key=lambda lg: int(rs[lg]["variants"]))
        x = range(len(logs))
        lines = [("variants", "All variants", "#9a9a94", ":", 1.5, "o"),
                 ("coverage", f"Coverage ({100 * s['coverage']:.1f} % of cases)", "#2a78d6", "-", 2, "o"),
                 ("cap", f"Cap (support \u2265 {100 * s['min_support']:.3g} % of cases)", "#eb6834", "-", 2, "s"),
                 ("floor", f"Activity floor ({100 * s['activity_floor']:.3g} % of each activity's cases)", "#1baf7a",
                  "-", 2, "^"),
                 ("kept", "Kept (all three rules together)", "#1f1f1d", "--", 2.2, "D")]
        fig, ax = plt.subplots(figsize=(9.5, 4.8), dpi=200)
        for col, lab, colr, ls, lw, m in lines:
            ax.plot(x, [int(rs[lg][col]) for lg in logs], color=colr, ls=ls, lw=lw, marker=m, ms=5.5, label=lab,
                    zorder=3 if col == "kept" else 2, markeredgecolor="white", markeredgewidth=0.8)
        ax.set_yscale("log")
        ax.set_xticks(list(x))
        ax.set_xticklabels(logs, rotation=35, ha="right")
        ax.set_ylabel("Variants (log scale)")
        ax.set_xlabel("Event log (sorted by number of variants)")
        ax.grid(axis="y", color="#e4e3dd", lw=0.8)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
        for side in ("left", "bottom"):
            ax.spines[side].set_color("#b5b4ad")
        ax.tick_params(colors="#55554f")
        ax.set_title(f"{v}: variants kept by each rule alone and together\n{LABEL[v].split(': ', 1)[-1]}", loc="left",
                     fontsize=11)
        ax.legend(frameon=False, loc="upper left", fontsize=9)
        fig.tight_layout()
        fig.savefig(os.path.join(args.out_dir, f"rules_{v}.png"))
        plt.close(fig)


def build_outputs(args, settings):
    gnn_summary(args.out_dir, LOGS)
    rules_figures(args, settings)
    rows = finished_rows(args)
    if not rows:
        print("no finished runs yet")
        return
    table_outputs(args, rows)
    stats_outputs(args, rows, settings)
    variants_figure(args, rows)


def limit_text(args):
    """How the runs of a test stop, for the tables' notes."""
    if args.time_limit is None:
        return f"no time limit; a run stops after {args.stagnation_limit} generations without improvement"
    if getattr(args, "cut_from_no_limit", False):
        return (f"{args.time_limit:.0f} s per run: each run without a time limit stopped at {args.time_limit:.0f} s, "
                f"the tree it had then; stagnation limit {args.stagnation_limit}")
    return f"{args.time_limit:.0f} s per run, stagnation limit {args.stagnation_limit}"


def tests_of(args):
    """The folders a test writes: <out-dir> (the runs stopped at the time limit) and <out-dir>_no_limit (the whole
    runs), as the arguments of each; --timed-runs: <out-dir> only (runs with a real time limit)."""
    if args.timed_runs or args.time_limit is None:
        return [args]
    cut = copy.copy(args)
    cut.cut_from_no_limit = True
    whole = copy.copy(args)
    whole.out_dir = args.out_dir + NO_LIMIT_SUFFIX
    whole.time_limit = None
    whole.skip_rules = True   # what the filter keeps does not depend on the time limit: rules figures in <out-dir>
    return [cut, whole]


# ------------------------------------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description="Run tuned settings on the validation logs (or, with --log-set "
                                             "benchmark, the benchmark logs) and compare them.")
    ap.add_argument("--log-set", choices=list(LOG_SETS), default="validation",
                    help="validation: the validation logs (default); benchmark: the 10 benchmark logs")
    ap.add_argument("--logs-dir", default=None,
                    help="folder of the logs (default: event_logs/bo_candidates, or event_logs/test with --log-set benchmark)")
    ap.add_argument("--out-dir", default=None,
                    help="default: results_validation, or results_benchmark with --log-set benchmark (next to this file)")
    ap.add_argument("--versions", nargs="+", default=DEFAULT_VERSIONS,
                    help="NAME=FOLDER of each version: FOLDER is a study with best_parameters_bo.csv (relative to "
                         "the repository, to tests/bayesian_optimization, or absolute); the first version is the base "
                         "of the paired tests")
    ap.add_argument("--pairs", nargs="*", default=[],
                    help="more paired tests A:B (B against A, two version names) besides every version against the "
                         "first")
    ap.add_argument("--logs", nargs="+", default=None, help="only these logs of the set")
    ap.add_argument("--seeds", type=int, default=11)
    ap.add_argument("--seed-start", type=int, default=0,
                    help="first seed (default 0): the runs use seeds seed-start ... seed-start + seeds - 1")
    ap.add_argument("--time-limit", type=float, default=60,
                    help="the time limit (default 60 s): the runs (without a time limit) are stopped there for "
                         "<out-dir>; 0: no time limit, <out-dir> only")
    ap.add_argument("--stagnation-limit", type=int, default=50)
    ap.add_argument("--timed-runs", action="store_true",
                    help="run with a real time limit instead (one folder, <out-dir>; as before 7 Dec 2026)")
    ap.add_argument("--eval-timeout", type=float, default=1800, help="seconds per pm4py metric (default 1800)")
    ap.add_argument("--max-run-s", type=float, default=1800,
                    help="a run without a time limit stops its search after this many seconds (default 1800; 0: "
                         "never); table_runs.csv says capped 1 (the longest whole runs so far: 682 s)")
    ap.add_argument("--run-memory-gb", type=float, default=16,
                    help="a run's process past this many GB is killed (status killed; done again when the command "
                         "runs again; default 16, 0: never)")
    ap.add_argument("--run-kill-s", type=float, default=None,
                    help="a run's process still going after this many seconds is killed (default: --max-run-s plus "
                         "6 x --eval-timeout plus 600 s, the most its search and metrics may take; none if either "
                         "is 0)")
    ap.add_argument("--eval-memory-gb", type=float, default=2,
                    help="memory a run's pm4py metrics may add to its process (default 2 GB; 0: no limit); past it "
                         "the run is eval_timeout, like past --eval-timeout, and --recompute-timeouts does it later")
    ap.add_argument("--recompute-timeouts", type=float, nargs="?", const=0.0, default=None, metavar="SECONDS",
                    help="no new runs: pm4py's metrics again for the runs whose metrics timed out, from their saved "
                         "trees (trees.jsonl), with SECONDS per metric (without SECONDS: no limit); updates "
                         "table_runs.csv in both folders, then the tables")
    ap.add_argument("--replay-workers", type=int, default=0,
                    help="--recompute-timeouts: processes for the token replay of one tree (default: the physical "
                         "cores)")
    ap.add_argument("--workers", type=int, default=0, help="most GTM runs at the same time (default: all cores)")
    add_memory_options(ap)
    ap.add_argument("--skip-table", action="store_true", help="only the rules figures")
    ap.add_argument("--skip-rules", action="store_true", help="no rules figures")
    ap.add_argument("--plot-only", action="store_true")
    args = ap.parse_args()
    args.time_limit = args.time_limit or None   # 0: no time limit
    log_set, logs_folder, out_folder = LOG_SETS[args.log_set]
    LOGS.clear()
    LOGS.update(log_set)
    RULE_LOGS.clear()
    RULE_LOGS.update(log_set)
    args.logs = args.logs or list(LOGS)
    unknown = [lg for lg in args.logs if lg not in LOGS]
    if unknown:
        sys.exit(f"--logs {unknown} are not in the {args.log_set} logs: {list(LOGS)}")
    args.logs_dir = os.path.abspath(args.logs_dir or os.path.join(ROOT, "GNN", "GNN_training", "event_logs", logs_folder))
    args.out_dir = os.path.abspath(args.out_dir or os.path.join(HERE, out_folder))
    os.makedirs(args.out_dir, exist_ok=True)

    global BASE, NEWS
    settings = {}
    for i, spec in enumerate(args.versions):
        if "=" not in spec:
            sys.exit(f"--versions takes NAME=FOLDER, not {spec!r}")
        v, folder = spec.split("=", 1)
        folder = study_folder(v, folder)
        path = os.path.join(folder, "best_parameters_bo.csv")
        if not os.path.exists(path):
            sys.exit(f"missing {path} (version {v}): run its tuning first")
        settings[v] = load_settings(path, v)
        logs = C.logs_of(folder, default=["?"])
        VERSIONS[v] = folder
        bo_logs = ("the paper's 3 logs" if sorted(logs) == sorted(C.PAPER_LOGS) else
                   "4 logs (with BPIC14_f)" if sorted(logs) == sorted(C.ALL_LOGS) else
                   "unknown logs" if logs == ["?"] else ", ".join(logs))
        trials, tuner, study = "", "BO", {}
        try:
            import json
            with open(os.path.join(folder, "settings.json")) as fh:
                study = json.load(fh)
            if str(study.get("tuner", "")).startswith("SMAC"):  # the SMAC tunings (tests/smac/results_lv_restricted)
                tuner = "SMAC"
            trials = f", {study['n_trials']} {study.get('unit', 'runs' if tuner == 'SMAC' else 'trials')}"
        except (OSError, KeyError, ValueError):
            pass
        # a version that was not tuned itself (e.g. GNN/versions/gnn_tree_t01) names itself with "label"
        LABEL[v] = f"{v}: {study['label']}" if study.get("label") else f"{v}: {tuner} on {bo_logs}{trials}"
        COLOR[v], MARKER[v] = PALETTE[i % len(PALETTE)], MARKERS[i % len(MARKERS)]
    BASE, NEWS = list(VERSIONS)[0], tuple(list(VERSIONS)[1:])
    PAIRS[:] = pairs_of(list(VERSIONS), args.pairs)
    if args.run_kill_s is None:   # the search's cap, the metrics of the final and the cut tree (3 steps each), slack
        args.run_kill_s = (args.max_run_s + 6 * args.eval_timeout + 600) if args.max_run_s and args.eval_timeout else 0
    tests = tests_of(args)
    if args.recompute_timeouts is not None:
        for lg in {r["log"] for t in tests for r in C.read_csv(os.path.join(t.out_dir, "table_runs.csv"))}:
            if lg in FILES and not os.path.exists(os.path.join(args.logs_dir, FILES[lg])):
                sys.exit(f"missing log {lg}: {os.path.join(args.logs_dir, FILES[lg])}")
        recompute_timeouts(args, tests)
        for test in tests:
            if os.path.exists(os.path.join(test.out_dir, "table_runs.csv")):
                build_outputs(test, settings)
        return
    if args.plot_only:
        for test in tests:
            if os.path.exists(os.path.join(test.out_dir, "table_runs.csv")) or test is tests[0]:
                build_outputs(test, settings)
        return
    import FastTokenBasedReplay  # noqa: F401
    rule_logs = [] if tests[0].skip_rules else [lg for lg in RULE_LOGS if lg in args.logs or lg not in LOGS]
    for lg in set(([] if args.skip_table else args.logs) + rule_logs):
        if not os.path.exists(os.path.join(args.logs_dir, RULE_LOGS[lg])):
            sys.exit(f"missing log {lg}: {os.path.join(args.logs_dir, RULE_LOGS[lg])}")

    # one run per log, version and seed: without a time limit (its rows in both folders), or with --timed-runs with
    # the time limit; runs finished in every folder are skipped
    own_all, done = [], None
    for test in tests:
        os.makedirs(test.out_dir, exist_ok=True)
        own = C.read_csv(os.path.join(test.out_dir, "table_runs.csv"))
        own_all += own
        keys = {(r["log"], r["version"], int(r["seed"])) for r in own if r["status"] in ("ok", "eval_timeout")}
        done = keys if done is None else done & keys
    split = len(tests) == 2
    tasks = [dict(log=lg, version=v, seed=seed, logs_dir=args.logs_dir, settings=settings[v],
                  time_limit=None if split else args.time_limit, cut=args.time_limit if split else None,
                  stagnation_limit=stagnation_of(settings[v], args.stagnation_limit), eval_timeout=args.eval_timeout,
                  eval_memory_gb=args.eval_memory_gb, max_run_s=args.max_run_s)
             for seed in range(args.seed_start, args.seed_start + args.seeds) for lg in args.logs
             for v in VERSIONS if (lg, v, seed) not in done]
    start_memory(args, own_all)
    if args.skip_table:
        tasks = []
    have = {(r["log"], r["version"]) for r in current_rule_rows(args, settings)}
    tasks = [dict(kind="rules", log=lg, logs_dir=args.logs_dir, all_settings=settings)
             for lg in rule_logs if any((lg, v) not in have for v in VERSIONS if has_rules(settings[v]))] + tasks
    cores, _ = C.physical_cores()
    workers = args.workers or cores
    budget = (args.memory_gb or memory_limit_gb()) * args.memory_share
    print(f"{len(tasks)} runs to do, at most {workers} at a time, within {budget:.0f} GB of estimated memory"
          + (f"; no time limit (stagnation {args.stagnation_limit}): the whole runs into {tests[1].out_dir}, the runs "
             f"stopped at {args.time_limit:.0f} s into {args.out_dir}" if split else ""))
    def handle(r, i):
        if r.get("kind") == "rules":
            C.append_rows(os.path.join(args.out_dir, "rules.csv"), RULE_FIELDS, r["rows"])
            print(f"[{time.strftime('%H:%M:%S')}] {i}/{len(tasks)} rules {r['log']}: {r['status']} "
                  + ", ".join(f"{x['version']} keeps {x['kept']}" for x in r["rows"]) + f" {r['error']}", flush=True)
            return
        gnn = r.pop("_gnn", None)
        cut = r.pop("_cut", None)
        # the whole run into <out-dir>_no_limit, the run stopped at the time limit into <out-dir>
        for test, row in ((tests[-1], r), (tests[0], cut)) if split else ((tests[0], r),):
            if row is None:
                continue
            record = row.pop("_tree", None)
            if record is not None:   # the tree first: a row of table_runs.csv always has its tree
                append_tree(test.out_dir, row, record)
            C.append_rows(os.path.join(test.out_dir, "table_runs.csv"), TABLE_FIELDS, [row])
            if gnn:
                append_gnn_stats(test.out_dir, row, gnn)
        learn_memory([r])
        at = (f"; at {args.time_limit:.0f} s: F1 {cut.get('f1', '-')}, {cut.get('generations', '?')} gens"
              if split and cut else "")
        print(f"[{time.strftime('%H:%M:%S')}] {i}/{len(tasks)} {r['log']} {r['version']} seed {r['seed']}: "
              f"{r['status']} F1 {r.get('f1', '-')} ({r.get('variants_kept', '?')} variants, "
              f"{r.get('generations', '?')} gens, {r.get('time_s', '?')} s, {r.get('peak_mem_gb', '?')} GB"
              f"{at}) {r['error']}", flush=True)
    def stopped(task, reason, i):   # a run stopped by run_tasks: a row in each folder, done again next time
        row = {"log": task["log"], "version": task["version"], "seed": task["seed"], "status": "killed",
               "error": reason}
        for test in tests:
            C.append_rows(os.path.join(test.out_dir, "table_runs.csv"), TABLE_FIELDS, [row])
        print(f"[{time.strftime('%H:%M:%S')}] {i}/{len(tasks)} {task['log']} {task['version']} seed {task['seed']}: "
              f"killed, {reason}", flush=True)
    if tasks:
        run_tasks(tasks, args, workers, budget, handle, stopped=stopped)
    for test in tests:
        build_outputs(test, settings)


if __name__ == "__main__":
    main()
