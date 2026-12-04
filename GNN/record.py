"""Phase 2: training data for the GNN. Normal GTM runs (best_parameters.csv, 60 s, stagnation 50) with a mutation
recorder (src/gnn/recorder.py), then labels computed after each run, so the run itself is not slowed down.

Per run (one training log, one seed; seeds from 1000 on, never the benchmark's 0-21), one file
GNN/data/<dataset>/runs/<log>__s<seed>.jsonl.gz:
    header      the log, the seed, the run (generations, seconds, best objective), the activities (trees index
                into this list), and L_f: its variants (each once, as activity indexes) with their number of cases
                in L, so features can be computed later without the log
    "mut" rows  every mutation of the run: the tree before, the action (kind, node, op), the child, what became of
                it (added / same_as_parent / duplicate), and both objectives on L_f. GTM evaluated the best parents
                and the added children; the others (crossover children before their mutation, rejected children)
                are evaluated after the run (--label-seconds per run at most; what is left stays null)
    "dense" rows for a few trees of the run (the best, the middle and the worst tree of every --dense-every-th
                population, generation 0 included): every allowed action (src/gnn/actions.allowed_actions),
                applied --repeats times (its secondary choices are random), each child evaluated. Up to
                --dense-seconds per run
The gain of a mutation = objective(child) - objective(tree before), on L_f (what GTM optimizes).

Logs, --set training (GNN/GNN_training/event_logs/training/logs.csv and training/synthetic/logs.csv, from
prepare_logs.py and synthetic.py): the 5 tuning logs, Helpdesk and BPI Challenge 2018 with --seeds-real seeds each;
--pdc-per-year Process Discovery Contest logs per year and --synthetic synthetic logs with one seed each. BPI
Challenge 2011 (624 activities) only with --include-bpic2011.
--set validation: the validation logs (BPIC15_1f, 2f, 4f, 5f, Receipt, Hospital Billing, in bo_candidates/), with
--seeds-validation seeds each: the data the GNN is chosen on (early stopping, the offline gate), never trained on.

Who chooses the mutations (--chooser): random = GTM's random choice (v1's data); gnn = a trained GNN
(--gnn-model, --gnn-tau, --gnn-eps), so the data shows the trees a GNN-guided run reaches (v2a's data: GNN v1 with
a larger uniform share than in use, 0.2, for some exploration). The header records the chooser.

Longer runs for the real logs: --time-limit-real and --stagnation-limit-real (default: as for the others), so the
large logs (BPI Challenge 2018: 3 generations in 60 s) give more than their first generations. --dense-every-best
labels the best tree more often than the middle and the worst (default: as --dense-every).

Outputs besides the runs: runs.csv (one row per run) and summary.md (how often a random mutation improves the tree:
the base rate the GNN must beat, per group of logs and per mutation type; and the same for the dense labels).
Resumable: runs whose file exists are skipped. --summary-only rebuilds runs.csv and summary.md.
runs.csv and summary.md are in git, the run files are not: a dataset folder with the two but no run files (a new
clone) keeps them as runs_earlier.csv and summary_earlier.md before it records (keep_earlier).

Usage (from the repository root):
    python GNN/synthetic.py --logs 300
    python GNN/record.py --dataset v1 --memory-gb 280
    python GNN/record.py --set validation --dataset v1_val --dense-every 5 --memory-gb 280
    python GNN/record.py --dataset v2a --chooser gnn --seed-start 3000 --seeds-real 8 --time-limit-real 180 \
        --dense-every-best 5 --dense-seconds 600 --memory-gb 280   (GNN v2a's data; run_v2a.py is in gnn-v2~1)
"""
import argparse
import csv
import gzip
import json
import os
import random
import statistics
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
import multiprocessing as mp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tests", "bayesian_optimization"))
sys.path.insert(0, os.path.join(ROOT, "tests", "validation"))
LOGS_DIR = os.path.join(HERE, "GNN_training", "event_logs")
TRAINING = os.path.join(LOGS_DIR, "training")
GAIN = 0.05  # a mutation "improves" the tree when its gain is above this (the stagnation rule's threshold)
SEED_START = 1000
VALIDATION = {"BPIC15_1f": "BPIC15_1f.xes", "BPIC15_2f": "BPIC15_2f.xes", "BPIC15_4f": "BPIC15_4f.xes",
              "BPIC15_5f": "BPIC15_5f.xes",
              "Receipt": "Receipt phase of an environmental permit application process (\u2018WABO\u2019), CoSeLoG "
                         "project.xes",
              "HospBilling": "Hospital Billing - Event Log.xes"}  # as in tests/validation/run_validation.py


