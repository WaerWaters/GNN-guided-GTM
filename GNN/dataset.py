"""Phase 3: from the recordings (GNN/record.py) to the GNN's training samples. One sample = one tree (its input graph,
src/gnn/graph.py) with labels for some of its actions; the graph features are computed here, so they can change
without recording again (--features names the version of the features).

Per run file GNN/data/<dataset>/runs/<run>.jsonl.gz one file GNN/data/<dataset>/graphs_<features>/<run>.npz:
    the log's activity nodes and edges (src/gnn/log_context.py), once per run
    dense samples       every densely labelled tree (the best, the middle and the worst tree of a population): every
                        allowed action, its gain = the mean objective of its children (3 tries) - the tree's
    trajectory samples  the trees GTM mutated in the run, with the actions it took: the best parent of a generation
                        (all its mutations in that generation together) and the crossover children (one mutation
                        each; at most --cap-crossover per run, drawn at random)
The gain of a trajectory mutation is measured against the tournament's best parent (for a crossover child the tree
it came from: improving a damaged crossover child is not progress); from recordings without the parent's objective
(v1) the parent is the best of the generation's mutated best parents. Several tries of the same action on the same
tree are averaged (its secondary choices are random): the label is the mean gain and the share of tries that
improved by more than GAIN. Swaps to the node's own operator (GTM's random swap allows them; the GNN does not) are
left out. Stalled runs (record.py: more than 500 mutations per generation) are left out.

--graphs names the output folder (graphs_<name>): f1 = the features f1 with every label, as v1 was trained; f1n = the
same without the swaps of single-child nodes (SEQ(a), XOR(a) and AND(a) are the same model, so the child equals the
tree and its gain is 0). The GNN chooser never offers those swaps (src/gnn/chooser.py), but with them in the labels
the ranking loss learned to put gain-0 actions first on trees where every real action loses (phase 4).

Usage (from the repository root):
    python GNN/dataset.py --dataset v1
    python GNN/dataset.py --dataset v1_val
    python GNN/dataset.py --dataset v2a --graphs f1n
The training script reads the .npz files with load() and assembles batches with batch().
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

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)

from src.gnn.graph import TREE_FEATURES, build_graph, slot_of  # noqa: E402
from src.gnn.log_context import ACT_EDGE_FEATURES, ACT_FEATURES, LogContext  # noqa: E402

GAIN = 0.05
STALLED = 500
FEATURES = "f1"
GRAPHS = {"f1": False, "f1n": True}   # graphs folder -> whether the swaps of single-child nodes are left out
# sample kinds
BEST_PARENT, CROSSOVER, DENSE_BEST, DENSE_MIDDLE, DENSE_WORST = range(5)
SAMPLE_KINDS = ["best_parent", "crossover_child", "dense_best", "dense_middle", "dense_worst"]
DENSE_KIND = {"best": DENSE_BEST, "middle": DENSE_MIDDLE, "worst": DENSE_WORST}
OP_KIND = {"SEQ": 0, "XOR": 1, "AND": 2, "O": 3}


def _node_kind(value, index):
    """The KINDS index of node `index` (pre-order) of a serialized tree."""
    stack, i = [value], 0
    while stack:
        v = stack.pop()
        if i == index:
            if v is None:
                return 5
            return 4 if isinstance(v, int) else OP_KIND.get(v[0], 2)
        i += 1
        if isinstance(v, list):
            stack.extend(reversed(v[1:]))
    raise IndexError(index)


def build_run(task):
    """One recording -> one .npz of samples. Returns (run name, number of samples, note)."""
    path, out, cap, seed = task["path"], task["out"], task["cap"], task["seed"]
    drop_noop = task.get("drop_noop", False)
    rng = random.Random(seed)
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        header = json.loads(fh.readline())
        name = os.path.basename(path)[:-len(".jsonl.gz")]
        if header["mut_rows"] / max(header["generations"] - 1, 1) > STALLED:
            return name, 0, "stalled"
        mut, dense = [], []
        for line in fh:
            row = json.loads(line)
            (mut if row["type"] == "mut" else dense).append(row)
    ctx = LogContext.from_variants(header["lf_variants"])

    samples = []  # (value, objective, crossover, kind, generation, labels {(node, slot): [gains]})
    for row in dense:
        if row["tree_obj"] is None:
            continue
        labels = {}
        for kind, node, op, objs in row["actions"]:
            gains = [o - row["tree_obj"] for o in objs if o is not None]
            if gains:
                labels[(node, slot_of(kind, op))] = gains
        if labels:
            samples.append((row["tree"], row["tree_obj"], False, DENSE_KIND[row["which"]], row["g"], labels))

    mut = [r for r in mut if r["before_obj"] is not None and r["after_obj"] is not None]
    best_parent = {}
    for r in mut:
        if not r["crossover"]:
            best_parent[r["g"]] = max(best_parent.get(r["g"], float("-inf")), r["before_obj"])
    groups = {}   # (generation, tree text, crossover) -> [value, reference objective, labels]
    skipped_same_op = 0
    for r in mut:
        ref = r.get("parent_obj")
        if ref is None:
            ref = r["before_obj"] if not r["crossover"] else best_parent.get(r["g"])
        if ref is None:
            continue
        if r["kind"] == "operator_swap" and _node_kind(r["before"], r["node"]) == OP_KIND.get(r["op"], -1):
            skipped_same_op += 1
            continue
        key = (r["g"], json.dumps(r["before"], separators=(",", ":")), r["crossover"])
        if key not in groups:
            groups[key] = [r["before"], ref, defaultdict(list)]
        groups[key][2][(r["node"], slot_of(r["kind"], r["op"]))].append(r["after_obj"] - ref)
    best_groups = [(k, v) for k, v in groups.items() if not k[2]]
    cross_groups = [(k, v) for k, v in groups.items() if k[2]]
    if len(cross_groups) > cap:
        cross_groups = rng.sample(cross_groups, cap)
    for (g, _, crossover), (value, ref, labels) in best_groups + cross_groups:
        samples.append((value, ref, crossover, CROSSOVER if crossover else BEST_PARENT, g, dict(labels)))

    xs, parents, nexts, acts, kinds, globs = [], [], [], [], [], []
    node_off, lab_off = [0], [0]
    lab_node, lab_slot, lab_gain, lab_imp, lab_n = [], [], [], [], []
    s_kind, s_gen, s_obj = [], [], []
    for value, obj, crossover, kind, g, labels in samples:
        gr = build_graph(value, ctx, obj, crossover)
        ok = [(n, s) for (n, s) in labels if n < gr.n and not (drop_noop and s < 4 and gr.n_children[n] == 1)]
        if not ok:
            continue
        xs.append(gr.x)
        parents.append(gr.parent)
        nexts.append(gr.next_sibling)
        acts.append(gr.activity)
        kinds.append(gr.kind)
        globs.append(gr.glob)
        node_off.append(node_off[-1] + gr.n)
        for (n, s) in ok:
            gains = labels[(n, s)]
            lab_node.append(n)
            lab_slot.append(s)
            lab_gain.append(float(np.mean(gains)))
            lab_imp.append(float(np.mean([x > GAIN for x in gains])))
            lab_n.append(len(gains))
        lab_off.append(len(lab_node))
        s_kind.append(kind)
        s_gen.append(g)
        s_obj.append(obj)
    if not xs:
        return name, 0, "no samples"
    tmp = out + ".part.npz"
    np.savez_compressed(
        tmp,
        act_x=ctx.act_features, edge_src=ctx.edge_src, edge_dst=ctx.edge_dst, edge_x=ctx.edge_features,
        x=np.concatenate(xs), parent=np.concatenate(parents), next_sibling=np.concatenate(nexts),
        activity=np.concatenate(acts), kind=np.concatenate(kinds), glob=np.stack(globs),
        node_off=np.asarray(node_off, np.int64), lab_off=np.asarray(lab_off, np.int64),
        lab_node=np.asarray(lab_node, np.int64), lab_slot=np.asarray(lab_slot, np.int64),
        lab_gain=np.asarray(lab_gain, np.float32), lab_improve=np.asarray(lab_imp, np.float32),
        lab_n=np.asarray(lab_n, np.int32), s_kind=np.asarray(s_kind, np.int64), s_gen=np.asarray(s_gen, np.int64),
        s_obj=np.asarray(s_obj, np.float32),
        meta=np.array(json.dumps({"log": header["log"], "group": header["group"], "seed": header["seed"],
                                  "features": FEATURES, "skipped_same_operator": skipped_same_op})))
    os.replace(tmp, out)
    return name, len(xs), ""


# ------------------------------------------------------------------------------------------------ loading
class Run:
    """The samples of one run (arrays of its .npz) and where each sample's nodes and labels are."""

    def __init__(self, path):
        z = np.load(path)
        for k in z.files:
            setattr(self, k, z[k])
        self.meta = json.loads(str(z["meta"]))
        self.name = os.path.basename(path)[:-4]
        self.n_samples = len(self.s_kind)


