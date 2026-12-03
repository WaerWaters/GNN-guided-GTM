"""Offline metrics of an action scorer on labelled samples (GNN/dataset.py), shared by training (early stopping) and
GNN/eval_offline.py. A scorer gives one score per labelled action; higher = more likely to improve.

On densely labelled trees (every allowed action tried):
    top1        the chance that the top-scored action improves the tree (an action's improve chance = the share of
                its tries that improved by more than 0.05)
    random      the same for a uniformly random action (the mean over the tree's actions)
    gtm         the same for GTM's random choice: a uniformly random type, then a uniformly random action of it
    lift        top1 / random, over all trees of a kind (the gate: at least 2)
    sampled     the improve chance of an action sampled as the GNN chooser will: (1 - eps) softmax(score / tau)
                + eps uniform
    ndcg5       NDCG@5 of the ranking, relevance = max(gain, 0)
    spearman    rank correlation of score and gain
    best_found  the share of trees with an improving action whose top-scored action improves
On trajectory samples (the actions GTM took): auc of the score for "improved the parent by more than 0.05".
"""
import numpy as np

from src.gnn.graph import SLOTS

TYPE_OF_SLOT = np.array([["operator_swap", "subtree_removal", "leaf_addition", "loop_addition"].index(k)
                         for k, _ in SLOTS])
KINDS = ["best_parent", "crossover_child", "dense_best", "dense_middle", "dense_worst"]


def _ranks(a):
    order = np.argsort(a, kind="stable")
    r = np.empty(len(a))
    r[order] = np.arange(len(a))
    # average ties
    _, inv, cnt = np.unique(a, return_inverse=True, return_counts=True)
    sums = np.zeros(len(cnt))
    np.add.at(sums, inv, r)
    return sums[inv] / cnt[inv]


def auc(scores, labels):
    labels = np.asarray(labels, bool)
    pos, neg = labels.sum(), (~labels).sum()
    if pos == 0 or neg == 0:
        return float("nan")
    r = _ranks(np.asarray(scores, float))
    return float((r[labels].sum() - pos * (pos - 1) / 2) / (pos * neg))


def softmax(z):
    z = z - z.max()
    e = np.exp(z)
    return e / e.sum()


def tree_metrics(score, gain, improve, slot, tau=1.0, eps=0.2):
    """Metrics of one densely labelled tree (arrays over its actions)."""
    n = len(score)
    top = np.flatnonzero(score == score.max())
    top1 = float(improve[top].mean())
    rand = float(improve.mean())
    types = TYPE_OF_SLOT[slot]
    gtm = float(np.mean([improve[types == t].mean() for t in np.unique(types)]))
    p = (1 - eps) * softmax(score / tau) + eps / n
    sampled = float(p @ improve)
    rel = np.maximum(gain, 0)
    k = min(5, n)
    disc = 1 / np.log2(np.arange(2, k + 2))
    dcg = (rel[np.argsort(-score, kind="stable")[:k]] * disc).sum()
    idcg = (np.sort(rel)[::-1][:k] * disc).sum()
    ndcg = float(dcg / idcg) if idcg > 0 else float("nan")
    sp = float(np.corrcoef(_ranks(score), _ranks(gain))[0, 1]) if n > 2 and gain.std() > 0 and score.std() > 0 \
        else float("nan")
    any_improving = bool((improve > 0.5).any())
    return {"top1": top1, "random": rand, "gtm": gtm, "sampled": sampled, "ndcg5": ndcg, "spearman": sp,
            "any_improving": any_improving, "found": float(improve[top].mean() > 0.5) if any_improving else np.nan}


def summarize(per_tree, kinds):
    """Means per kind of dense tree ("dense_all" = all of them)."""
    out = {}
    groups = {"dense_all": [i for i, k in enumerate(kinds) if k >= 2]}
    for k in (2, 3, 4):
        groups[KINDS[k]] = [i for i, kk in enumerate(kinds) if kk == k]
    for name, idx in groups.items():
        if not idx:
            continue
        rows = [per_tree[i] for i in idx]
        m = {key: float(np.nanmean([r[key] for r in rows])) for key in ("top1", "random", "gtm", "sampled", "ndcg5",
                                                                       "spearman", "found")}
        m["trees"] = len(rows)
        m["lift"] = m["top1"] / m["random"] if m["random"] > 0 else float("nan")
        m["lift_gtm"] = m["top1"] / m["gtm"] if m["gtm"] > 0 else float("nan")
        m["lift_sampled"] = m["sampled"] / m["random"] if m["random"] > 0 else float("nan")
        out[name] = m
    return out


def evaluate(samples, tau=1.0, eps=0.2):
    """samples: [(sample kind, scores, gains, improve shares, slots)] -> metrics per kind of dense tree, and the AUC
    on the trajectory samples (per kind and together)."""
    per_tree, kinds = [], []
    traj = {0: ([], []), 1: ([], [])}
    for kind, score, gain, improve, slot in samples:
        if kind >= 2:
            per_tree.append(tree_metrics(score, gain, improve, slot, tau, eps))
            kinds.append(kind)
        else:
            traj[kind][0].append(score)
            traj[kind][1].append(improve > 0.5)
    out = summarize(per_tree, kinds)
    for k, (s, y) in traj.items():
        if s:
            out[f"auc_{KINDS[k]}"] = auc(np.concatenate(s), np.concatenate(y))
    if traj[0][0] and traj[1][0]:
        out["auc_trajectory"] = auc(np.concatenate(traj[0][0] + traj[1][0]), np.concatenate(traj[0][1] + traj[1][1]))
    return out