# ------------------------------------------------------------------------------------------------ the logs
def training_logs():
    rows = []
    for path in (os.path.join(TRAINING, "logs.csv"), os.path.join(TRAINING, "synthetic", "logs.csv")):
        if os.path.exists(path):
            with open(path, newline="", encoding="utf-8") as fh:
                rows.extend(csv.DictReader(fh))
    if not rows:
        sys.exit("no training logs listed: run GNN/prepare_logs.py (and GNN/synthetic.py) first")
    return rows


def group_of(row):
    if row["kind"] == "validation":
        return "validation"
    if row["log"].startswith("pdc"):
        return "pdc"
    if row["log"].startswith("synthetic/"):
        return "synthetic"
    if row["kind"].startswith("real (tuning"):
        return "tuning"
    return "real"


def select_tasks(args):
    start = args.seed_start
    if args.set == "validation":
        return [({"log": log, "kind": "validation", "source": "validation log", "path": f"bo_candidates/{f}"},
                 start + i) for log, f in VALIDATION.items() for i in range(args.seeds_validation)]
    rng = random.Random(args.seed)
    by_year = defaultdict(list)
    tasks = []
    synthetic = []
    for row in training_logs():
        g = group_of(row)
        if g == "pdc":
            by_year[row["log"].split("/")[0]].append(row)
        elif g == "synthetic":
            synthetic.append(row)
        elif row["log"] == "bpic2011" and not args.include_bpic2011:
            continue
        else:
            tasks += [(row, start + i) for i in range(args.seeds_real)]
    for year in sorted(by_year):
        rows = by_year[year]
        tasks += [(row, start) for row in rng.sample(rows, min(args.pdc_per_year, len(rows)))]
    tasks += [(row, start) for row in synthetic[:args.synthetic]]
    return tasks


def run_file(out_dir, log, seed):
    return os.path.join(out_dir, "runs", f"{log.replace('/', '__')}__s{seed}.jsonl.gz")


