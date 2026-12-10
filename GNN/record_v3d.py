"""GNN v3d's training data: the second mutation of an always-two child (GNN v3c's gnn_v3c_k2), every one labelled
against the parent.

With two mutations per child (mutation_count 2) the GNN chooses the second mutation on the tree after the first one,
with the parent's objective as input, but it was trained to improve the tree it sees, not to make the child beat the
parent. A local probe (GNN v3 plan, 5 Dec 2026) found that a second mutation which makes the child beat the parent
exists after half of the GNN's first mutations at generation 10, but the GNN ranks it 100th-800th and draws it almost
never. This recording labels those second mutations so a second-step model can learn them.

GTM runs with always two mutations (--version, default GNN/versions/gnn_v3c_k2: GNN v2 + A, mutation_count 2; 60 s,
stagnation 50) on the training logs (as GNN/record.py; seeds from --seed-start 7000). For the best tree P of the
populations at the generations --at and the last one, --firsts first mutations are drawn by the run's GNN as the
mutator draws them (different ones, not giving P back) -> intermediate trees I. Every second mutation of each I is
labelled as GNN/record_v3b.py labels a tree (its _label: swaps and loops --tries tries with GTM's random details,
moves and removals every detail candidate, at most --max-candidates), against P's objective: a row's tree is I, its
tree_obj is P's objective (the bar of "improves" and the GNN's input, as the mutator gives it). The intermediates are
labelled round by round (the first intermediate of every P, latest P first, then the second ...), within --tree-seconds
per intermediate and --label-seconds per run. All on L_f.

The files are GNN/record_v3b.py's (details/ for the detail model, runs/ for the action model after --relabel), so the
rest of the pipeline is the same: GNN/dataset_details.py, GNN/train_details.py, GNN/record_v3b.py --relabel,
GNN/dataset.py, GNN/train.py (its offline check, GNN/eval_v3b.py, was removed on 10 Dec 2026). Each dense row
also has "first" (the first mutation's kind) and
"first_gain" (I's objective minus P's). runs.csv and summary.md (how often some second mutation makes the child beat
the parent, by stage).

Usage (from the repository root; UCloud 48 vCPUs):
    python GNN/record_v3d.py --dataset v3d --memory-gb 280
    python GNN/record_v3d.py --set validation --dataset v3d_val --memory-gb 280
"""
import argparse
import csv
import gzip
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "tests", "bayesian_optimization"))
sys.path.insert(0, os.path.join(ROOT, "tests", "validation"))

import record as R  # noqa: E402  (the logs, the groups, GAIN, keep_earlier)
import record_details as RD  # noqa: E402  (the process runner, the details files)
import record_v3b as B  # noqa: E402  (the labelling of a tree, the files, the summary)

SEED_START = 7000
RUN_FIELDS = B.RUN_FIELDS


