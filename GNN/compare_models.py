"""Compares trained GNNs over several training seeds, on the validation logs (no baselines; see eval_offline.py for
those). Models are grouped by name without a trailing _s<seed> (v1, v1_s1 and v1_s2 are the group v1).

Per model: the offline metrics of GNN/metrics.py (top-1, lift, NDCG@5 on the dense trees; AUC on the trajectory
mutations). Per group: mean and standard deviation over its seeds. For two groups (the first two, or --pair A B):
the difference in top-1 improve chance per validation tree (each group's seeds averaged), with a 95 % bootstrap
interval that resamples validation runs (the trees of one run are not independent).

Writes GNN/models/compare_<tag>.md and .json.

Usage (from the repository root):
    python GNN/compare_models.py --models v1 v1_s1 v1_s2 v1_tree v1_tree_s1 v1_tree_s2 --val v1_val --tag seeds
(the phase 3 comparison, GNN/models/compare_seeds.md; of its models only v1_tree is kept, the others are in the git
history before the tag gnn-v1)
"""
import argparse
import json
import os
import re
import sys
from collections import defaultdict

import numpy as np
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)

import dataset as D  # noqa: E402
import metrics as M  # noqa: E402
from eval_offline import load_model  # noqa: E402
from train import score_samples, validation_items  # noqa: E402

KEYS = [("dense_all", "top1"), ("dense_all", "lift"), ("dense_all", "ndcg5"), ("dense_best", "top1"),
        ("dense_best", "lift"), ("dense_best", "ndcg5"), ("dense_middle", "lift"), ("dense_worst", "lift"),
        (None, "auc_trajectory")]


def group_of(name):
    return re.sub(r"_s\d+$", "", name)


def value(m, kind, key):
    return m.get(key, float("nan")) if kind is None else m.get(kind, {}).get(key, float("nan"))


