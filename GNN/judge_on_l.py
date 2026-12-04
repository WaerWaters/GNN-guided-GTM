"""GNN v2b2c: the GNN's training data judged on the full log L as well as on L_f.

GTM selects on L_f (its filtered log: each kept variant once), and some runs end with a tree that scores well on L_f
but badly on L (F1 down to 0.14 in GNN/results/v2b2_validation). GTM stays as it is; the GNN learns that a mutation is
only good when it improves the tree on L_f (so GTM keeps the child) without making it worse on L:

    label = gain_f                       when gain_L >= -tolerance
            min(gain_f, gain_L)          otherwise
    gain_f = the child's objective on L_f minus the reference (as before: the tree's own, or for a crossover child its
             best parent's); gain_L = the child's objective on L minus the mutated tree's (the mutation's own effect
             on L; the parent of a crossover child is not in the recordings)

So a child that improves L_f but loses more than --tolerance on L no longer counts as improving and ranks by its loss
on L. L costs 3-11x as much as L_f to evaluate, so only children that can matter are judged on L: those whose gain_f is
above --l-from (default -0.5: about neutral or better), at most --l-max per tree or mutation (the best by gain_f); the
others keep gain_f (they are bad on L_f already). Logs with more than --max-variants variants in L (BPI Challenge
2018: 28,457) or files larger than --max-mb are not judged (their labels stay). L = the log file the recording was made from.

Two formats (--format):
    details   GNN/record_details.py recordings (GNN/data/<source>/details): every mutation's candidates judged as
              above (they are rebuilt exactly from the stored detail); today's random tries are not stored, so they
              keep their L_f gains
    record    GNN/record.py recordings (GNN/data/<source>/runs, e.g. v1d from GNN/relabel_details.py): per densely
              labelled tree, the actions whose best stored try is above --l-from (at most --l-max) are tried again
              --tries times (swaps and loops with today's random details, moves and removals with --detail-model's
              details drawn as GTM draws them) and judged; the trajectory's mutations that improve on L_f (gain_f >
              0.05) are judged on L (their trees are stored); the rest stays
Objectives are cached by the exact tree (str), as GNN/record.py does. Per run at most --seconds; what is left stays.
summary_l.md: how often an improvement on L_f is worse on L, and how often trees and mutations still have an
improving child once judged.

Usage (from the repository root):
    python GNN/judge_on_l.py --format details --source v2b --dataset v2bl
    python GNN/judge_on_l.py --format record --source v1d --dataset v1dl --detail-model GNN/models/v2b2c/weights.npz
"""
import argparse
import gzip
import json
import os
import random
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

GAIN = 0.05
STALLED = 500           # as GNN/dataset.py
DETAIL_KINDS = ("subtree_removal", "leaf_addition")
MUTATION = {"removal": "subtree_removal", "move": "leaf_addition"}


def log_files():
    """Log name -> its file, for the training logs (logs.csv) and the validation logs (as GNN/record.py)."""
    import record as R
    out = {}
    try:
        for row in R.training_logs():
            out[row["log"]] = os.path.join(R.LOGS_DIR, row["path"])
    except SystemExit:
        pass
    for log, f in R.VALIDATION.items():
        out[log] = os.path.join(R.LOGS_DIR, "bo_candidates", f)
    return out


def combined(gain_f, gain_l, tolerance):
    return gain_f if gain_l >= -tolerance else min(gain_f, gain_l)


