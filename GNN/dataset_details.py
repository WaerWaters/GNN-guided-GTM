"""GNN v2b: from the detail recordings (GNN/record_details.py) to training samples. One sample = one recorded move or
removal: its tree's input graph (src/gnn/graph.py) and its labelled detail candidates with their DETAIL_FEATURES
(src/gnn/details.py, the same code GTM runs), neighbours and gains.

Per run file GNN/data/<dataset>/details/<run>.jsonl.gz one file GNN/data/<dataset>/samples_d1/<run>.npz. The training
and evaluation scripts read them with load() and assemble batches with batch().

Usage (from the repository root):
    python GNN/dataset_details.py --dataset v2b
    python GNN/dataset_details.py --dataset v2b_val
"""
import argparse
import gzip
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)

from src.gnn import details  # noqa: E402
from src.gnn.graph import build_graph  # noqa: E402
from src.gnn.log_context import LogContext  # noqa: E402

FEATURES = "d1"
GAIN = 0.05


def build_run(task):
    """One detail recording -> one .npz. Returns (run name, samples, candidates)."""
    path, out = task["path"], task["out"]
    name = os.path.basename(path)[:-len(".jsonl.gz")]
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        header = json.loads(fh.readline())
        items = [json.loads(line) for line in fh]
    if not items:   # a run stopped before any mutation was labelled (record_details.py)
        return name, 0, 0
    ctx = LogContext.from_variants(header["lf_variants"])
    xs, parents, nexts, globs = [], [], [], []
    node_off, cand_off = [0], [0]
    i_source, i_removal, i_cx, i_g, i_obj, i_today, i_today_imp, i_n = [], [], [], [], [], [], [], []
    c_t, c_p, c_s, c_l, c_r, c_x, c_gain = [], [], [], [], [], [], []
    for it in items:
        g = build_graph(it["tree"], ctx, it["obj"], it["cx"])
        removal = it["kind"] == "removal"
        t = np.asarray(it["t"], np.int64)
        p = np.asarray(it["p"], np.int64)
        s = np.asarray(it["s"], np.int64)
        feats, left, right = details.features(g, ctx, it["source"], removal, t, p, s)
        xs.append(g.x)
        parents.append(g.parent)
        nexts.append(g.next_sibling)
        globs.append(g.glob)
        node_off.append(node_off[-1] + g.n)
        c_t.append(t)
        c_p.append(p)
        c_s.append(s)
        c_l.append(left)
        c_r.append(right)
        c_x.append(feats)
        c_gain.append(np.asarray(it["gain"], np.float32))
        cand_off.append(cand_off[-1] + len(t))
        i_source.append(it["source"])
        i_removal.append(removal)
        i_cx.append(it["cx"])
        i_g.append(it["g"])
        i_obj.append(it["obj"])
        today = it.get("today") or []
        i_today.append(float(np.mean(today)) if today else np.nan)
        i_today_imp.append(float(np.mean([x > GAIN for x in today])) if today else np.nan)
        i_n.append(it["n_candidates"])
    if not xs:
        return name, 0, 0
    tmp = out + ".part.npz"
    np.savez_compressed(
        tmp, x=np.concatenate(xs), parent=np.concatenate(parents), next_sibling=np.concatenate(nexts),
        glob=np.stack(globs), node_off=np.asarray(node_off, np.int64), cand_off=np.asarray(cand_off, np.int64),
        i_source=np.asarray(i_source, np.int64), i_removal=np.asarray(i_removal, bool), i_cx=np.asarray(i_cx, bool),
        i_g=np.asarray(i_g, np.int64), i_obj=np.asarray(i_obj, np.float32),
        i_today_gain=np.asarray(i_today, np.float32), i_today_improve=np.asarray(i_today_imp, np.float32),
        i_n=np.asarray(i_n, np.int64),
        c_target=np.concatenate(c_t), c_position=np.concatenate(c_p), c_shape=np.concatenate(c_s),
        c_left=np.concatenate(c_l), c_right=np.concatenate(c_r), c_x=np.concatenate(c_x).astype(np.float32),
        c_gain=np.concatenate(c_gain),
        meta=np.array(json.dumps({"log": header["log"], "group": header["group"], "seed": header["seed"],
                                  "features": FEATURES, "detail_features": details.DETAIL_FEATURES})))
    os.replace(tmp, out)
    return name, len(xs), int(cand_off[-1])


# ------------------------------------------------------------------------------------------------ loading
class Run:
    """The samples of one run (arrays of its .npz)."""

    def __init__(self, path):
        z = np.load(path)
        for k in z.files:
            setattr(self, k, z[k])
        self.meta = json.loads(str(z["meta"]))
        self.name = os.path.basename(path)[:-4]
        self.n_samples = len(self.i_source)