def record_run(task):
    """One GTM run with always two mutations; the second mutations after its first ones labelled; writes both files."""
    import numpy as np
    import bo_common as C
    C.limit_threads()
    from src.FileLoader import FileLoader
    from src.GeneticAlgorithm import GeneticAlgorithm, call_with_big_stack
    from src.Mutator import canonical
    from src.SupressPrints import SuppressPrints
    from src.gnn.serialize import tree_to_value
    from src.utils import build_hyperparameters, hyperparameters_from_row

    t0 = time.time()
    path = task["out"]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    RD._write_json(path + ".current", {"phase": "GTM run"})
    random.seed(task["seed"])
    np.random.seed(task["seed"])
    with SuppressPrints():
        el = FileLoader.load_eventlog(task["file"])
    with open(task["version"], newline="") as fh:
        row = next(csv.DictReader(fh))
    hp = build_hyperparameters(**hyperparameters_from_row(row))
    mutator = hp["mutator"]
    chooser = mutator.chooser
    ga = GeneticAlgorithm()
    with SuppressPrints():
        best = ga.run(eventlog=el, stagnation_limit=task["stagnation_limit"], time_limit=task["time_limit"], **hp)
    run_seconds = time.time() - t0
    objective = hp["objective"]   # on L_f (the final choice judges on its own objective)
    names = [None] * len(chooser.index)
    for a, i in chooser.index.items():
        names[i] = a
    lf = [[chooser.index[e.activity] for e in trace.events] for trace in ga.filtered_eventlog.traces]
    lf_activities = sorted(ga.filtered_eventlog.unique_activities())

    pops = ga.monitor.populations
    last = len(pops) - 1
    picks, seen = [], set()
    for at in sorted(set(task["at"]) | {-1}, key=lambda a: -(last if a < 0 else min(a, last))):
        g = last if at < 0 else min(at, last)
        trees = [t for t in pops[g].get_population() if t.get_fitness() is not None]
        if not trees:
            continue
        tree = max(trees, key=lambda t: t.get_fitness())
        key = canonical(tree)
        if key in seen:
            continue
        seen.add(key)
        picks.append((g, "last" if g == last else f"gen {at}", tree))   # the latest first

    # the first mutations, as the mutator draws them (the chooser's repeat avoidance: different ones per parent)
    RD._write_json(path + ".current", {"phase": "first mutations"})
    rounds = [[] for _ in range(task["firsts"])]
    for g, which, parent in picks:
        base = parent.get_fitness()
        parent_key = canonical(parent)
        got, keys = 0, set()
        for _ in range(4 * task["firsts"]):
            if got == task["firsts"]:
                break
            kind, index, operator, *detail = chooser.choose_batch([parent], [base], [False])[0]
            try:
                inter = mutator.mutate_with(parent, kind, index, operator, detail[0] if detail else None)
            except Exception:
                continue
            key = canonical(inter)
            if key == parent_key or key in keys:
                continue
            keys.add(key)
            try:
                inter_obj = call_with_big_stack(objective.fitness, inter)
            except Exception:
                inter_obj = None
            rounds[got].append((g, which, tree_to_value(inter, chooser.index), base,
                                {"first": kind, "first_gain": None if inter_obj is None
                                 else round(inter_obj - base, 5)}))
            got += 1
    ordered = [v for r in rounds for v in r]

    header = {"header": True, "version": 1, "data": "details", "log": task["log"], "group": task["group"],
              "seed": task["seed"], "chooser": {"version": os.path.relpath(task["version"], ROOT)},
              "activities": names, "lf_variants": lf, "generations": len(pops),
              "run_seconds": round(run_seconds, 2), "best_obj": best.get_fitness(), "trees": len(ordered),
              "second_step": True,
              "settings": {k: task[k] for k in ("time_limit", "stagnation_limit", "at", "firsts", "tries",
                                                "max_candidates", "tree_seconds", "label_seconds")}}
    with open(path + ".partial", "w", encoding="utf-8") as fh:
        fh.write(json.dumps(header) + "\n")
    values = [(g, which, value, base) for g, which, value, base, _ in ordered]
    dense, items = call_with_big_stack(B._label, values, chooser.ctx, objective, names, lf_activities, task, path)
    for d, (*_, extra) in zip(dense, ordered):   # _label keeps the order and stops early, never skips
        d.update(extra)
    header["labelled_items"] = len(items)
    RD._write_run(path, header, items)

    runs_header = {"header": True, "version": 2, "log": task["log"], "group": task["group"], "seed": task["seed"],
                   "chooser": {"version": os.path.relpath(task["version"], ROOT)}, "activities": names,
                   "lf_variants": lf, "generations": len(pops), "run_seconds": round(run_seconds, 2),
                   "best_obj": best.get_fitness(), "settings": header["settings"], "mut_rows": 0,
                   "dense_trees": len(dense), "labelled_after_run": 0, "v3b": True, "second_step": True}
    out = task["runs_out"]
    os.makedirs(os.path.dirname(out), exist_ok=True)
    tmp = out + ".part"
    with gzip.open(tmp, "wt", encoding="utf-8") as fh:
        fh.write(json.dumps(runs_header) + "\n")
        for d in dense:
            fh.write(json.dumps({"type": "dense", **d}, separators=(",", ":")) + "\n")
    os.replace(tmp, out)
    return {"log": task["log"], "group": task["group"], "seed": task["seed"], "status": "ok",
            "activities": len(names), "lf_variants": len(lf), "generations": len(pops),
            "run_seconds": header["run_seconds"], "best_obj": round(best.get_fitness() or 0, 4),
            "trees": len(dense), "actions": sum(len(d["actions"]) for d in dense), "items": len(items),
            "candidates": sum(len(r["gain"]) for r in items), "seconds_total": round(time.time() - t0, 1)}


def _child(task, results):
    try:
        row = record_run(task)
    except BaseException as e:  # noqa: BLE001
        row = {"log": task["log"], "group": task["group"], "seed": task["seed"], "status": "error",
               "error": f"{type(e).__name__}: {e}"[:300]}
    results.put((task["out"], row))


def summarize(out_dir):
    """GNN/record_v3b.py's summary (by stage), titled for the second mutations: 'improves' = the child beats P."""
    B.summarize(out_dir)
    path = os.path.join(out_dir, "summary.md")
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    lines[0] = (f"# {os.path.basename(out_dir)}: second mutations of always-two children (the tree after a GNN-chosen "
                f"first mutation), every one labelled against the parent")
    lines[2] = lines[2].replace("A mutation improves the tree when its child's objective on L_f is more than",
                                "A second mutation 'improves' when the child's objective on L_f is more than") \
        .replace("above the tree's.", "above the parent's (the trees in the table are the intermediates).")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))