class Judge:
    """The two objectives of a run (L_f rebuilt from the recording's variants, L from the log file), cached by the
    exact tree; counts what it judged."""

    def __init__(self, header, path, task):
        from src.EventLog import EventLog
        from src.FileLoader import FileLoader
        from src.SupressPrints import SuppressPrints
        from src.utils import load_hyperparameters_from_csv
        names = header["activities"]
        self.names = names
        self.l_ok, self.reason = False, ""
        lf = EventLog.from_trace_list([[names[i] for i in v] for v in header["lf_variants"]])
        lf.set_unique_activities(lf.unique_activities())
        self.obj_f = load_hyperparameters_from_csv(os.path.join(ROOT, "best_parameters.csv"))["objective"]
        self.obj_f.set_event_log(lf)
        self.lf_activities = sorted(lf.unique_activities())
        if path is None or not os.path.exists(path):
            self.reason = "log file not found"
        elif os.path.getsize(path) > task["max_mb"] * 1024 ** 2:
            self.reason = f"log file over {task['max_mb']} MB"
        else:
            with SuppressPrints():
                el = FileLoader.load_eventlog(path)
            n_var = len({tuple(e.activity for e in t.events) for t in el.traces})
            if n_var > task["max_variants"]:
                self.reason = f"{n_var} variants in L"
            else:
                self.obj_l = load_hyperparameters_from_csv(os.path.join(ROOT, "best_parameters.csv"))["objective"]
                self.obj_l.set_event_log(el)
                self.l_ok = True
        self.cache_f, self.cache_l = {}, {}
        self.stats = defaultdict(float)

    def _eval(self, objective, cache, tree):
        key = str(tree)
        if key not in cache:
            try:
                cache[key] = objective.fitness(tree)
            except Exception:  # a tree the replay cannot handle: no label
                cache[key] = None
        return cache[key]

    def f(self, tree):
        return self._eval(self.obj_f, self.cache_f, tree)

    def l(self, tree):
        self.stats["l_evaluations"] += 1
        return self._eval(self.obj_l, self.cache_l, tree)

    def judge(self, gain_f, child, ref_l, tolerance):
        """The label of a child with L_f gain gain_f; ref_l = the mutated tree's objective on L."""
        if ref_l is None:
            return gain_f
        o = self.l(child)
        if o is None:
            return gain_f
        gain_l = o - ref_l
        self.stats["judged"] += 1
        if gain_f > GAIN:
            self.stats["improving_f"] += 1
            if gain_l < -tolerance:
                self.stats["improving_f_worse_l"] += 1
        return combined(gain_f, gain_l, tolerance)


# ------------------------------------------------------------------------------------------------ details format
def judge_details_run(task):
    from src.GeneticAlgorithm import call_with_big_stack
    t0 = time.time()
    with gzip.open(task["path"], "rt", encoding="utf-8") as fh:
        header = json.loads(fh.readline())
        items = [json.loads(line) for line in fh]
    if not items:
        return _write(task, header, items, {"status": "ok", "note": "no mutations"}, t0)
    judge = Judge(header, task["files"].get(header["log"]), task)
    if judge.l_ok:
        call_with_big_stack(_judge_items, items, judge, task)
    header["judged_on_l"] = {"ok": judge.l_ok, "reason": judge.reason, "l_from": task["l_from"],
                             "l_max": task["l_max"], "tolerance": task["tolerance"], **judge.stats}
    return _write(task, header, items, {"status": "ok", "reason": judge.reason, **judge.stats,
                                        "items": len(items)}, t0)


def _judge_items(items, judge, task):
    from src.gnn import actions
    from src.gnn.serialize import value_to_tree
    deadline = time.time() + task["seconds"]
    for it in items:
        before = [g > GAIN for g in it["gain"]]
        judge.stats["items_with_improving_before"] += any(before)
        if time.time() > deadline:
            judge.stats["items_left"] += 1
            judge.stats["items_with_improving_after"] += any(before)
            continue
        order = sorted((i for i, g in enumerate(it["gain"]) if g > task["l_from"]), key=lambda i: -it["gain"][i])
        order = order[:task["l_max"]]
        if order:
            tree = value_to_tree(it["tree"], judge.names)
            ref_l = judge.l(tree)
            for i in order:
                copy = value_to_tree(it["tree"], judge.names)
                try:
                    child = actions.apply_detail(copy, MUTATION[it["kind"]], copy.get_all_nodes()[it["source"]],
                                                 (it["t"][i], it["p"][i], it["s"][i]))
                except Exception:
                    continue
                it["gain"][i] = round(judge.judge(it["gain"][i], child, ref_l, task["tolerance"]), 5)
            it["judged_on_l"] = len(order)
        judge.stats["items_with_improving_after"] += any(g > GAIN for g in it["gain"])
        judge.stats["items_judged"] += 1