# ------------------------------------------------------------------------------------------------ one run
def record_run(task):
    """One GTM run with the recorder, then its labels; writes the run's file and returns its row for runs.csv."""
    import numpy as np
    import bo_common as C
    C.limit_threads()
    from src.FileLoader import FileLoader
    from src.GeneticAlgorithm import GeneticAlgorithm, call_with_big_stack
    from src.SupressPrints import SuppressPrints
    from src.utils import load_hyperparameters_from_csv
    from src.gnn.recorder import MutationRecorder

    t0 = time.time()
    random.seed(task["seed"])
    np.random.seed(task["seed"])
    with SuppressPrints():
        el = FileLoader.load_eventlog(task["file"])
    hp = load_hyperparameters_from_csv(os.path.join(ROOT, "best_parameters.csv"))
    rec = MutationRecorder(el.unique_activities(), {"log": task["log"], "seed": task["seed"]})
    hp["mutator"].recorder = rec
    if task["chooser"]["name"] == "gnn":   # a GNN chooses the mutations (the recorder works with its batched rounds)
        from src.gnn.chooser import GNNChooser
        c = task["chooser"]
        hp["mutator"].chooser = GNNChooser(c["model"], tau=c["tau"], eps=c["eps"])
    ga = GeneticAlgorithm()
    with SuppressPrints():
        best = ga.run(eventlog=el, population_size=hp["population_size"], mutator=hp["mutator"],
                      generator=hp["generator"], objective=hp["objective"], coverage=hp["coverage"],
                      min_support=hp["min_support"], activity_floor=hp["activity_floor"],
                      stagnation_limit=task["stagnation_limit"], time_limit=task["time_limit"])
    run_seconds = time.time() - t0
    rec._finish()
    objective = hp["objective"]  # set to L_f by the run
    labelled = call_with_big_stack(_label, rec, objective, task)
    dense = call_with_big_stack(_dense, ga, rec, objective, task)

    index = rec.index
    lf = []
    seen = set()
    for trace in ga.filtered_eventlog.traces:
        v = tuple(index[e.activity] for e in trace.events)
        if v not in seen:
            seen.add(v)
            lf.append(v)
    in_l = Counter(tuple(index[e.activity] for e in trace.events) for trace in el.traces)
    header = {"header": True, "version": 2, "log": task["log"], "group": task["group"], "seed": task["seed"],
              "chooser": task["chooser"],
              "activities": rec.activities, "lf_variants": [list(v) for v in lf],
              "lf_cases_in_l": [in_l[v] for v in lf], "cases_in_l": len(el.traces),
              "generations": len(ga.monitor.generations), "run_seconds": round(run_seconds, 2),
              "best_obj": best.get_fitness(),
              "settings": {k: task[k] for k in ("time_limit", "stagnation_limit", "dense_every", "dense_every_best")},
              "mut_rows": len(rec.rows), "dense_trees": len(dense), "labelled_after_run": labelled}
    path = task["out"]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".part"
    with gzip.open(tmp, "wt", encoding="utf-8") as fh:
        fh.write(json.dumps(header) + "\n")
        for row in rec.rows:
            fh.write(json.dumps({"type": "mut", **row}, separators=(",", ":")) + "\n")
        for row in dense:
            fh.write(json.dumps({"type": "dense", **row}, separators=(",", ":")) + "\n")
    os.replace(tmp, path)
    return {"log": task["log"], "group": task["group"], "seed": task["seed"], "status": "ok",
            "activities": len(rec.activities), "lf_variants": len(lf), "generations": header["generations"],
            "run_seconds": header["run_seconds"], "best_obj": round(best.get_fitness() or 0, 4),
            "mut_rows": len(rec.rows), "labelled_after_run": labelled, "dense_trees": len(dense),
            "seconds_total": round(time.time() - t0, 1)}


def _evaluator(objective, activities):
    from src.gnn.serialize import value_to_tree
    cache = {}

    def obj_of_value(value):
        tree = value_to_tree(value, activities)
        return obj_of_tree(tree)

    def obj_of_tree(tree):
        key = str(tree)
        if key not in cache:
            try:
                cache[key] = objective.fitness(tree)
            except Exception:  # a tree the replay cannot handle: no label
                cache[key] = None
        return cache[key]
    return obj_of_value, obj_of_tree


def _label(rec, objective, task):
    """Evaluates the trees GTM did not evaluate (within task['label_seconds'])."""
    obj_of_value, _ = _evaluator(objective, rec.activities)
    deadline = time.time() + task["label_seconds"]
    n = 0
    for row in rec.rows:
        if time.time() > deadline:
            break
        for side in ("before", "after"):
            if row[f"{side}_obj"] is None:
                row[f"{side}_obj"] = obj_of_value(row[side])
                n += 1
    return n


