"""GNN v2b2: GNN v1's training data (GNN/record.py recordings) with every move and removal labelled as GNN v2b does
it, so an action model trained on it knows what a move or a removal is worth once its details are chosen.

GNN v1 learned from moves and removals with today's random details, which rarely pay off, so it rarely picks them;
with a detail model choosing the details they pay off far more often (GNN/record_details.py). Per run of
GNN/data/<source>/runs, a copy in GNN/data/<dataset>/runs where
    dense rows   every move and removal of a densely labelled tree is tried again --tries times with its details drawn
                 as GTM draws them in GNN v2b (the detail model's scores, detail_tau, detail_eps; src/gnn/chooser.py);
                 its objectives replace the old ones. Swaps and loops keep theirs (their details stay random).
                 A tree whose moves and removals have no detail candidate keeps today's labels for them (what GTM
                 would do: today's random details)
    mut rows     the moves and removals of the run's trajectory are left out (their details were random); the other
                 mutations are kept
L_f is rebuilt from the header's variants (each once, as GTM's filter keeps them) and checked: the objective of the
first --check dense trees must come out as recorded. Stalled runs (GNN/dataset.py leaves them out) are not copied.
Dense trees not relabelled within --seconds per run are left out. summary.md: how often a move or a removal improves
its tree, before and after.

Then GNN/dataset.py and GNN/train.py as for GNN v1 (GNN/run_size.py runs the whole chain).

Usage (from the repository root):
    python GNN/relabel_details.py --source v1 --dataset v1d --detail-model GNN/models/v2b2/weights.npz
    python GNN/relabel_details.py --source v1_val --dataset v1d_val --detail-model GNN/models/v2b2/weights.npz
"""
import argparse
import gzip
import json
import os
import sys
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tests", "bayesian_optimization"))

GAIN = 0.05
STALLED = 500           # as GNN/dataset.py
DETAIL_KINDS = ("subtree_removal", "leaf_addition")


def relabel_run(task):
    """One recording -> its relabelled copy. Returns a dict of counts for summary.md."""
    import numpy as np
    import bo_common as C
    C.limit_threads()
    from src.EventLog import EventLog
    from src.GeneticAlgorithm import call_with_big_stack
    from src.gnn.graph import build_graph
    from src.gnn.infer import DetailModel
    from src.gnn.log_context import LogContext
    from src.utils import load_hyperparameters_from_csv

    t0 = time.time()
    with gzip.open(task["path"], "rt", encoding="utf-8") as fh:
        header = json.loads(fh.readline())
        if header["mut_rows"] / max(header["generations"] - 1, 1) > STALLED:
            return {"name": task["name"], "status": "stalled (left out)"}
        mut, dense = [], []
        for line in fh:
            row = json.loads(line)
            (mut if row["type"] == "mut" else dense).append(row)
    names = header["activities"]
    lf = EventLog.from_trace_list([[names[i] for i in v] for v in header["lf_variants"]])
    lf.set_unique_activities(lf.unique_activities())
    objective = load_hyperparameters_from_csv(os.path.join(ROOT, "best_parameters.csv"))["objective"]
    objective.set_event_log(lf)
    ctx = LogContext.from_variants(header["lf_variants"])
    model = DetailModel.load(task["detail_model"])
    rng = np.random.default_rng(task["seed"])
    dense = [r for r in dense if r["tree_obj"] is not None]
    out = call_with_big_stack(_relabel, dense, names, objective, ctx, model, rng, task, build_graph)
    kept_mut = [r for r in mut if r["kind"] not in DETAIL_KINDS]
    header["relabel"] = {"detail_model": os.path.relpath(task["detail_model"], ROOT), "tries": task["tries"],
                         "detail_tau": task["tau"], "detail_eps": task["eps"], "source": task["source"],
                         "dense_relabelled": len(out["rows"]), "dense_left_out": len(dense) - len(out["rows"]),
                         "mut_left_out": len(mut) - len(kept_mut), "objective_checked": out["checked"],
                         "objective_mismatches": out["mismatches"]}
    os.makedirs(os.path.dirname(task["out"]), exist_ok=True)
    tmp = task["out"] + ".part"
    with gzip.open(tmp, "wt", encoding="utf-8") as fh:
        fh.write(json.dumps(header) + "\n")
        for row in kept_mut:
            fh.write(json.dumps(row, separators=(",", ":")) + "\n")
        for row in out["rows"]:
            fh.write(json.dumps(row, separators=(",", ":")) + "\n")
    os.replace(tmp, task["out"])
    return {"name": task["name"], "group": header.get("group"), "status": "ok", "seconds": round(time.time() - t0, 1),
            "checked": out["checked"], "mismatches": out["mismatches"], "no_candidates": out["no_candidates"],
            "dense": len(dense), "relabelled": len(out["rows"]),
            **{f"{k}_n": len(out[k]) for k in ("before", "after", "trees_before", "trees_after")},
            **{f"{k}_sum": float(sum(out[k])) for k in ("before", "after", "trees_before", "trees_after")}}