# ------------------------------------------------------------------------------------------------ record format
def judge_record_run(task):
    import numpy as np
    from src.GeneticAlgorithm import call_with_big_stack
    t0 = time.time()
    with gzip.open(task["path"], "rt", encoding="utf-8") as fh:
        header = json.loads(fh.readline())
        if header["mut_rows"] / max(header["generations"] - 1, 1) > STALLED:
            return {"name": task["name"], "status": "stalled (left out)"}
        rows = [json.loads(line) for line in fh]
    judge = Judge(header, task["files"].get(header["log"]), task)
    if judge.l_ok:
        from src.gnn.infer import DetailModel
        from src.gnn.log_context import LogContext
        ctx = LogContext.from_variants(header["lf_variants"])
        model = DetailModel.load(task["detail_model"])
        rng = np.random.default_rng(task["seed"])
        random.seed(task["seed"])
        call_with_big_stack(_judge_rows, rows, judge, ctx, model, rng, task)
    header["judged_on_l"] = {"ok": judge.l_ok, "reason": judge.reason, "l_from": task["l_from"],
                             "l_max": task["l_max"], "tolerance": task["tolerance"], "tries": task["tries"],
                             "detail_model": os.path.relpath(task["detail_model"], ROOT), **judge.stats}
    return _write(task, header, rows, {"status": "ok", "reason": judge.reason, **judge.stats}, t0)


def _judge_rows(rows, judge, ctx, model, rng, task):
    import numpy as np
    from src.ProcessTree import Operator
    from src.gnn import actions, details
    from src.gnn.graph import build_graph
    from src.gnn.serialize import value_to_tree
    deadline = time.time() + task["seconds"]
    tol = task["tolerance"]
    for r in rows:
        if time.time() > deadline:
            judge.stats["rows_left"] += 1
            continue
        if r["type"] == "mut":
            if r["before_obj"] is None or r["after_obj"] is None:
                continue
            ref = r.get("parent_obj")
            if ref is None:
                ref = r["before_obj"]
            gain_f = r["after_obj"] - ref
            if gain_f <= GAIN:
                continue
            ref_l = judge.l(value_to_tree(r["before"], judge.names))
            new = judge.judge(gain_f, value_to_tree(r["after"], judge.names), ref_l, tol)
            if new != gain_f:
                r["after_obj"] = ref + new
                r["judged_on_l"] = True
            continue
        # a densely labelled tree: its best actions tried again and judged
        if r["tree_obj"] is None:
            continue
        tree_obj = r["tree_obj"]
        best = []
        for i, (kind, node, op, objs) in enumerate(r["actions"]):
            gains = [o - tree_obj for o in objs if o is not None]
            if gains and max(gains) > task["l_from"]:
                best.append((max(gains), i))
        judge.stats["dense_with_improving_before"] += any(g > GAIN for g, _ in best)
        best = [i for _, i in sorted(best, reverse=True)[:task["l_max"]]]
        if not best:
            continue
        tree = value_to_tree(r["tree"], judge.names)
        ref_l = judge.l(tree)
        graph = ht = v = None
        for i in best:
            kind, node, op, _ = r["actions"][i]
            new_objs = []
            for _ in range(task["tries"]):
                copy = value_to_tree(r["tree"], judge.names)
                target = copy.get_all_nodes()[node]
                try:
                    if kind in DETAIL_KINDS:
                        if graph is None:
                            graph = build_graph(r["tree"], ctx, tree_obj, False)
                            ht, vv = model.encode([graph])
                            v = vv[0]
                        removal = kind == "subtree_removal"
                        t, p, s = details.candidates(graph, node, removal)
                        if len(t):
                            f, left, right = details.features(graph, ctx, node, removal, t, p, s)
                            sc = np.asarray(model.score_candidates(ht, v, node, t, left, right, f), np.float64)
                            w = np.exp((sc - sc.max()) / task["tau"])
                            pr = (1 - task["eps"]) * w / w.sum() + task["eps"] / len(sc)
                            c = int(rng.choice(len(sc), p=pr / pr.sum()))
                            child = actions.apply_detail(copy, kind, target, (int(t[c]), int(p[c]), int(s[c])))
                        else:
                            child = actions.apply(copy, kind, target, None, judge.lf_activities)
                    else:
                        child = actions.apply(copy, kind, target, Operator(op) if op else None, judge.lf_activities)
                    o = judge.f(child)
                except Exception:
                    o = None
                if o is None:
                    new_objs.append(None)
                    continue
                gain_f = o - tree_obj
                label = judge.judge(gain_f, child, ref_l, tol) if gain_f > task["l_from"] else gain_f
                new_objs.append(round(tree_obj + label, 6))
            r["actions"][i] = [kind, node, op, new_objs]
        r["judged_on_l"] = len(best)
        judge.stats["dense_judged"] += 1
        judge.stats["dense_with_improving_after"] += any(
            o is not None and o - tree_obj > GAIN for a in r["actions"] for o in a[3])