def load(dataset: str, features: str = FEATURES, logs=None):
    """Every run of a dataset (GNN/data/<dataset>/graphs_<features>/*.npz), optionally only some logs."""
    folder = os.path.join(HERE, "data", dataset, f"graphs_{features}")
    if not os.path.isdir(folder):
        sys.exit(f"{folder} does not exist: run python GNN/dataset.py --dataset {dataset} first")
    runs = []
    for f in sorted(os.listdir(folder)):
        if f.endswith(".npz") and not f.endswith(".part.npz"):
            run = Run(os.path.join(folder, f))
            if logs is None or run.meta["log"] in logs:
                runs.append(run)
    return runs


def batch(items, use_activities: bool = True):
    """A batch of samples, items = [(run, sample index)], as NumPy arrays: the tree nodes and activity nodes of every
    sample (each sample gets its own copy of its log's activity nodes), the edges of every relation, the graph of
    every node, and the labelled actions."""
    xs, kinds, t_graph, globs = [], [], [], []
    ax, a_graph = [], []
    rel = {r: ([], []) for r in ("p2c", "next", "leaf", "act")}
    ex = []
    l_node, l_slot, l_gain, l_imp, l_n, l_graph = [], [], [], [], [], []
    s_kind = []
    t_off = a_off = 0
    for b, (run, s) in enumerate(items):
        lo, hi = run.node_off[s], run.node_off[s + 1]
        n = hi - lo
        xs.append(run.x[lo:hi])
        kinds.append(run.kind[lo:hi])
        t_graph.append(np.full(n, b, np.int64))
        globs.append(run.glob[s])
        par = run.parent[lo:hi]
        child = np.nonzero(par >= 0)[0]
        rel["p2c"][0].append(par[child] + t_off)
        rel["p2c"][1].append(child + t_off)
        nxt = run.next_sibling[lo:hi]
        has = np.nonzero(nxt >= 0)[0]
        rel["next"][0].append(has + t_off)
        rel["next"][1].append(nxt[has] + t_off)
        if use_activities:
            A = len(run.act_x)
            ax.append(run.act_x)
            a_graph.append(np.full(A, b, np.int64))
            act = run.activity[lo:hi]
            leaf = np.nonzero(act >= 0)[0]
            rel["leaf"][0].append(leaf + t_off)
            rel["leaf"][1].append(act[leaf] + a_off)
            rel["act"][0].append(run.edge_src + a_off)
            rel["act"][1].append(run.edge_dst + a_off)
            ex.append(run.edge_x)
            a_off += A
        llo, lhi = run.lab_off[s], run.lab_off[s + 1]
        l_node.append(run.lab_node[llo:lhi] + t_off)
        l_slot.append(run.lab_slot[llo:lhi])
        l_gain.append(run.lab_gain[llo:lhi])
        l_imp.append(run.lab_improve[llo:lhi])
        l_n.append(run.lab_n[llo:lhi])
        l_graph.append(np.full(lhi - llo, b, np.int64))
        s_kind.append(run.s_kind[s])
        t_off += n

    def cat(parts, dtype, width=None):
        if parts:
            return np.concatenate(parts).astype(dtype)
        return np.zeros((0,) if width is None else (0, width), dtype)
    out = {
        "x": cat(xs, np.float32, len(TREE_FEATURES)), "kind": cat(kinds, np.int64), "t_graph": cat(t_graph, np.int64),
        "glob": np.stack(globs).astype(np.float32), "n_graphs": len(items),
        "ax": cat(ax, np.float32, len(ACT_FEATURES)), "a_graph": cat(a_graph, np.int64),
        "edge_x": cat(ex, np.float32, len(ACT_EDGE_FEATURES)),
        "l_node": cat(l_node, np.int64), "l_slot": cat(l_slot, np.int64), "l_gain": cat(l_gain, np.float32),
        "l_improve": cat(l_imp, np.float32), "l_n": cat(l_n, np.float32), "l_graph": cat(l_graph, np.int64),
        "s_kind": np.asarray(s_kind, np.int64),
    }
    for r, (src, dst) in rel.items():
        out[f"{r}_src"] = cat(src, np.int64)
        out[f"{r}_dst"] = cat(dst, np.int64)
    return out


