"""Validation of tuned settings on logs that are in neither the tuning nor the benchmark, so choosing between settings
does not use the test set; with --log-set benchmark the same on the 10 benchmark logs. Each version is a study folder
with best_parameters_bo.csv (e.g. tests/smac/results_lv_restricted from tests/smac/tune.py) and is run with exactly that
setting and the repository's src/; the first version is the base of the paired tests.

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
    table_summary_mean/median.csv/.md   per log and version, with consistency (share of runs with F1 >= 0.85, 0.90, 0.95)
    stats.md                            the settings of each version; paired Wilcoxon tests against the first version
                                        and for each pair of --pairs A:B (same log and seed); mean rank on F1;
                                        variants kept per log; first population
    variants_kept.png/.pdf              variants each version keeps per log
    rules.csv, rules_<version>.png/.pdf what coverage, cap and floor keep on each log, per version
Memory: every run gets a fresh process, and runs are only started while their estimated memory fits the budget
(--memory-gb x --memory-share): a log's highest measured peak (its finished runs, or --memory-from) x --mem-margin.

Usage (from the repository root):
    python tests/validation/run_validation.py --logs BPIC15_1f BPIC15_2f BPIC15_4f BPIC15_5f Receipt HospBilling
    python tests/validation/run_validation.py --log-set benchmark --versions a=tests/smac/results_lv_restricted b=FOLDER
    python tests/validation/run_validation.py --plot-only
"""
import argparse
import csv
import os
import random
import statistics
import sys
import time
from concurrent.futures import ProcessPoolExecutor, wait, FIRST_COMPLETED
import multiprocessing as mp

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
                "tree_nodes", "tree_depth"]   # the final tree's size (not in results files from before 3 Dec 2026)
CONSISTENCY = (0.85, 0.90, 0.95)  # consistency columns: share of runs with F1 >= each threshold
CONS_COLS = [f"Consistency (F1 \u2265 {t:.2f})" for t in CONSISTENCY]
# objective: GTM's objective of the final tree on the version's own filtered log (only comparable within a version);
# full_objective: the same objective on the full log (comparable between versions; empty in older result files)
METRICS = ["f1", "fitness", "precision", "generalization", "simplicity", "full_objective", "objective", "time_s"]
HEAD = {"f1": "F1-score", "fitness": "Fitness", "precision": "Precision", "generalization": "Generalization",
        "simplicity": "Simplicity", "full_objective": "Objective (full log)", "objective": "Objective (filtered log)",
        "time_s": "Time (s)"}