# ------------------------------------------------------------------------------------------------ shared
def _write(task, header, rows, result, t0):
    os.makedirs(os.path.dirname(task["out"]), exist_ok=True)
    tmp = task["out"] + ".part"
    with gzip.open(tmp, "wt", encoding="utf-8") as fh:
        fh.write(json.dumps(header) + "\n")
        for row in rows:
            fh.write(json.dumps(row, separators=(",", ":")) + "\n")
    os.replace(tmp, task["out"])
    return {"name": task["name"], "group": header.get("group"), "seconds": round(time.time() - t0, 1), **result}


def run_safe(task):
    try:
        return (judge_record_run if task["format"] == "record" else judge_details_run)(task)
    except Exception as e:  # noqa: BLE001
        return {"name": task["name"], "status": "error", "error": f"{type(e).__name__}: {e}"[:300]}


def summarize(out_dir, fmt):
    latest = {}
    with open(os.path.join(out_dir, "judge_runs.jsonl"), encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            latest[r["name"]] = r
    ok = [r for r in latest.values() if r.get("status") == "ok"]
    groups = defaultdict(list)
    for r in ok:
        groups["all"].append(r)
        groups[r.get("group") or "?"].append(r)
    not_judged = defaultdict(int)
    for r in ok:
        if r.get("reason"):
            not_judged[r["reason"].split(" variants")[0] if "variants" in r["reason"] else r["reason"]] += 1

    def s(rs, k):
        return sum(r.get(k, 0) for r in rs)
    unit = "mutations" if fmt == "details" else "dense trees"
    before, after = (("items_with_improving_before", "items_with_improving_after") if fmt == "details"
                     else ("dense_with_improving_before", "dense_with_improving_after"))
    n_key = "items_judged" if fmt == "details" else "dense_judged"
    lines = ["# Judged on the full log L", "",
             f"Runs: {len(ok)} ({sum(1 for r in latest.values() if r.get('status') != 'ok')} left out or failed; "
             f"not judged on L: {sum(not_judged.values())} ({dict(not_judged)})). A child improves when its gain on "
             f"L_f is above {GAIN}; it is worse on L when it loses more than the tolerance there.", "",
             f"| Logs | Runs | Children judged on L | Of those improving on L_f | ... and worse on L | {unit} judged | "
             f"with an improving child: before | after |", "|---|---|---|---|---|---|---|---|"]
    for g in ["all"] + sorted(k for k in groups if k != "all"):
        rs = groups[g]
        imp = s(rs, "improving_f")
        lines.append(f"| {g} | {len(rs)} | {int(s(rs, 'judged')):,} | {int(imp):,} | "
                     f"{int(s(rs, 'improving_f_worse_l')):,} ({100 * s(rs, 'improving_f_worse_l') / max(imp, 1):.1f} %)"
                     f" | {int(s(rs, n_key)):,} | {int(s(rs, before)):,} | {int(s(rs, after)):,} |")
    left = s(ok, "items_left") + s(ok, "rows_left")
    lines += ["", f"Left unjudged by the time budget: {int(left):,} {'mutations' if fmt == 'details' else 'rows'}."]
    with open(os.path.join(out_dir, "summary_l.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    errors = [r for r in latest.values() if r.get("status") == "error"]
    if errors:
        for r in errors[:5]:
            print(f"  {r['name']}: {r['error']}")
        sys.exit(f"{len(errors)} runs failed; run the same command again to retry them")


def main():
    ap = argparse.ArgumentParser(description="The GNN's training data judged on the full log L.")
    ap.add_argument("--format", choices=["details", "record"], required=True)
    ap.add_argument("--source", required=True, help="GNN/data/<source> (details/ or runs/)")
    ap.add_argument("--dataset", required=True, help="the judged copy, GNN/data/<dataset>")
    ap.add_argument("--detail-model", default=os.path.join(HERE, "models", "v2b2c", "weights.npz"),
                    help="record format: the details of the moves and removals tried again")
    ap.add_argument("--l-from", type=float, default=-0.5, help="judge children with an L_f gain above this (-0.5)")
    ap.add_argument("--l-max", type=int, default=10, help="per tree / mutation at most (10)")
    ap.add_argument("--tolerance", type=float, default=0.05, help="worse on L = losing more than this there (0.05)")
    ap.add_argument("--tries", type=int, default=3, help="record format: tries per judged action (3)")
    ap.add_argument("--detail-tau", type=float, default=0.1)
    ap.add_argument("--detail-eps", type=float, default=0.1)
    ap.add_argument("--max-variants", type=int, default=3000, help="logs with more variants in L are not judged")
    ap.add_argument("--max-mb", type=float, default=400, help="log files larger than this are not judged (400)")
    ap.add_argument("--seconds", type=float, default=2400, help="per run at most (2400)")
    ap.add_argument("--workers", type=int, default=0)
    args = ap.parse_args()
    sub = "details" if args.format == "details" else "runs"
    src = os.path.join(HERE, "data", args.source, sub)
    if not os.path.isdir(src):
        sys.exit(f"missing {src}")
    if args.format == "record" and not os.path.exists(args.detail_model):
        sys.exit(f"missing {args.detail_model}")
    from src.gnn import details, fast
    fast.warm_up()
    details.warm_up()
    files = log_files()
    out_dir = os.path.join(HERE, "data", args.dataset)
    tasks = []
    for i, f in enumerate(sorted(os.listdir(src))):
        if not f.endswith(".jsonl.gz"):
            continue
        out = os.path.join(out_dir, sub, f)
        if os.path.exists(out):
            continue
        tasks.append({"format": args.format, "path": os.path.join(src, f), "out": out,
                      "name": f[:-len(".jsonl.gz")], "files": files, "l_from": args.l_from, "l_max": args.l_max,
                      "tolerance": args.tolerance, "tries": args.tries, "tau": args.detail_tau,
                      "eps": args.detail_eps, "max_variants": args.max_variants, "max_mb": args.max_mb,
                      "seconds": args.seconds, "seed": 9000 + i,
                      "detail_model": os.path.abspath(args.detail_model)})
    tasks.sort(key=lambda t: -os.path.getsize(t["path"]))
    workers = args.workers or os.cpu_count() or 1
    print(f"{len(tasks)} runs to judge with {workers} processes -> {out_dir}", flush=True)
    os.makedirs(out_dir, exist_ok=True)
    log_path = os.path.join(out_dir, "judge_runs.jsonl")
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context("spawn")) as pool:
        for i, r in enumerate(pool.map(run_safe, tasks, chunksize=1), 1):
            with open(log_path, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(r) + "\n")
            if i % 25 == 0 or i == len(tasks):
                print(f"[{time.strftime('%H:%M:%S')}] {i}/{len(tasks)} runs, {time.time() - t0:.0f} s", flush=True)
    if os.path.exists(log_path):
        summarize(out_dir, args.format)


if __name__ == "__main__":
    main()
