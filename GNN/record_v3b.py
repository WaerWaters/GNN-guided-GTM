"""GNN v3b's training data (idea 2 of the GNN v3 plan): the trees GNN v2 + A reaches, with every whole mutation
labelled.

Step 0 of GNN v3a (GNN/headroom_v3.py, removed on 10 Dec 2026) found that on the trees where GNN v2's runs
get stuck, half still have an
improving single mutation, but GNN v2 ranks it around 800th. Both of GNN v2's models learned on other trees: the
action model on GNN v1's random-mutation runs, the detail model on the moves and removals GNN v1 and v2b chose. This
recording labels the trees GNN v2 itself reaches, every mutation of them, so both models can learn where those
improvements are.

GTM runs with GNN v2 + A (--version, default GNN/versions/gnn_v2_full: its hyperparameters, chooser and final
choice; 60 s, stagnation 50) on the training logs (as GNN/record.py; seeds from --seed-start 6000). The best tree of
the populations at the generations --at (and the last one) is labelled, the latest first, within --tree-seconds per
tree and --label-seconds per run:
    swaps and loops        tried --tries times with GTM's random details (the child order, the loop side)
    moves and removals     every detail candidate (src/gnn/details.py; at most --max-candidates, drawn at random)
                           applied and evaluated: what both models need
in random order of the actions (a tree cut off by its time keeps the actions done). All on L_f.

Per run two files:
    GNN/data/<dataset>/details/<run>.jsonl.gz   GNN/record_details.py's format: one item per move or removal of a
                                                labelled tree with its candidates' gains -> GNN/dataset_details.py,
                                                the detail model
    GNN/data/<dataset>/runs/<run>.jsonl.gz      GNN/record.py's format, dense rows only: every action of a labelled
                                                tree; a move's or removal's candidates and their objectives are in the
                                                row's "details", its "objs" stay empty until --relabel gives them
--relabel SOURCE --dataset DEST --detail-model M: the copy DEST of SOURCE's runs in which every move and removal gets
--draws objectives drawn from its evaluated candidates as GTM draws them with the detail model M (its scores,
detail_tau, detail_eps): what the action is worth with that detail model choosing (no evaluation needed: every
candidate's objective is stored) -> GNN/dataset.py, the action model.

runs.csv and summary.md as GNN/record_details.py (the room on these trees: how often some detail, a uniformly random
detail and the swaps/loops improve). Resumable; a run still busy --grace-seconds after its budget is stopped (its
details file keeps the moves and removals labelled so far; no runs file).

Usage (from the repository root; UCloud 48 vCPUs):
    python GNN/record_v3b.py --dataset v3b --memory-gb 280
    python GNN/record_v3b.py --set validation --dataset v3b_val --memory-gb 280
    python GNN/record_v3b.py --relabel v3b --dataset v3bl --detail-model GNN/models/v3b/weights.npz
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
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "tests", "bayesian_optimization"))
sys.path.insert(0, os.path.join(ROOT, "tests", "validation"))

import record as R  # noqa: E402  (the logs, the groups, GAIN, keep_earlier)
import record_details as RD  # noqa: E402  (the process runner, the details files)

GAIN = R.GAIN
SEED_START = 6000
KIND_NAME = {"subtree_removal": "removal", "leaf_addition": "move"}
DETAIL_KINDS = ("subtree_removal", "leaf_addition")
RUN_FIELDS = ["log", "group", "seed", "status", "activities", "lf_variants", "generations", "run_seconds",
              "best_obj", "trees", "actions", "items", "candidates", "seconds_total", "error"]


def runs_file(out_dir, log, seed):
    return os.path.join(out_dir, "runs", f"{log.replace('/', '__')}__s{seed}.jsonl.gz")


# ------------------------------------------------------------------------------------------------ one run
def record_run(task):
    """One GTM run with GNN v2 + A, its best trees at the chosen generations labelled; writes both files."""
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
    chooser = hp["mutator"].chooser
    ga = GeneticAlgorithm()
    with SuppressPrints():
        best = ga.run(eventlog=el, stagnation_limit=task["stagnation_limit"], time_limit=task["time_limit"], **hp)
    run_seconds = time.time() - t0
    objective = hp["objective"]   # set to L_f by the run (the chooser's context too)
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

    header = {"header": True, "version": 1, "data": "details", "log": task["log"], "group": task["group"],
              "seed": task["seed"], "chooser": {"version": os.path.relpath(task["version"], ROOT)},
              "activities": names, "lf_variants": lf, "generations": len(pops),
              "run_seconds": round(run_seconds, 2), "best_obj": best.get_fitness(), "trees": len(picks),
              "settings": {k: task[k] for k in ("time_limit", "stagnation_limit", "at", "tries", "max_candidates",
                                                "tree_seconds", "label_seconds")}}
    with open(path + ".partial", "w", encoding="utf-8") as fh:
        fh.write(json.dumps(header) + "\n")
    values = [(g, which, tree_to_value(tree, chooser.index), tree.get_fitness()) for g, which, tree in picks]
    dense, items = call_with_big_stack(_label, values, chooser.ctx, objective, names, lf_activities, task, path)
    header["labelled_items"] = len(items)
    RD._write_run(path, header, items)

    runs_header = {"header": True, "version": 2, "log": task["log"], "group": task["group"], "seed": task["seed"],
                   "chooser": {"version": os.path.relpath(task["version"], ROOT)}, "activities": names,
                   "lf_variants": lf, "generations": len(pops), "run_seconds": round(run_seconds, 2),
                   "best_obj": best.get_fitness(), "settings": header["settings"], "mut_rows": 0,
                   "dense_trees": len(dense), "labelled_after_run": 0, "v3b": True}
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


def _label(values, ctx, objective, names, lf_activities, task, path):
    """Every action of the picked trees (see the module text). Returns (dense rows, detail items); the items are
    also appended to path.partial as they are done."""
    import numpy as np
    from src.Mutator import canonical, deep_copy_tree
    from src.gnn import actions, details
    from src.gnn.chooser import GNNChooser, SWAP_OPERATORS
    from src.gnn.graph import SLOTS, build_graph
    from src.gnn.serialize import value_to_tree
    rng = random.Random(task["seed"] + 13)
    random.seed(task["seed"] + 17)             # GTM's random details of swaps and loops
    cache = {}

    def obj(tree):
        key = canonical(tree)
        if key not in cache:
            try:
                cache[key] = objective.fitness(tree)
            except Exception:  # a tree the replay cannot handle: no label
                cache[key] = None
        return cache[key]
    run_deadline = time.time() + task["label_seconds"]
    dense, items = [], []
    partial = open(path + ".partial", "a", encoding="utf-8")
    for g_index, which, value, tree_obj in values:
        if time.time() > run_deadline or tree_obj is None:
            break
        deadline = min(run_deadline, time.time() + task["tree_seconds"])
        tree = value_to_tree(value, names)
        graph = build_graph(value, ctx, tree_obj, False)
        nodes, slots, _ = GNNChooser._actions(graph, weights=lambda g, n, s: np.ones(len(n)))
        order = list(range(len(nodes)))
        rng.shuffle(order)
        row_actions, row_details, complete = [], [], True
        for k in order:
            if time.time() > deadline:
                complete = False
                break
            node, (kind, op) = int(nodes[k]), SLOTS[int(slots[k])]
            operator = SWAP_OPERATORS[["SEQ", "XOR", "AND", "O"].index(op)] if op is not None else None
            RD._write_json(path + ".current", {"phase": "labels", "tree": which, "nodes": graph.n,
                                               "kind": kind, "node": node})
            cands = None
            if kind in DETAIL_KINDS:
                target, position, shape = details.candidates(graph, node, kind == "subtree_removal")
                if len(target):
                    cands = (target, position, shape)
            if cands is None:   # swaps, loops, moves/removals without a candidate: GTM's random details
                objs = []
                for _ in range(task["tries"]):
                    copy = deep_copy_tree(tree)
                    try:
                        child = actions.apply(copy, kind, copy.get_all_nodes()[node], operator, lf_activities)
                        objs.append(obj(child))
                    except Exception:
                        objs.append(None)
                row_actions.append([kind, node, op, objs])
                continue
            target, position, shape = cands
            n = len(target)
            pick = list(range(n)) if n <= task["max_candidates"] else sorted(rng.sample(range(n), task["max_candidates"]))
            t_l, p_l, s_l, o_l = [], [], [], []
            for c in pick:
                copy = deep_copy_tree(tree)
                try:
                    child = actions.apply_detail(copy, kind, copy.get_all_nodes()[node],
                                                 (int(target[c]), int(position[c]), int(shape[c])))
                    o = obj(child)
                except Exception:
                    o = None
                if o is None:
                    continue
                t_l.append(int(target[c]))
                p_l.append(int(position[c]))
                s_l.append(int(shape[c]))
                o_l.append(o)
            if not o_l:
                continue
            row_actions.append([kind, node, op, []])
            row_details.append([len(row_actions) - 1, t_l, p_l, s_l, o_l])
            if len(o_l) >= 2:
                item = {"type": "item", "g": g_index, "tree": value, "obj": tree_obj, "cx": False,
                        "kind": KIND_NAME[kind], "source": node, "n_candidates": n, "t": t_l, "p": p_l, "s": s_l,
                        "gain": [round(o - tree_obj, 5) for o in o_l], "today": [],
                        "complete": len(o_l) == len(pick), "stage": which}
                items.append(item)
                partial.write(json.dumps(item, separators=(",", ":")) + "\n")
                partial.flush()
        dense.append({"g": g_index, "which": "best", "stage": which, "tree": value, "tree_obj": tree_obj,
                      "actions": row_actions, "details": row_details, "complete": complete})
    partial.close()
    return dense, items


def _child(task, results):
    try:
        row = record_run(task)
    except BaseException as e:  # noqa: BLE001
        row = {"log": task["log"], "group": task["group"], "seed": task["seed"], "status": "error",
               "error": f"{type(e).__name__}: {e}"[:300]}
    results.put((task["out"], row))


# ------------------------------------------------------------------------------------------------ relabel
def relabel_run(task):
    """SOURCE's runs file -> DEST's, every move and removal with --draws objectives drawn from its candidates as GTM
    draws them with the detail model. Returns counts for the summary."""
    import numpy as np
    import bo_common as C
    C.limit_threads()
    from src.gnn import details
    from src.gnn.graph import build_graph
    from src.gnn.infer import DetailModel
    from src.gnn.log_context import LogContext
    with gzip.open(task["path"], "rt", encoding="utf-8") as fh:
        header = json.loads(fh.readline())
        rows = [json.loads(line) for line in fh]
    ctx = LogContext.from_variants(header["lf_variants"])
    model = DetailModel.load(task["detail_model"])
    rng = np.random.default_rng(task["seed"])
    improve, best = [], []
    for row in rows:
        g = build_graph(row["tree"], ctx, row["tree_obj"], False)
        ht, v = model.encode([g])
        ht, v = ht[:g.n], v[0]
        for k, t, p, s, objs in row.get("details", []):
            kind, node = row["actions"][k][0], row["actions"][k][1]
            t, p, s = (np.asarray(x, np.int64) for x in (t, p, s))
            feats, left, right = details.features(g, ctx, node, kind == "subtree_removal", t, p, s)
            sc = np.asarray(model.score_candidates(ht, v, node, t, left, right, feats), np.float64)
            w = np.exp((sc - sc.max()) / task["tau"])
            q = (1 - task["eps"]) * w / w.sum() + task["eps"] / len(sc)
            draws = rng.choice(len(sc), size=task["draws"], p=q / q.sum())
            row["actions"][k][3] = [objs[i] for i in draws]
            gains = np.asarray(objs) - row["tree_obj"]
            improve.append(float(q @ (gains > GAIN)))
            best.append(bool((gains > GAIN).any()))
    header["relabel"] = {"source": task["source"], "detail_model": os.path.relpath(task["detail_model"], ROOT),
                         "draws": task["draws"], "detail_tau": task["tau"], "detail_eps": task["eps"]}
    os.makedirs(os.path.dirname(task["out"]), exist_ok=True)
    tmp = task["out"] + ".part"
    with gzip.open(tmp, "wt", encoding="utf-8") as fh:
        fh.write(json.dumps(header) + "\n")
        for row in rows:
            fh.write(json.dumps(row, separators=(",", ":")) + "\n")
    os.replace(tmp, task["out"])
    return {"name": os.path.basename(task["path"]), "group": header.get("group", ""), "improve": improve,
            "best": best}


def relabel(args):
    src = os.path.join(HERE, "data", args.relabel, "runs")
    if not os.path.isdir(src):
        sys.exit(f"missing {os.path.relpath(src, ROOT)}")
    out_dir = os.path.join(HERE, "data", args.dataset)
    files = sorted(f for f in os.listdir(src) if f.endswith(".jsonl.gz"))
    tasks = [{"path": os.path.join(src, f), "out": os.path.join(out_dir, "runs", f), "source": args.relabel,
              "detail_model": os.path.abspath(args.detail_model), "draws": args.draws, "tau": args.detail_tau,
              "eps": args.detail_eps, "seed": i} for i, f in enumerate(files)]
    workers = args.workers or os.cpu_count() or 1
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context("spawn")) as pool:
        results = list(pool.map(relabel_run, tasks))
    improve = [x for r in results for x in r["improve"]]
    best = [x for r in results for x in r["best"]]
    lines = [f"# {args.dataset}: {args.relabel} relabelled with {os.path.relpath(args.detail_model, ROOT)}", "",
             f"{len(results)} runs, {len(improve):,} moves and removals. Each gets {args.draws} objectives drawn from "
             f"its evaluated candidates as GTM draws them (detail tau {args.detail_tau}, eps {args.detail_eps}).", "",
             f"- a drawn detail improves the tree: {100 * statistics.mean(improve) if improve else 0:.2f} % "
             f"(some detail improves it: {100 * statistics.mean(best) if best else 0:.2f} %)",
             f"- {time.time() - t0:.0f} s"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "relabel_summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


# ------------------------------------------------------------------------------------------------ summary
def default_stage(d):
    """The stage of a labelled tree in the summary: the last tree of its run, early (generation <= 10) or middle."""
    return "last" if d.get("stage") == "last" else ("early (gen <= 10)" if d["g"] <= 10 else "middle")


def summarize(out_dir, stage_of=default_stage, stages=("early (gen <= 10)", "middle", "last"), title=None):
    """runs.csv from the runs' rows, summary.md: the room on the labelled trees (by stage: stage_of(row) in
    stages)."""
    rows = []
    path = os.path.join(out_dir, "runs.csv")
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
    stats = defaultdict(lambda: {"trees": 0, "any": 0, "any_detail": 0, "any_swaploop": 0, "detail_uniform": [],
                                 "mutations": 0})
    folder = os.path.join(out_dir, "runs")
    for f in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if not f.endswith(".jsonl.gz"):
            continue
        with gzip.open(os.path.join(folder, f), "rt", encoding="utf-8") as fh:
            fh.readline()
            for line in fh:
                d = json.loads(line)
                base = d["tree_obj"]
                stage = stage_of(d)
                any_detail = any((o - base) > GAIN for _, _, _, _, objs in d["details"] for o in objs)
                swaploop = [a for i, a in enumerate(d["actions"]) if a[3]]
                any_sl = any(o is not None and (o - base) > GAIN for a in swaploop for o in a[3])
                uniform = [statistics.mean([(o - base) > GAIN for o in objs]) for _, _, _, _, objs in d["details"]]
                n = sum(len(objs) for *_, objs in d["details"]) + len(swaploop)
                for key in ("all", stage):
                    s = stats[key]
                    s["trees"] += 1
                    s["any"] += any_detail or any_sl
                    s["any_detail"] += any_detail
                    s["any_swaploop"] += any_sl
                    s["detail_uniform"] += uniform
                    s["mutations"] += n
    lines = [title or f"# {os.path.basename(out_dir)}: trees GNN v2 + A reaches, every whole mutation labelled", "",
             f"{len(rows)} runs ({sum(1 for r in rows if r['status'] == 'ok')} ok). A mutation improves the tree when "
             f"its child's objective on L_f is more than {GAIN} above the tree's.", "",
             "| Trees | n | Mutations per tree | Some mutation improves | Some move/removal detail | Some swap/loop "
             "try | A uniformly random detail of a move/removal improves |", "|---|---|---|---|---|---|---|"]
    for key in ("all", *stages):
        s = stats.get(key)
        if not s or not s["trees"]:
            continue
        t = s["trees"]
        lines.append(f"| {key} | {t} | {s['mutations'] / t:.0f} | {100 * s['any'] / t:.0f} % | "
                     f"{100 * s['any_detail'] / t:.0f} % | {100 * s['any_swaploop'] / t:.0f} % | "
                     f"{100 * statistics.mean(s['detail_uniform']) if s['detail_uniform'] else 0:.2f} % |")
    with open(os.path.join(out_dir, "summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


# ------------------------------------------------------------------------------------------------ main
def main():
    import bo_common as C
    import run_validation as V
    ap = argparse.ArgumentParser(description="GNN v3b's training data: GNN v2 + A's trees, every mutation labelled.")
    ap.add_argument("--dataset", default="v3b", help="name of the dataset (GNN/data/<dataset>)")
    ap.add_argument("--set", choices=["training", "validation"], default="training")
    ap.add_argument("--seeds-validation", type=int, default=4)
    ap.add_argument("--seeds-real", type=int, default=4)
    ap.add_argument("--pdc-per-year", type=int, default=16)
    ap.add_argument("--synthetic", type=int, default=200)
    ap.add_argument("--include-bpic2011", action="store_true")
    ap.add_argument("--logs", nargs="*", default=None, help="only these logs (names as in logs.csv)")
    ap.add_argument("--seed", type=int, default=0, help="seed of the log sample (default 0, as GNN/record.py)")
    ap.add_argument("--seed-start", type=int, default=SEED_START, help=f"first seed (default {SEED_START})")
    ap.add_argument("--version", default=os.path.join(ROOT, "GNN", "versions", "gnn_v2_full",
                                                      "best_parameters_bo.csv"),
                    help="the version whose runs give the trees (GNN v2 + A)")
    ap.add_argument("--time-limit", type=float, default=60)
    ap.add_argument("--stagnation-limit", type=int, default=50)
    ap.add_argument("--at", type=int, nargs="+", default=[5, 10, 20, 40, 80, 160, 320],
                    help="generations whose best tree is labelled, besides the last (default 5 10 20 40 80 160 320)")
    ap.add_argument("--tries", type=int, default=3, help="tries of a swap or loop with GTM's random details (3)")
    ap.add_argument("--max-candidates", type=int, default=400, help="details evaluated per move/removal (400)")
    ap.add_argument("--tree-seconds", type=float, default=90, help="labelling per tree, at most (90)")
    ap.add_argument("--label-seconds", type=float, default=360, help="labelling per run, at most (360)")
    ap.add_argument("--workers", type=int, default=0, help="runs at the same time (default: all cores)")
    ap.add_argument("--memory-gb", type=float, default=0, help="memory to plan with (default: 80 %% of the job's)")
    ap.add_argument("--grace-seconds", type=float, default=300)
    ap.add_argument("--heartbeat", type=float, default=120)
    ap.add_argument("--summary-only", action="store_true")
    ap.add_argument("--relabel", default=None, help="SOURCE dataset: write --dataset with its moves and removals "
                                                     "labelled by --detail-model (see the module text)")
    ap.add_argument("--detail-model", default=None, help="the detail model of --relabel (a weights.npz)")
    ap.add_argument("--draws", type=int, default=10, help="--relabel: drawn details per move or removal (10)")
    ap.add_argument("--detail-tau", type=float, default=0.1)
    ap.add_argument("--detail-eps", type=float, default=0.1)
    args = ap.parse_args()
    out_dir = os.path.join(HERE, "data", args.dataset)
    if args.relabel:
        if not args.detail_model:
            sys.exit("--relabel needs --detail-model")
        relabel(args)
        return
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
                      "runs_out": runs_file(out_dir, row["log"], seed),
                      "file": os.path.join(R.LOGS_DIR, row["path"]), "version": args.version,
                      "time_limit": args.time_limit, "stagnation_limit": args.stagnation_limit, "at": args.at,
                      "tries": args.tries, "max_candidates": args.max_candidates, "tree_seconds": args.tree_seconds,
                      "label_seconds": args.label_seconds})
    workers = args.workers or C.physical_cores()[0]
    budget = args.memory_gb or 0.8 * V.memory_limit_gb()
    need = {id(t): 0.6 + os.path.getsize(t["file"]) / 1024 ** 3 * 35 for t in tasks}
    tasks.sort(key=lambda t: -need[id(t)])
    print(f"{len(tasks)} runs to do, at most {workers} at a time, within {budget:.0f} GB of estimated memory",
          flush=True)

    def report(row):
        C.append_rows(os.path.join(out_dir, "runs.csv"), RUN_FIELDS, [row])
        print(f"[{time.strftime('%H:%M:%S')}] {report.done}/{len(tasks)} {row['log']} seed {row['seed']}: "
              f"{row['status']} {row.get('trees', '')} trees, {row.get('items', '')} moves/removals "
              f"{row.get('error', '')}", flush=True)
    report.done = 0
    RD.run_processes(tasks, need, workers, budget, args.grace_seconds, args.heartbeat, out_dir, report,
                     target=_child)
    summarize(out_dir)


if __name__ == "__main__":
    main()