# ------------------------------------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description="Recordings to GNN training samples (graphs with labels).")
    ap.add_argument("--dataset", default="v1")
    ap.add_argument("--graphs", choices=list(GRAPHS), default=FEATURES,
                    help="output graphs_<name>: f1 (every label) or f1n (no swaps of single-child nodes)")
    ap.add_argument("--cap-crossover", type=int, default=400, help="crossover children per run at most (400)")
    ap.add_argument("--workers", type=int, default=0, help="processes (default: all cores)")
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    src = os.path.join(HERE, "data", args.dataset, "runs")
    out_dir = os.path.join(HERE, "data", args.dataset, f"graphs_{args.graphs}")
    os.makedirs(out_dir, exist_ok=True)
    tasks = []
    for f in sorted(os.listdir(src)):
        if f.endswith(".jsonl.gz"):
            out = os.path.join(out_dir, f[:-len(".jsonl.gz")] + ".npz")
            if not os.path.exists(out):
                tasks.append({"path": os.path.join(src, f), "out": out, "cap": args.cap_crossover,
                              "seed": args.seed + len(tasks), "drop_noop": GRAPHS[args.graphs]})
    workers = args.workers or os.cpu_count() or 1
    print(f"{len(tasks)} runs to build with {workers} processes -> {out_dir}", flush=True)
    t0, total, notes = time.time(), 0, defaultdict(list)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for i, (name, n, note) in enumerate(pool.map(build_run, tasks, chunksize=1), 1):
            total += n
            if note:
                notes[note].append(name)
            if i % 25 == 0 or i == len(tasks):
                print(f"[{time.strftime('%H:%M:%S')}] {i}/{len(tasks)} runs, {total:,} samples, "
                      f"{time.time() - t0:.0f} s", flush=True)
    for note, names in notes.items():
        print(f"{note}: {len(names)} runs ({', '.join(names[:5])}{' ...' if len(names) > 5 else ''})")


if __name__ == "__main__":
    main()