def main():
    import bo_common as C
    import run_validation as V
    ap = argparse.ArgumentParser(description="GNN v3d's training data: the second mutations of always-two children.")
    ap.add_argument("--dataset", default="v3d", help="name of the dataset (GNN/data/<dataset>)")
    ap.add_argument("--set", choices=["training", "validation"], default="training")
    ap.add_argument("--seeds-validation", type=int, default=4)
    ap.add_argument("--seeds-real", type=int, default=4)
    ap.add_argument("--pdc-per-year", type=int, default=16)
    ap.add_argument("--synthetic", type=int, default=200)
    ap.add_argument("--include-bpic2011", action="store_true")
    ap.add_argument("--logs", nargs="*", default=None, help="only these logs (names as in logs.csv)")
    ap.add_argument("--seed", type=int, default=0, help="seed of the log sample (default 0, as GNN/record.py)")
    ap.add_argument("--seed-start", type=int, default=SEED_START, help=f"first seed (default {SEED_START})")
    ap.add_argument("--version", default=os.path.join(ROOT, "GNN", "versions", "gnn_v3c_k2",
                                                      "best_parameters_bo.csv"),
                    help="the version whose runs give the trees (always two mutations)")
    ap.add_argument("--time-limit", type=float, default=60)
    ap.add_argument("--stagnation-limit", type=int, default=50)
    ap.add_argument("--at", type=int, nargs="+", default=[5, 10, 20, 40, 80, 160, 320],
                    help="generations whose best tree is used, besides the last (default 5 10 20 40 80 160 320)")
    ap.add_argument("--firsts", type=int, default=3, help="first mutations per tree (3)")
    ap.add_argument("--tries", type=int, default=3, help="tries of a swap or loop with GTM's random details (3)")
    ap.add_argument("--max-candidates", type=int, default=400, help="details evaluated per move/removal (400)")
    ap.add_argument("--tree-seconds", type=float, default=60, help="labelling per intermediate tree, at most (60)")
    ap.add_argument("--label-seconds", type=float, default=360, help="labelling per run, at most (360)")
    ap.add_argument("--workers", type=int, default=0, help="runs at the same time (default: all cores)")
    ap.add_argument("--memory-gb", type=float, default=0, help="memory to plan with (default: 80 %% of the job's)")
    ap.add_argument("--grace-seconds", type=float, default=300)
    ap.add_argument("--heartbeat", type=float, default=120)
    ap.add_argument("--summary-only", action="store_true")
    args = ap.parse_args()
    out_dir = os.path.join(HERE, "data", args.dataset)
    os.makedirs(os.path.join(out_dir, "details"), exist_ok=True)
    if args.summary_only:
        summarize(out_dir)
        return
    R.keep_earlier(out_dir, "details")
    from src.gnn import details, fast
    fast.warm_up()
    details.warm_up()
    tasks = []
    for row, seed in R.select_tasks(args):
        if args.logs and row["log"] not in args.logs:
            continue
        out = RD.run_file(out_dir, row["log"], seed)
        if os.path.exists(out):
            continue
        tasks.append({"log": row["log"], "group": R.group_of(row), "seed": seed, "out": out,
                      "runs_out": B.runs_file(out_dir, row["log"], seed),
                      "file": os.path.join(R.LOGS_DIR, row["path"]), "version": args.version,
                      "time_limit": args.time_limit, "stagnation_limit": args.stagnation_limit, "at": args.at,
                      "firsts": args.firsts, "tries": args.tries, "max_candidates": args.max_candidates,
                      "tree_seconds": args.tree_seconds, "label_seconds": args.label_seconds})
    workers = args.workers or C.physical_cores()[0]
    budget = args.memory_gb or 0.8 * V.memory_limit_gb()
    need = {id(t): 0.6 + os.path.getsize(t["file"]) / 1024 ** 3 * 35 for t in tasks}
    tasks.sort(key=lambda t: -need[id(t)])
    print(f"{len(tasks)} runs to do, at most {workers} at a time, within {budget:.0f} GB of estimated memory",
          flush=True)

    def report(row):
        C.append_rows(os.path.join(out_dir, "runs.csv"), RUN_FIELDS, [row])
        print(f"[{time.strftime('%H:%M:%S')}] {report.done}/{len(tasks)} {row['log']} seed {row['seed']}: "
              f"{row['status']} {row.get('trees', '')} intermediates, {row.get('items', '')} moves/removals "
              f"{row.get('error', '')}", flush=True)
    report.done = 0
    RD.run_processes(tasks, need, workers, budget, args.grace_seconds, args.heartbeat, out_dir, report,
                     target=_child)
    summarize(out_dir)


if __name__ == "__main__":
    main()