def relabel_safe(task):
    try:
        return relabel_run(task)
    except Exception as e:  # noqa: BLE001
        return {"name": task["name"], "status": "error", "error": f"{type(e).__name__}: {e}"[:300]}


def _relabel(dense, names, objective, ctx, model, rng, task, build_graph):
    import numpy as np
    from src.Mutator import canonical, deep_copy_tree
    from src.gnn import actions, details
    from src.gnn.serialize import value_to_tree
    cache = {}

    def obj(tree):
        key = canonical(tree)
        if key not in cache:
            try:
                cache[key] = objective.fitness(tree)
            except Exception:  # a tree the replay cannot handle: no label
                cache[key] = None
        return cache[key]

    deadline = time.time() + task["seconds"]
    res = {"rows": [], "checked": 0, "mismatches": 0, "before": [], "after": [], "trees_before": [],
           "trees_after": [], "no_candidates": 0}
    for start in range(0, len(dense), 64):
        if time.time() > deadline:
            break
        chunk = dense[start:start + 64]
        graphs = [build_graph(r["tree"], ctx, r["tree_obj"], False) for r in chunk]
        ht, v = model.encode(graphs)
        off = np.r_[0, np.cumsum([g.n for g in graphs])]
        for j, (row, g) in enumerate(zip(chunk, graphs)):
            if time.time() > deadline:
                break
            tree = value_to_tree(row["tree"], names)
            if res["checked"] < task["check"]:
                res["checked"] += 1
                o = obj(tree)
                if o is None or abs(o - row["tree_obj"]) > 1e-6:
                    res["mismatches"] += 1
            h = ht[off[j]:off[j + 1]]
            any_before = any_after = False
            new_actions = []
            for kind, node, op, objs in row["actions"]:
                if kind not in DETAIL_KINDS:
                    new_actions.append([kind, node, op, objs])
                    continue
                removal = kind == "subtree_removal"
                before = [o - row["tree_obj"] > GAIN for o in objs if o is not None]
                target, position, shape = details.candidates(g, node, removal)
                if not len(target):            # GTM would use today's random details: their labels stay
                    res["no_candidates"] += 1
                    new_actions.append([kind, node, op, objs])
                    after = before
                else:
                    feats, left, right = details.features(g, ctx, node, removal, target, position, shape)
                    s = np.asarray(model.score_candidates(h, v[j], node, target, left, right, feats), np.float64)
                    w = np.exp((s - s.max()) / task["tau"])
                    p = (1 - task["eps"]) * w / w.sum() + task["eps"] / len(s)
                    picks = rng.choice(len(s), size=task["tries"], p=p / p.sum())
                    new_objs = []
                    for c in picks:
                        copy = deep_copy_tree(tree)
                        try:
                            child = actions.apply_detail(copy, kind, copy.get_all_nodes()[node],
                                                         (int(target[c]), int(position[c]), int(shape[c])))
                            new_objs.append(obj(child))
                        except Exception:
                            new_objs.append(None)
                    new_actions.append([kind, node, op, new_objs])
                    after = [o - row["tree_obj"] > GAIN for o in new_objs if o is not None]
                if before:
                    res["before"].append(sum(before) / len(before))
                    any_before = any_before or any(before)
                if after:
                    res["after"].append(sum(after) / len(after))
                    any_after = any_after or any(after)
            res["trees_before"].append(any_before)
            res["trees_after"].append(any_after)
            res["rows"].append(dict(row, actions=new_actions, relabelled=True))
    return res