def _dense(ga, rec, objective, task):
    """Every allowed action of a few trees, each applied task['repeats'] times and evaluated."""
    from src.Mutator import deep_copy_tree
    from src.gnn import actions
    from src.gnn.serialize import tree_to_value
    _, obj_of_tree = _evaluator(objective, rec.activities)
    random.seed(task["seed"] + 7)
    deadline = time.time() + task["dense_seconds"]
    activities = sorted(ga.filtered_eventlog.unique_activities())  # what the mutations of the run used (L_f's)
    out = []
    for g, population in enumerate(ga.monitor.populations):
        every = g % task["dense_every"] == 0
        if not every and g % task["dense_every_best"]:
            continue
        trees = sorted((t for t in population.get_population() if t.get_fitness() is not None),
                       key=lambda t: t.get_fitness(), reverse=True)
        if not trees:
            continue
        which_trees = [("best", trees[0])] + ([("middle", trees[len(trees) // 2]), ("worst", trees[-1])] if every
                                              else [])
        for which, tree in which_trees:
            if time.time() > deadline:
                return out
            rows = []
            for action in actions.allowed_actions(tree):
                objs = []
                for _ in range(task["repeats"]):
                    copy = deep_copy_tree(tree)
                    node = copy.get_all_nodes()[action.node]
                    try:
                        child = actions.apply(copy, action.kind, node, action.operator, activities)
                        objs.append(obj_of_tree(child))
                    except Exception:
                        objs.append(None)
                rows.append([action.kind, action.node, action.operator.value if action.operator else None, objs])
                if time.time() > deadline:
                    break
            out.append({"g": g, "which": which, "tree": tree_to_value(tree, rec.index), "tree_obj": tree.get_fitness(),
                        "actions": rows, "complete": time.time() <= deadline})
    return out


# ------------------------------------------------------------------------------------------------ summary
STALLED = 500  # mutations per generation above which a run is stalled (normal: about 35)


def summarize(out_dir):
    """summary.md: base rates over all mutations (pooled) and as the mean of the runs' own rates (each run counts
    once), measured two ways: against the tree that was mutated, and against the tournament's best parent (for a
    crossover child the tree it started from: a crossover child is usually worse than its parent, so a mutation can
    improve it and still give a child below the parent). The parent's objective is recorded since 2 Dec 2026
    (parent_obj); for older recordings it is taken as the best objective among the generation's mutated best parents
    (the tournament of 36 of 41 trees nearly always holds the population's best tree).
    Stalled runs are left out and listed: runs whose first population was one tree repeated (a log with very few
    activities and variants, where the inductive miner finds the same tree on every sample), so that no mutation or
    crossover gives enough new trees to fill the next population and GTM keeps mutating that one tree until the time
    limit (hundreds of thousands of copies of the same few mutations)."""
    runs, stalled = [], []
    mut = defaultdict(lambda: [0, 0, 0, 0])  # (group, kind, crossover) -> [improves, beats parent, n, n with parent]
    per_run = defaultdict(lambda: ([], []))   # key -> the runs' own rates (runs with >= 20 rows): (tree, parent)
    start = defaultdict(list)                 # group -> crossover child (before mutation) minus parent
    unlabelled = 0
    exact_parent = 0
    dense_stats = defaultdict(list)      # (group, which tree) -> per tree: (share of improving actions, best gain, n)
    folder = os.path.join(out_dir, "runs")
    for f in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if not f.endswith(".jsonl.gz"):
            continue
        with gzip.open(os.path.join(folder, f), "rt", encoding="utf-8") as fh:
            header = json.loads(fh.readline())
            group = header["group"]
            if header["mut_rows"] / max(header["generations"] - 1, 1) > STALLED:
                stalled.append(header)
                continue
            rows = []
            for line in fh:
                row = json.loads(line)
                if row["type"] == "mut":
                    if row["before_obj"] is None or row["after_obj"] is None:
                        unlabelled += 1
                    else:
                        rows.append(row)
                else:
                    gains = []
                    for kind, node, op, objs in row["actions"]:
                        vals = [o for o in objs if o is not None]
                        if vals and row["tree_obj"] is not None:
                            gains.append(statistics.mean(vals) - row["tree_obj"])
                    if gains:
                        stat = (sum(x > GAIN for x in gains) / len(gains), max(gains), len(gains))
                        for key in ((group, row["which"]), ("all", row["which"]), ("all", "all")):
                            dense_stats[key].append(stat)
        best_parent = {}  # generation -> the best objective of its mutated best parents (for older recordings)
        for row in rows:
            if not row["crossover"]:
                best_parent[row["g"]] = max(best_parent.get(row["g"], float("-inf")), row["before_obj"])
        run = defaultdict(lambda: [0, 0, 0, 0])
        for row in rows:
            ref = row.get("parent_obj")
            exact_parent += ref is not None
            if ref is None:
                ref = row["before_obj"] if not row["crossover"] else best_parent.get(row["g"])
            if row["crossover"] and ref is not None:
                start[group].append(row["before_obj"] - ref)
                start["all"].append(row["before_obj"] - ref)
            improves = row["after_obj"] - row["before_obj"] > GAIN
            beats = ref is not None and row["after_obj"] - ref > GAIN
            for key in ((group, row["kind"], row["crossover"]), (group, "all", None), ("all", "all", None),
                        ("all", row["kind"], row["crossover"]), ("all", "all", row["crossover"]),
                        (group, "all", row["crossover"])):
                c = run[key]
                c[0] += improves
                c[1] += beats
                c[2] += 1
                c[3] += ref is not None
        for key, c in run.items():
            for i in range(4):
                mut[key][i] += c[i]
            if c[2] >= 20:
                per_run[key][0].append(c[0] / c[2])
            if c[3] >= 20:
                per_run[key][1].append(c[1] / c[3])
        runs.append(header)
    n_mut = mut[("all", "all", None)][2]
    lines = ["# GNN training data: how often a random mutation improves the tree", "",
             f"{len(runs)} runs. A mutation improves the tree when objective(child) - objective(tree before) > "
             f"{GAIN} on L_f, and beats the parent when objective(child) - objective(the tournament's best parent) > "
             f"{GAIN}. For a mutation of the best parent itself (crossover child: no) the two are the same; for a "
             f"crossover child the parent is the tree it started from, so improving the crossover child is not yet "
             f"progress. Only mutations with both objectives known are counted ({unlabelled:,} were not labelled in "
             f"time). The parent's objective was recorded for {exact_parent:,} of {n_mut:,} mutations; for the "
             f"others it is the best objective among the generation's mutated best parents. Pooled = over all "
             f"mutations; mean of runs = the mean of each run's own rate (runs with at least 20 such mutations), so "
             f"that every run counts once.", ""]
    if stalled:
        lines += [f"Left out: {len(stalled)} stalled runs (more than {STALLED} mutations per generation: the first "
                  f"population was one tree repeated, and no new population could be filled until the time limit): "
                  + ", ".join(f"{h['log']} seed {h['seed']} ({h['mut_rows']:,} mutations in {h['generations']} "
                              f"generations)" for h in stalled) + ".", ""]
    lines += ["| Logs | Mutation type | Crossover child | Mutations | Improves the tree (pooled / mean of runs) | "
              "Beats the parent (pooled / mean of runs) |", "|---|---|---|---|---|---|"]

    def pct(values):
        return f"{100 * statistics.mean(values):.2f} %" if values else "-"
    for (group, kind, cx), c in sorted(mut.items(), key=lambda x: (x[0][0] != "all", x[0][0], x[0][1] != "all",
                                                                  x[0][1], str(x[0][2]))):
        cx_txt = "" if cx is None else ("yes" if cx else "no")
        tree_runs, parent_runs = per_run.get((group, kind, cx), ([], []))
        lines.append(f"| {group} | {kind} | {cx_txt} | {c[2]:,} | {100 * c[0] / max(c[2], 1):.2f} % / "
                     f"{pct(tree_runs)} | {100 * c[1] / max(c[3], 1):.2f} % / {pct(parent_runs)} |")
    lines += ["", "Where the crossover children start (before their mutation), against their best parent:", "",
              "| Logs | Crossover children | Worse than the parent | Within 0.05 | Better than the parent | "
              "Median difference |", "|---|---|---|---|---|---|"]
    for group, diffs in sorted(start.items(), key=lambda x: (x[0] != "all", x[0])):
        n = len(diffs)
        lines.append(f"| {group} | {n:,} | {100 * sum(d < -GAIN for d in diffs) / n:.1f} % | "
                     f"{100 * sum(abs(d) <= GAIN for d in diffs) / n:.1f} % | "
                     f"{100 * sum(d > GAIN for d in diffs) / n:.1f} % | {statistics.median(diffs):+.2f} |")
    lines += ["", "Densely labelled trees: every allowed action tried (gain = mean over its repeats) on the best, the "
              "middle and the worst tree of a population. Share of improving actions = the chance that a uniformly "
              "random action improves the tree; trees with an improving action = what a perfect chooser could reach.",
              "", "| Logs | Tree | Trees | Actions per tree (mean) | Share of improving actions (mean) | "
              "Trees with an improving action | Best action's gain (median) |", "|---|---|---|---|---|---|---|"]
    order = {"all": 0, "best": 1, "middle": 2, "worst": 3}
    for (group, which), stats in sorted(dense_stats.items(), key=lambda x: (x[0][0] != "all", x[0][0],
                                                                            order[x[0][1]])):
        lines.append(f"| {group} | {which} | {len(stats):,} | {statistics.mean(s[2] for s in stats):.0f} | "
                     f"{100 * statistics.mean(s[0] for s in stats):.2f} % | "
                     f"{100 * sum(s[1] > GAIN for s in stats) / len(stats):.1f} % | "
                     f"{statistics.median(s[1] for s in stats):+.3f} |")
    with open(os.path.join(out_dir, "summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


# ------------------------------------------------------------------------------------------------ main
def keep_earlier(out_dir, sub):
    """runs.csv and summary.md of a dataset are in git, its run files (in out_dir/sub) are not. When the folder has
    the two but no run files (a new clone), they are kept as runs_earlier.csv and summary_earlier.md, so that a new
    recording does not add its rows to the old runs.csv."""
    folder = os.path.join(out_dir, sub)
    if any(f.endswith(".jsonl.gz") for f in os.listdir(folder)):
        return
    for name in ("runs.csv", "summary.md"):
        path = os.path.join(out_dir, name)
        if os.path.exists(path):
            stem, ext = os.path.splitext(name)
            os.replace(path, os.path.join(out_dir, f"{stem}_earlier{ext}"))
            print(f"{os.path.relpath(path, ROOT)} has no run files: kept as {stem}_earlier{ext}", flush=True)


def main():
    ap = argparse.ArgumentParser(description="Recording runs and labels for the GNN's training data.")
    ap.add_argument("--dataset", default="v1", help="name of the dataset (GNN/data/<dataset>)")
    ap.add_argument("--set", choices=["training", "validation"], default="training",
                    help="the training logs (default) or the validation logs")
    ap.add_argument("--seeds-validation", type=int, default=8, help="seeds per validation log (default 8)")
    ap.add_argument("--seeds-real", type=int, default=4, help="seeds per real and tuning log (default 4)")
    ap.add_argument("--pdc-per-year", type=int, default=24, help="Process Discovery Contest logs per year (24)")
    ap.add_argument("--synthetic", type=int, default=300, help="synthetic logs (default 300; all made)")
    ap.add_argument("--include-bpic2011", action="store_true", help="also BPI Challenge 2011 (624 activities)")
    ap.add_argument("--logs", nargs="*", default=None, help="only these training logs (names as in logs.csv)")
    ap.add_argument("--time-limit", type=float, default=60)
    ap.add_argument("--stagnation-limit", type=int, default=50)
    ap.add_argument("--time-limit-real", type=float, default=None, help="for the real and tuning logs (default: "
                    "--time-limit)")
    ap.add_argument("--stagnation-limit-real", type=int, default=None, help="for the real and tuning logs (default: "
                    "--stagnation-limit)")
    ap.add_argument("--chooser", choices=["random", "gnn"], default="random",
                    help="who chooses the mutations: GTM's random choice (default) or a GNN")
    ap.add_argument("--gnn-model", default=os.path.join(HERE, "models", "v1_tree", "weights.npz"))
    ap.add_argument("--gnn-tau", type=float, default=0.1)
    ap.add_argument("--gnn-eps", type=float, default=0.2, help="the GNN's uniform share while recording (0.2)")
    ap.add_argument("--seed-start", type=int, default=SEED_START, help=f"first seed (default {SEED_START})")
    ap.add_argument("--label-seconds", type=float, default=600, help="labelling after a run, at most (600)")
    ap.add_argument("--dense-every", type=int, default=10, help="dense labels every n-th generation (10)")
    ap.add_argument("--dense-every-best", type=int, default=None,
                    help="dense labels of the best tree every n-th generation (default: --dense-every)")
    ap.add_argument("--repeats", type=int, default=3, help="tries of each action in the dense labels (3)")
    ap.add_argument("--dense-seconds", type=float, default=300, help="dense labels per run, at most (300)")
    ap.add_argument("--seed", type=int, default=0, help="seed of the log sample (default 0)")
    ap.add_argument("--workers", type=int, default=0, help="runs at the same time (default: all cores)")
    ap.add_argument("--memory-gb", type=float, default=0, help="memory to plan with (default: 80 %% of the job's)")
    ap.add_argument("--summary-only", action="store_true")
    args = ap.parse_args()
    out_dir = os.path.join(HERE, "data", args.dataset)
    os.makedirs(os.path.join(out_dir, "runs"), exist_ok=True)
    if args.summary_only:
        summarize(out_dir)
        return
    keep_earlier(out_dir, "runs")
    import bo_common as C
    import run_validation as V
    chooser = {"name": args.chooser}
    if args.chooser == "gnn":
        if not os.path.exists(args.gnn_model):
            sys.exit(f"missing {args.gnn_model} (GNN/export.py)")
        chooser.update(model=os.path.abspath(args.gnn_model), tau=args.gnn_tau, eps=args.gnn_eps)
        from src.gnn import fast
        fast.warm_up()   # compile once here; the runs load the kernels from the disk cache
    tasks = []
    for row, seed in select_tasks(args):
        if args.logs and row["log"] not in args.logs:
            continue
        out = run_file(out_dir, row["log"], seed)
        if os.path.exists(out):
            continue
        real = group_of(row) in ("real", "tuning")
        tasks.append({"log": row["log"], "group": group_of(row), "file": os.path.join(LOGS_DIR, row["path"]),
                      "seed": seed, "out": out, "chooser": chooser,
                      "time_limit": args.time_limit_real if real and args.time_limit_real else args.time_limit,
                      "stagnation_limit": (args.stagnation_limit_real if real and args.stagnation_limit_real
                                           else args.stagnation_limit), "label_seconds": args.label_seconds,
                      "dense_every": args.dense_every, "dense_every_best": args.dense_every_best or args.dense_every,
                      "repeats": args.repeats, "dense_seconds": args.dense_seconds})
    workers = args.workers or C.physical_cores()[0]
    budget = args.memory_gb or 0.8 * V.memory_limit_gb()
    need = {id(t): 0.4 + os.path.getsize(t["file"]) / 1024 ** 3 * 35 for t in tasks}
    tasks.sort(key=lambda t: -need[id(t)])  # the big ones first, so they do not end last
    print(f"{len(tasks)} runs to do, at most {workers} at a time, within {budget:.0f} GB of estimated memory",
          flush=True)
    runs_csv = os.path.join(out_dir, "runs.csv")
    fields = ["log", "group", "seed", "status", "activities", "lf_variants", "generations", "run_seconds",
              "best_obj", "mut_rows", "labelled_after_run", "dense_trees", "seconds_total", "error"]
    pending, running, done = list(tasks), {}, 0   # running: future -> (task, estimated GB)
    with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context("spawn"), max_tasks_per_child=1) as pool:
        while pending or running:
            j = 0
            while j < len(pending) and len(running) < workers:
                n = need[id(pending[j])]
                if not running or sum(gb for _, gb in running.values()) + n <= budget:
                    task = pending.pop(j)
                    running[pool.submit(record_run, task)] = (task, n)
                else:
                    j += 1
            finished, _ = wait(list(running), return_when=FIRST_COMPLETED)
            for fut in finished:
                task, _ = running.pop(fut)
                done += 1
                try:
                    row = fut.result()
                except Exception as e:  # noqa: BLE001
                    row = {"log": task["log"], "group": task["group"], "seed": task["seed"], "status": "error",
                           "error": f"{type(e).__name__}: {e}"[:300]}
                C.append_rows(runs_csv, fields, [row])
                print(f"[{time.strftime('%H:%M:%S')}] {done}/{len(tasks)} {row['log']} seed {row['seed']}: "
                      f"{row['status']} {row.get('mut_rows', '')} mutations, {row.get('dense_trees', '')} dense trees,"
                      f" {row.get('seconds_total', '')} s {row.get('error', '')}", flush=True)
    summarize(out_dir)


if __name__ == "__main__":
    main()