def main():
    ap = argparse.ArgumentParser(description="GNNs over training seeds, on the validation logs.")
    ap.add_argument("--models", nargs="+", required=True)
    ap.add_argument("--val", nargs="+", default=["v1_val"])
    ap.add_argument("--graphs", default="f1", help="the datasets' graphs_<name> folder (GNN/dataset.py --graphs)")
    ap.add_argument("--pair", nargs=2, default=None, help="the two groups to compare tree by tree")
    ap.add_argument("--tag", default="seeds")
    ap.add_argument("--bootstrap", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    torch.set_num_threads(min(16, os.cpu_count() or 1))
    val_runs = [r for d in args.val for r in D.load(d, args.graphs)]
    items = validation_items(val_runs, 10 ** 9, args.seed)
    dense_idx = [i for i, (r, s) in enumerate(items) if r.s_kind[s] >= 2]
    run_of = np.array([id(items[i][0]) for i in dense_idx])
    kind_of = np.array([int(items[i][0].s_kind[items[i][1]]) for i in dense_idx])

    per_model, top1 = {}, {}
    for name in args.models:
        model, config = load_model(name)
        scored = score_samples(model, items, config["model"]["use_activities"])
        per_model[name] = {"metrics": M.evaluate(scored), "best_epoch": config.get("best_epoch"),
                           "seed": config.get("settings", {}).get("seed"),
                           "use_activities": config["model"]["use_activities"]}
        top1[name] = np.array([M.tree_metrics(scored[i][1], scored[i][2], scored[i][3], scored[i][4])["top1"]
                               for i in dense_idx])
        m = per_model[name]["metrics"]
        print(f"{name}: " + ", ".join(f"{k + '.' if k else ''}{key} {value(m, k, key):.4f}" for k, key in KEYS),
              flush=True)

    groups = defaultdict(list)
    for name in args.models:
        groups[group_of(name)].append(name)
    lines = [f"# GNNs over training seeds ({args.tag})", "",
             f"Validation logs: {', '.join(sorted({r.meta['log'] for r in val_runs}))} ({len(val_runs)} runs, "
             f"{len(dense_idx):,} densely labelled trees). Top-1 = the improve chance of the top-scored action; "
             f"lift = top-1 / a uniformly random action's.", "",
             "| Model | Seed | Best epoch | All: top-1 | All: lift | All: NDCG@5 | Best: top-1 | Best: lift | "
             "Best: NDCG@5 | Middle: lift | Worst: lift | AUC trajectory |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for name in args.models:
        m = per_model[name]["metrics"]
        vals = [value(m, k, key) for k, key in KEYS]
        lines.append(f"| {name} | {per_model[name]['seed']} | {per_model[name]['best_epoch']} | "
                     f"{100 * vals[0]:.2f} % | {vals[1]:.2f} | {vals[2]:.3f} | {100 * vals[3]:.2f} % | {vals[4]:.2f} | "
                     f"{vals[5]:.3f} | {vals[6]:.2f} | {vals[7]:.2f} | {vals[8]:.3f} |")
    lines += ["", "Mean +- standard deviation over the seeds:", "",
              "| Group | Seeds | All: top-1 | All: lift | All: NDCG@5 | Best: top-1 | Best: lift | Best: NDCG@5 | "
              "AUC trajectory |", "|---|---|---|---|---|---|---|---|---|"]
    summary = {}
    for g, names in groups.items():
        arr = np.array([[value(per_model[n]["metrics"], k, key) for k, key in KEYS] for n in names])
        mean, sd = arr.mean(0), arr.std(0, ddof=1) if len(names) > 1 else np.zeros(arr.shape[1])
        summary[g] = {"models": names, "mean": dict(zip([f"{k}.{key}" for k, key in KEYS], mean.tolist())),
                      "sd": dict(zip([f"{k}.{key}" for k, key in KEYS], sd.tolist()))}

        def f(i, pct=False, d=2):
            return (f"{100 * mean[i]:.{d}f} +- {100 * sd[i]:.{d}f} %" if pct else f"{mean[i]:.{d}f} +- {sd[i]:.{d}f}")
        lines.append(f"| {g} | {len(names)} | {f(0, True)} | {f(1)} | {f(2, d=3)} | {f(3, True)} | {f(4)} | "
                     f"{f(5, d=3)} | {f(8, d=3)} |")

    pair = args.pair or list(groups)[:2]
    result = {}
    if len(pair) == 2 and all(p in groups for p in pair):
        a = np.mean([top1[n] for n in groups[pair[0]]], 0)
        b = np.mean([top1[n] for n in groups[pair[1]]], 0)
        rng = np.random.default_rng(args.seed)
        runs = np.unique(run_of)
        by_run = {r: np.flatnonzero(run_of == r) for r in runs}
        lines += ["", f"Tree by tree: top-1 of {pair[0]} minus {pair[1]} (each group's seeds averaged; 95 % interval "
                  f"from {args.bootstrap} bootstrap resamples of the {len(runs)} validation runs):", "",
                  "| Trees | Difference | 95 % interval | Trees where A is better / worse |", "|---|---|---|---|"]
        for label, mask in (("all", np.ones(len(a), bool)), ("best", kind_of == 2), ("middle", kind_of == 3),
                            ("worst", kind_of == 4)):
            diff = (a - b)[mask]
            idx_runs = [np.flatnonzero(mask[by_run[r]]) for r in runs]
            boots = []
            for _ in range(args.bootstrap):
                pick = rng.integers(0, len(runs), len(runs))
                sel = np.concatenate([(a - b)[by_run[runs[p]]][idx_runs[p]] for p in pick])
                if len(sel):
                    boots.append(sel.mean())
            lo, hi = np.percentile(boots, [2.5, 97.5])
            result[label] = {"diff": float(diff.mean()), "ci": [float(lo), float(hi)]}
            lines.append(f"| {label} | {100 * diff.mean():+.2f} points | [{100 * lo:+.2f}, {100 * hi:+.2f}] | "
                         f"{int((diff > 1e-9).sum())} / {int((diff < -1e-9).sum())} |")
    out = os.path.join(HERE, "models", f"compare_{args.tag}")
    with open(out + ".json", "w") as fh:
        json.dump({"per_model": per_model, "groups": summary, "pair": pair, "paired": result}, fh, indent=1)
    with open(out + ".md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