def main():
    ap = argparse.ArgumentParser(description="GNN v1's data with moves and removals labelled with chosen details.")
    ap.add_argument("--source", default="v1", help="the recordings (GNN/data/<source>/runs)")
    ap.add_argument("--dataset", default="v1d", help="the copy (GNN/data/<dataset>/runs)")
    ap.add_argument("--detail-model", default=os.path.join(HERE, "models", "v2b2", "weights.npz"))
    ap.add_argument("--tries", type=int, default=3, help="tries per move or removal (3, as GNN v1's labels)")
    ap.add_argument("--detail-tau", type=float, default=0.1)
    ap.add_argument("--detail-eps", type=float, default=0.1)
    ap.add_argument("--check", type=int, default=5, help="dense trees per run whose objective is recomputed (5)")
    ap.add_argument("--seconds", type=float, default=1800, help="per run at most (1800)")
    ap.add_argument("--workers", type=int, default=0, help="processes (default: all cores)")
    args = ap.parse_args()
    src = os.path.join(HERE, "data", args.source, "runs")
    if not os.path.isdir(src):
        sys.exit(f"missing {src}: GNN v1's recordings (GNN/record.py)")
    if not os.path.exists(args.detail_model):
        sys.exit(f"missing {args.detail_model}")
    from src.gnn import details, fast
    fast.warm_up()
    details.warm_up()
    out_dir = os.path.join(HERE, "data", args.dataset)
    tasks = []
    for i, f in enumerate(sorted(os.listdir(src))):
        if f.endswith(".jsonl.gz"):
            out = os.path.join(out_dir, "runs", f)
            if not os.path.exists(out):
                tasks.append({"path": os.path.join(src, f), "out": out, "name": f[:-len(".jsonl.gz")],
                              "detail_model": os.path.abspath(args.detail_model), "tries": args.tries,
                              "tau": args.detail_tau, "eps": args.detail_eps, "check": args.check,
                              "seconds": args.seconds, "seed": 7000 + i, "source": args.source})
    # the big recordings first, so they do not end last
    tasks.sort(key=lambda t: -os.path.getsize(t["path"]))
    workers = args.workers or os.cpu_count() or 1
    print(f"{len(tasks)} runs to relabel with {workers} processes -> {out_dir}", flush=True)
    os.makedirs(out_dir, exist_ok=True)
    t0 = time.time()
    log_path = os.path.join(out_dir, "relabel_runs.jsonl")
    with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context("spawn")) as pool:
        for i, r in enumerate(pool.map(relabel_safe, tasks, chunksize=1), 1):
            with open(log_path, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(r) + "\n")
            if r.get("status") == "error":
                print(f"  {r['name']}: {r['error']}", flush=True)
            if i % 25 == 0 or i == len(tasks):
                print(f"[{time.strftime('%H:%M:%S')}] {i}/{len(tasks)} runs, {time.time() - t0:.0f} s", flush=True)
    errors = []
    with open(log_path, encoding="utf-8") as fh:
        results = [json.loads(line) for line in fh]
    summarize(out_dir, results)
    errors = [r for r in results if r.get("status") == "error"]
    if errors:
        sys.exit(f"{len(errors)} runs failed (see {log_path}); run the same command again to retry them")


def summarize(out_dir, results):
    """relabel_summary.md over every run relabelled so far (relabel_runs.jsonl)."""
    latest = {}
    for r in results:
        latest[r["name"]] = r
    ok = [r for r in latest.values() if r.get("status") == "ok"]
    if not ok:
        return
    groups = defaultdict(list)
    for r in ok:
        groups["all"].append(r)
        groups[r.get("group") or "?"].append(r)

    def mean(rs, k):
        n = sum(r[f"{k}_n"] for r in rs)
        return sum(r[f"{k}_sum"] for r in rs) / n if n else float("nan")
    stalled = sum(1 for r in latest.values() if r.get("status", "").startswith("stalled"))
    lines = ["# GNN v1's data with moves and removals labelled with chosen details", "",
             f"Runs relabelled: {len(ok)} ({stalled} stalled runs left out). A move or a removal improves its tree when "
             "a try gains more than 0.05; before = today's random details (GNN v1's labels), after = details drawn "
             "as GNN v2b draws them.", "",
             f"Objective check: {sum(r['mismatches'] for r in ok)} of {sum(r['checked'] for r in ok)} recomputed dense "
             "trees differ from the recorded objective (must be 0).",
             f"Moves and removals without a detail candidate (labels kept): {sum(r['no_candidates'] for r in ok)}.", "",
             "| Logs | Runs | Dense trees | Relabelled | A try improves: before | after | Trees with an improving move "
             "or removal: before | after |", "|---|---|---|---|---|---|---|---|"]
    for g in ["all"] + sorted(k for k in groups if k != "all"):
        rs = groups[g]
        lines.append(f"| {g} | {len(rs)} | {sum(r['dense'] for r in rs):,} | {sum(r['relabelled'] for r in rs):,} | "
                     f"{100 * mean(rs, 'before'):.2f} % | {100 * mean(rs, 'after'):.2f} % | "
                     f"{100 * mean(rs, 'trees_before'):.1f} % | {100 * mean(rs, 'trees_after'):.1f} % |")
    with open(os.path.join(out_dir, "relabel_summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
