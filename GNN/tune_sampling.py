"""Phase 4: the GNN chooser's temperature tau and uniform share eps, chosen offline on the validation logs' densely
labelled trees (every allowed action tried), with the exported model (NumPy, as inside GTM).

The chooser draws p(a) = (1 - eps) softmax(s(a) / tau) + eps / |A|. Within a generation GTM mutates the best parent
about a dozen times (and GTM rejects a child that is already in the population), so a good (tau, eps) makes one draw
likely to improve the tree and k draws find several different improving actions. Per tree, with y(a) the action's
improve chance (the share of its tries that improved the tree by more than 0.05):
    one draw       sum_a p(a) y(a)
    distinct       expected number of different actions in k draws: sum_a 1 - (1 - p(a))^k
    improving      expected number of different improving actions in k draws: sum_a y(a) (1 - (1 - p(a))^k)
    any            the chance that at least one of k draws improves the tree, 1 - (1 - one draw)^k (as if every draw
                   were new; repeated deterministic actions give duplicates, which 'improving' accounts for)
Uniform choice (eps = 1) and the top action alone are the reference points. Means over the trees of each kind
(best, middle, worst) and per validation log.

Writes GNN/models/<model>/sampling.md and sampling.csv.

Usage (from the repository root):
    python GNN/tune_sampling.py --model v1_tree --val v1_val
"""
import argparse
import csv
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)

import dataset as D  # noqa: E402
from src.gnn.infer import GNNModel  # noqa: E402

KIND_NAMES = {2: "best", 3: "middle", 4: "worst"}


def dense_scores(model, runs, batch_size=128):
    """[(kind, log, scores, improve shares)] of every densely labelled tree."""
    items = [(r, int(s)) for r in runs for s in np.flatnonzero(r.s_kind >= 2)]
    out = []
    for i in range(0, len(items), batch_size):
        chunk = items[i:i + batch_size]
        b = D.batch(chunk, model.use_activities)
        logits, _ = model.forward_batch(b)
        z = logits[b["l_node"], b["l_slot"]]
        for j, (run, s) in enumerate(chunk):
            m = b["l_graph"] == j
            out.append((int(run.s_kind[s]), run.meta["log"], z[m], b["l_improve"][m]))
    return out


def policy(scores, tau, eps):
    n = len(scores)
    if eps >= 1:
        return np.full(n, 1.0 / n)
    if tau == 0:   # the top action(s) only
        top = (scores == scores.max()).astype(float)
        soft = top / top.sum()
    else:
        z = (scores - scores.max()) / tau
        e = np.exp(z)
        soft = e / e.sum()
    return (1 - eps) * soft + eps / n


def metrics(trees, tau, eps, k):
    rows = []
    for kind, log, s, y in trees:
        p = policy(s, tau, eps)
        hit = 1 - (1 - p) ** k
        q = float(p @ y)
        rows.append((kind, log, q, float(hit.sum()), float((y * hit).sum()), 1 - (1 - q) ** k))
    return rows


def main():
    ap = argparse.ArgumentParser(description="Choosing the GNN chooser's tau and eps on the validation logs.")
    ap.add_argument("--model", default="v1_tree")
    ap.add_argument("--val", nargs="+", default=["v1_val"])
    ap.add_argument("--k", type=int, default=12, help="draws per tree (the best parent's mutations per generation)")
    ap.add_argument("--taus", nargs="+", type=float, default=[0.05, 0.1, 0.2, 0.3, 0.5, 1.0])
    ap.add_argument("--epss", nargs="+", type=float, default=[0.0, 0.1, 0.2, 0.3])
    args = ap.parse_args()
    model = GNNModel.load(os.path.join(HERE, "models", args.model, "weights.npz"))
    runs = [r for d in args.val for r in D.load(d)]
    trees = dense_scores(model, runs)
    settings = [("uniform", None, 1.0), ("top action", 0.0, 0.0)] + [
        (f"tau {t:g}, eps {e:g}", t, e) for t in args.taus for e in args.epss]
    table = []
    for label, tau, eps in settings:
        rows = metrics(trees, tau if tau is not None else 1.0, eps, args.k)
        rec = {"setting": label, "tau": "" if tau is None else tau, "eps": eps}
        for kind, name in KIND_NAMES.items():
            sel = [r for r in rows if r[0] == kind]
            if sel:
                rec[f"{name}_one_draw"] = float(np.mean([r[2] for r in sel]))
                rec[f"{name}_distinct"] = float(np.mean([r[3] for r in sel]))
                rec[f"{name}_improving"] = float(np.mean([r[4] for r in sel]))
                rec[f"{name}_any"] = float(np.mean([r[5] for r in sel]))
        table.append(rec)
    out = os.path.join(HERE, "models", args.model, "sampling")
    with open(out + ".csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(table[0]))
        w.writeheader()
        w.writerows(table)
    best = max((r for r in table if r["setting"] not in ("uniform", "top action")),
               key=lambda r: (round(r["best_improving"], 3), r["best_one_draw"]))
    n_trees = {name: sum(1 for t in trees if t[0] == kind) for kind, name in KIND_NAMES.items()}
    lines = [f"# Sampling settings of the GNN chooser ({args.model})", "",
             f"Validation logs' densely labelled trees ({n_trees}). One draw = the chance that one sampled action "
             f"improves the tree; distinct / improving = the expected number of different actions / different "
             f"improving actions in {args.k} draws.", "",
             "| Setting | Best: one draw | Best: any | Best: distinct | Best: improving | Middle: one draw | "
             "Middle: improving | Worst: one draw | Worst: improving |", "|---|---|---|---|---|---|---|---|---|"]
    for r in table:
        lines.append(f"| {r['setting']} | {100 * r['best_one_draw']:.2f} % | {100 * r['best_any']:.1f} % | "
                     f"{r['best_distinct']:.1f} | "
                     f"{r['best_improving']:.3f} | {100 * r['middle_one_draw']:.2f} % | {r['middle_improving']:.3f} | "
                     f"{100 * r['worst_one_draw']:.2f} % | {r['worst_improving']:.3f} |")
    lines += ["", f"Most different improving actions on the best trees: {best['setting']} "
              f"({best['best_improving']:.3f}, one draw {100 * best['best_one_draw']:.2f} %; uniform "
              f"{table[0]['best_improving']:.3f} / {100 * table[0]['best_one_draw']:.2f} %; top action "
              f"{table[1]['best_improving']:.3f} / {100 * table[1]['best_one_draw']:.2f} %)."]
    with open(out + ".md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