# the columns of a setting (best_parameters.csv)
SETTING_KEYS = ["population_size", "elite_count", "random_count", "tournament_size", "tournament_mutation_rate",
                "crossover_probability", "log_filtering", "coverage", "min_support", "activity_floor",
                # the mutation chooser (optional; src/utils.CHOOSER_KEYS): none = GTM's random choice
                "chooser", "gnn_model", "gnn_tau", "gnn_eps", "gnn_scope", "gnn_detail_model", "gnn_detail_tau",
                "gnn_detail_eps", "gnn_detail_share",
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
    with open(path, newline="", encoding="utf-8") as fh:
        row = next(csv.DictReader(fh))
    return {k: row[k] for k in SETTING_KEYS if row.get(k) not in (None, "")}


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


def run(task):
    """One GTM run, or the rules counts of one log (in a worker process)."""
    if task.get("kind") == "rules":
        return run_rules(task)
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
        if original is not None:   # the GTM paper's published code; its tree is scored like every other version's
            ga, hp = original.new_run(task["settings"])
            mutator = hp["mutator"]
            t0 = time.time()
            with SuppressPrints():
                tree_o = original.run_ga(ga, hp, el, task["time_limit"], task["stagnation_limit"])
            out["time_s"] = round(time.time() - t0, 2)
            tree = original.to_our_tree(tree_o)
        else:
            hp = build_hyperparameters(**hp_arguments(task["settings"]))
            mutator = hp["mutator"]
            ga = GeneticAlgorithm()
            t0 = time.time()
            with SuppressPrints():
                tree = ga.run(eventlog=el, stagnation_limit=task["stagnation_limit"], time_limit=task["time_limit"],
                              **hp)
            out["time_s"] = round(time.time() - t0, 2)
        out["generations"] = len(ga.monitor.generations)
        chooser = getattr(mutator, "chooser", None)
        if hasattr(chooser, "summary"):   # the GNN chooser: its time and calls (gnn_stats.csv)
            out["_gnn"] = dict(chooser.summary(), run_seconds=out["time_s"])
        fitness = tree.get_fitness()
        out["objective"] = round(fitness, 4) if fitness is not None else ""
        out["tree_nodes"], out["tree_depth"] = C.tree_size(tree)
        full = Objective(dict(C.OBJECTIVE))
        with SuppressPrints():   # with GTM's big stack: a very deep final tree must not end in a RecursionError
            full.set_event_log(el)
            out["full_objective"] = round(call_with_big_stack(full.fitness, tree), 4)
        out["variants_kept"] = (original.variants_kept(hp) if original is not None
                                else len(ga.filtered_eventlog.traces))
        out.update({k: getattr(mutator, "ours_stats", {}).get(k, "") for k in (
            "children", "tournaments", "rejected_same_as_parent", "rejected_duplicate", "first_inductive", "first_repeats")})
        out.update(C._pm4py_metrics(el, tree, task["eval_timeout"]))
    except Exception as e:
        out["status"] = "error"
        out["error"] = f"{type(e).__name__}: {e}"[:300]
    try:
        import resource
        out["peak_mem_gb"] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024 ** 2, 2)  # KB on Linux
    except Exception:
        pass
    return out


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
    return [r for r in latest(C.read_csv(os.path.join(args.out_dir, "table_runs.csv")),
                              lambda r: (r["log"], r["version"], r["seed"]))
            if r["status"] in ("ok", "eval_timeout") and r.get("f1")]