def load(dataset: str, features: str = FEATURES, logs=None):
    """Every run of a detail dataset (GNN/data/<dataset>/samples_<features>/*.npz)."""
    folder = os.path.join(HERE, "data", dataset, f"samples_{features}")
    if not os.path.isdir(folder):
        sys.exit(f"{folder} does not exist: run python GNN/dataset_details.py --dataset {dataset} first")
    runs = []
    for f in sorted(os.listdir(folder)):
        if f.endswith(".npz") and not f.endswith(".part.npz"):
            run = Run(os.path.join(folder, f))
            if run.n_samples and (logs is None or run.meta["log"] in logs):
                runs.append(run)
    return runs


def batch(items):
    """A batch of samples, items = [(run, sample index)]: the trees (as GNN/dataset.batch, tree nodes only) and the
    candidates: c_src / c_tgt / c_left / c_right as indexes into the batch's nodes (-1: no neighbour), c_graph (the
    sample), c_off (each sample's candidates), c_x, c_gain."""
    xs, t_graph, globs = [], [], []
    p2c_src, p2c_dst, nx_src, nx_dst = [], [], [], []
    c_src, c_tgt, c_l, c_r, c_graph, c_x, c_gain = [], [], [], [], [], [], []
    c_off = [0]
    t_off = 0
    for b, (run, s) in enumerate(items):
        lo, hi = run.node_off[s], run.node_off[s + 1]
        n = hi - lo
        xs.append(run.x[lo:hi])
        t_graph.append(np.full(n, b, np.int64))
        globs.append(run.glob[s])
        par = run.parent[lo:hi]
        child = np.nonzero(par >= 0)[0]
        p2c_src.append(par[child] + t_off)
        p2c_dst.append(child + t_off)
        nxt = run.next_sibling[lo:hi]
        has = np.nonzero(nxt >= 0)[0]
        nx_src.append(has + t_off)
        nx_dst.append(nxt[has] + t_off)
        clo, chi = run.cand_off[s], run.cand_off[s + 1]
        k = chi - clo
        c_src.append(np.full(k, run.i_source[s] + t_off, np.int64))
        c_tgt.append(run.c_target[clo:chi] + t_off)
        left, right = run.c_left[clo:chi], run.c_right[clo:chi]
        c_l.append(np.where(left >= 0, left + t_off, -1))
        c_r.append(np.where(right >= 0, right + t_off, -1))
        c_graph.append(np.full(k, b, np.int64))
        c_x.append(run.c_x[clo:chi])
        c_gain.append(run.c_gain[clo:chi])
        c_off.append(c_off[-1] + k)
        t_off += n
    cat = np.concatenate
    empty = np.zeros(0, np.int64)
    return {"x": cat(xs).astype(np.float32), "t_graph": cat(t_graph), "glob": np.stack(globs).astype(np.float32),
            "n_graphs": len(items), "p2c_src": cat(p2c_src), "p2c_dst": cat(p2c_dst), "next_src": cat(nx_src),
            "next_dst": cat(nx_dst),
            "ax": np.zeros((0, 1), np.float32), "a_graph": empty, "leaf_src": empty, "leaf_dst": empty,
            "act_src": empty, "act_dst": empty, "edge_x": np.zeros((0, 5), np.float32),
            "c_src": cat(c_src), "c_tgt": cat(c_tgt), "c_left": cat(c_l), "c_right": cat(c_r),
            "c_graph": cat(c_graph), "c_x": cat(c_x).astype(np.float32), "c_gain": cat(c_gain).astype(np.float32),
            "c_off": np.asarray(c_off, np.int64)}


# ------------------------------------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description="Detail recordings to GNN v2b training samples.")
    ap.add_argument("--dataset", default="v2b")
    ap.add_argument("--workers", type=int, default=0, help="processes (default: all cores)")
    args = ap.parse_args()
    src = os.path.join(HERE, "data", args.dataset, "details")
    out_dir = os.path.join(HERE, "data", args.dataset, f"samples_{FEATURES}")
    os.makedirs(out_dir, exist_ok=True)
    tasks = []
    for f in sorted(os.listdir(src)):
        if f.endswith(".jsonl.gz"):
            out = os.path.join(out_dir, f[:-len(".jsonl.gz")] + ".npz")
            if not os.path.exists(out):
                tasks.append({"path": os.path.join(src, f), "out": out})
    workers = args.workers or os.cpu_count() or 1
    print(f"{len(tasks)} runs to build with {workers} processes -> {out_dir}", flush=True)
    t0, n_s, n_c = time.time(), 0, 0
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for i, (name, s, c) in enumerate(pool.map(build_run, tasks, chunksize=1), 1):
            n_s += s
            n_c += c
            if i % 25 == 0 or i == len(tasks):
                print(f"[{time.strftime('%H:%M:%S')}] {i}/{len(tasks)} runs, {n_s:,} samples, {n_c:,} candidates, "
                      f"{time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