def table_outputs(args, rows):
    logs = [lg for lg in LOGS if any(r["log"] == lg for r in rows)]
    for agg_name, agg in (("mean", statistics.mean), ("median", statistics.median)):
        out, per_version = [], {}
        for log in logs:
            for v in VERSIONS:
                rs = [r for r in rows if r["log"] == log and r["version"] == v]
                if not rs:
                    continue
                row = {"Log Name": log, "Discovery Method": LABEL[v], "Runs": len(rs)}
                for m in METRICS:
                    vals = [float(r[m]) for r in rs if r.get(m) not in (None, "")]
                    row[HEAD[m]] = round(agg(vals), 4) if vals else ""
                for t, col in zip(CONSISTENCY, CONS_COLS):
                    row[col] = round(sum(float(r["f1"]) >= t for r in rs) / len(rs), 4)
                out.append(row)
                per_version.setdefault(v, []).append(row)
        for v, vs in per_version.items():
            row = {"Log Name": "Average over all event logs", "Discovery Method": LABEL[v], "Runs": ""}
            for c in [HEAD[m] for m in METRICS] + CONS_COLS:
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
                cells.append("-" if v == "" else (f"{100 * v:.0f} %" if c.startswith("Consistency") else
                                                  f"{v:.1f}" if c.startswith("Time") else
                                                  f"{v:.2f}" if c.startswith("Objective") else f"{v:.3f}"))
            md.append("| " + " | ".join(cells) + " |")
        note = (f"Each cell is the {agg_name.upper()} over the runs of that log and version "
                f"({args.time_limit:.0f} s per run). Consistency (F1 >= t) = share of runs with F1 >= t. "
                f"Objective (full log) = GTM's objective of the final tree on the whole log (comparable between "
                f"versions); Objective (filtered log) = on the version's own filtered log (comparable only within a "
                f"version). Average = mean of the per-log values.")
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
    lines += ["## Settings used (best_parameters_bo.csv of each study)", "",
              "| Version | " + " | ".join(SETTING_KEYS) + " |", "|---|" + "---|" * len(SETTING_KEYS)]
    for v, s in settings.items():
        lines.append(f"| {v} | " + " | ".join(str(s.get(k, "")) for k in SETTING_KEYS) + " |")
    by = {(r["log"], r["seed"], r["version"]): r for r in rows}
    pairs = PAIRS or [(BASE, new) for new in NEWS]
    lines += ["", f"## Paired tests (version minus the one it is tested against; same log and seed, "
                  f"{args.time_limit:.0f} s runs)", "",
              "| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |", "|---|---|---|---|---|---|"]
    for old, new in pairs:
        for m in ("f1", "precision", "fitness", "simplicity", "generalization", "full_objective"):
            diffs = []
            for (lg, sd, v), r in by.items():
                if v == old and (lg, sd, new) in by:
                    a, b = r.get(m), by[(lg, sd, new)].get(m)
                    if a not in (None, "") and b not in (None, ""):
                        diffs.append(float(b) - float(a))
            if diffs:
                lines.append(f"| {new} | {old} | {m} | {statistics.mean(diffs):+.4f} | {len(diffs)} | "
                             f"{wilcoxon_p(diffs):.3f} |")
    for old, new in pairs:
        lines += ["", f"### {new} against {old}, per log (same seed; wins / losses = pairs where {new} is higher / "
                  f"lower)", "", "| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: "
                  "difference | Full objective: wins / losses | Full objective: p |", "|---|---|---|---|---|---|---|---|"]
        for lg in LOGS:
            cells = []
            n = 0
            for m in ("f1", "full_objective"):
                diffs = []
                for sd in sorted({k[1] for k in by if k[0] == lg}):
                    a, b = by.get((lg, sd, old)), by.get((lg, sd, new))
                    if a and b and a.get(m) not in (None, "") and b.get(m) not in (None, ""):
                        diffs.append(float(b[m]) - float(a[m]))
                n = max(n, len(diffs))
                if diffs:
                    cells += [f"{statistics.mean(diffs):+.4f}", f"{sum(d > 1e-9 for d in diffs)} / "
                              f"{sum(d < -1e-9 for d in diffs)}", f"{wilcoxon_p(diffs):.3f}"]
                else:
                    cells += ["-", "-", "-"]
            if n:
                lines.append(f"| {lg} | {n} | " + " | ".join(cells) + " |")
    # mean rank on F1 per log (1 = best), over the logs every version has
    logs = [lg for lg in LOGS if all(any(r["log"] == lg and r["version"] == v for r in rows) for v in VERSIONS)]
    if logs:
        ranks = {v: [] for v in VERSIONS}
        for lg in logs:
            means = {v: statistics.mean(float(r["f1"]) for r in rows if r["log"] == lg and r["version"] == v)
                     for v in VERSIONS}
            order = sorted(means, key=lambda v: -means[v])
            for i, v in enumerate(order, 1):
                ranks[v].append(i)
        lines += ["", f"## Mean rank on mean F1 over {len(logs)} logs (1 = best)", ""]
        lines += [f"- {LABEL[v]}: {statistics.mean(ranks[v]):.2f}" for v in VERSIONS]
        try:
            from scipy.stats import friedmanchisquare
            table = [[statistics.mean(float(r["f1"]) for r in rows if r["log"] == lg and r["version"] == v)
                      for lg in logs] for v in VERSIONS]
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
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(args.out_dir, f"variants_kept.{ext}"))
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
        for ext in ("png", "pdf"):
            fig.savefig(os.path.join(args.out_dir, f"rules_{v}.{ext}"))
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
    ap.add_argument("--time-limit", type=float, default=60)
    ap.add_argument("--stagnation-limit", type=int, default=50)
    ap.add_argument("--eval-timeout", type=float, default=1800, help="seconds per pm4py metric (default 1800)")
    ap.add_argument("--workers", type=int, default=0, help="most GTM runs at the same time (default: all cores)")
    add_memory_options(ap)
    ap.add_argument("--skip-table", action="store_true", help="only the rules figures")
    ap.add_argument("--skip-rules", action="store_true", help="no rules figures")
    ap.add_argument("--plot-only", action="store_true")
    args = ap.parse_args()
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
            if str(study.get("tuner", "")).startswith("SMAC"):  # tests/smac/tune.py
                tuner = "SMAC"
            trials = f", {study['n_trials']} {study.get('unit', 'runs' if tuner == 'SMAC' else 'trials')}"
        except (OSError, KeyError, ValueError):
            pass
        # a version that was not tuned itself (e.g. GNN/versions/gnn_tree_t01) names itself with "label"
        LABEL[v] = f"{v}: {study['label']}" if study.get("label") else f"{v}: {tuner} on {bo_logs}{trials}"
        COLOR[v], MARKER[v] = PALETTE[i % len(PALETTE)], MARKERS[i % len(MARKERS)]
    BASE, NEWS = list(VERSIONS)[0], tuple(list(VERSIONS)[1:])
    PAIRS[:] = pairs_of(list(VERSIONS), args.pairs)
    if args.plot_only:
        build_outputs(args, settings)
        return
    import FastTokenBasedReplay  # noqa: F401
    rule_logs = [] if args.skip_rules else [lg for lg in RULE_LOGS if lg in args.logs or lg not in LOGS]
    for lg in set(([] if args.skip_table else args.logs) + rule_logs):
        if not os.path.exists(os.path.join(args.logs_dir, RULE_LOGS[lg])):
            sys.exit(f"missing log {lg}: {os.path.join(args.logs_dir, RULE_LOGS[lg])}")

    own = C.read_csv(os.path.join(args.out_dir, "table_runs.csv"))
    done = {(r["log"], r["version"], int(r["seed"])) for r in own if r["status"] in ("ok", "eval_timeout")}
    start_memory(args, own)
    tasks = [dict(log=lg, version=v, seed=seed, logs_dir=args.logs_dir, settings=settings[v],
                  time_limit=args.time_limit, stagnation_limit=args.stagnation_limit, eval_timeout=args.eval_timeout)
             for seed in range(args.seed_start, args.seed_start + args.seeds) for lg in args.logs for v in VERSIONS if (lg, v, seed) not in done]
    if args.skip_table:
        tasks = []
    have = {(r["log"], r["version"]) for r in current_rule_rows(args, settings)}
    tasks = [dict(kind="rules", log=lg, logs_dir=args.logs_dir, all_settings=settings) for lg in rule_logs
             if any((lg, v) not in have for v in VERSIONS if has_rules(settings[v]))] + tasks
    cores, _ = C.physical_cores()
    workers = args.workers or cores
    budget = (args.memory_gb or memory_limit_gb()) * args.memory_share
    print(f"{len(tasks)} runs to do, at most {workers} at a time, within {budget:.0f} GB of estimated memory")
    if tasks:
        pending, running, i = list(tasks), {}, 0
        with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context("spawn"), max_tasks_per_child=1) as pool:
            while pending or running:
                j = 0  # start every waiting run that fits (in order; a big run waits until enough memory is free)
                while j < len(pending) and len(running) < workers:
                    need = estimate_gb(pending[j], args)
                    if not running or sum(running.values()) + need <= budget:
                        running[pool.submit(run, pending[j])] = need
                        pending.pop(j)
                    else:
                        j += 1
                done_now, _ = wait(list(running), return_when=FIRST_COMPLETED)
                for fut in done_now:
                    running.pop(fut)
                    i += 1
                    r = fut.result()
                    if r.get("kind") == "rules":
                        C.append_rows(os.path.join(args.out_dir, "rules.csv"), RULE_FIELDS, r["rows"])
                        print(f"[{time.strftime('%H:%M:%S')}] {i}/{len(tasks)} rules {r['log']}: {r['status']} "
                              + ", ".join(f"{x['version']} keeps {x['kept']}" for x in r["rows"]) + f" {r['error']}",
                              flush=True)
                        continue
                    gnn = r.pop("_gnn", None)
                    C.append_rows(os.path.join(args.out_dir, "table_runs.csv"), TABLE_FIELDS, [r])
                    if gnn:
                        append_gnn_stats(args.out_dir, r, gnn)
                    learn_memory([r])
                    print(f"[{time.strftime('%H:%M:%S')}] {i}/{len(tasks)} {r['log']} {r['version']} seed {r['seed']}: "
                          f"{r['status']} F1 {r.get('f1', '-')} ({r.get('variants_kept', '?')} variants, "
                          f"{r.get('generations', '?')} gens, {r.get('peak_mem_gb', '?')} GB) {r['error']}", flush=True)
    build_outputs(args, settings)


if __name__ == "__main__":
    main()
