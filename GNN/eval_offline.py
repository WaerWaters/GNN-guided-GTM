"""Phase 3: the offline evaluation of trained GNNs on the validation logs, against the baselines, and the offline gate.

Scorers (each gives every labelled action a score; GNN/metrics.py turns scores into metrics):
    gnn models      the models named with --models (GNN/models/<name>; e.g. v1 and the tree-only ablation v1_tree)
    random          a uniformly random allowed action (the 'random' column of every row)
    gtm_random      GTM's own random choice: a random type, then a random action of it (the 'gtm' column)
    type_prior      the type that improved most often in the training data, at a random node
    boosting        gradient boosting on per-action features without message passing: the node's and its parent's
                    features, the leaf's activity features, the tree's global features and the action's slot
The gate (the plan): on the validation logs' densely labelled trees the GNN's top-scored action improves the tree at
least twice as often as a uniformly random action, and the GNN beats every baseline. It is reported for all dense
trees and for the populations' best trees alone (the trees GTM mutates most).

Writes GNN/models/<first model>/offline.md and offline.json (offline_<tag>.* with --tag).

Usage (from the repository root):
    python GNN/eval_offline.py --models v1_tree --train v1 --val v1_val
(phase 3 ran it with --models v1 v1_tree; GNN v1 is v1_tree, the tree-only model)
"""
import argparse
import json
import os
import random
import sys
import time

import numpy as np
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)

import dataset as D  # noqa: E402
import metrics as M  # noqa: E402
from model import GNN  # noqa: E402
from train import score_samples, validation_items  # noqa: E402
from src.gnn.graph import N_SLOTS  # noqa: E402

TYPES = ["operator_swap", "subtree_removal", "leaf_addition", "loop_addition"]


def load_model(name):
    folder = os.path.join(HERE, "models", name)
    with open(os.path.join(folder, "config.json")) as fh:
        config = json.load(fh)
    model = GNN(**config["model"])
    model.load_state_dict(torch.load(os.path.join(folder, "model.pt"), weights_only=True))
    model.eval()
    return model, config


def action_features(run, s):
    """Per labelled action of sample s: [node x, parent x, glob, slot one-hot, leaf activity features]."""
    lo = run.node_off[s]
    llo, lhi = run.lab_off[s], run.lab_off[s + 1]
    nodes = run.lab_node[llo:lhi] + lo
    par = run.parent[nodes]
    parent_x = np.where((par >= 0)[:, None], run.x[np.maximum(par, 0) + lo], 0.0)
    act = run.activity[nodes]
    act_x = np.where((act >= 0)[:, None], run.act_x[np.maximum(act, 0)], 0.0)
    slot = np.eye(N_SLOTS, dtype=np.float32)[run.lab_slot[llo:lhi]]
    glob = np.repeat(run.glob[s][None, :], lhi - llo, 0)
    return np.hstack([run.x[nodes], parent_x, glob, slot, act_x]).astype(np.float32)


def fit_boosting(train_runs, max_samples, seed):
    from sklearn.ensemble import HistGradientBoostingClassifier
    rng = random.Random(seed)
    items = [(r, int(s)) for r in train_runs for s in range(r.n_samples)]
    # every run equally: up to max_samples / runs samples each, dense trees first
    per_run = max(1, max_samples // max(len(train_runs), 1))
    chosen = []
    for r in train_runs:
        dense = list(np.flatnonzero(r.s_kind >= 2))
        traj = list(np.flatnonzero(r.s_kind < 2))
        rng.shuffle(traj)
        chosen += [(r, int(s)) for s in (dense + traj)[:per_run]]
    X, y, w = [], [], []
    for r, s in chosen:
        f = action_features(r, s)
        X.append(f)
        llo, lhi = r.lab_off[s], r.lab_off[s + 1]
        y.append(r.lab_improve[llo:lhi] > 0.5)
        w.append(np.full(lhi - llo, 1.0 / (lhi - llo)))
    X, y, w = np.vstack(X), np.concatenate(y), np.concatenate(w)
    clf = HistGradientBoostingClassifier(max_iter=300, learning_rate=0.05, max_leaf_nodes=31, random_state=seed)
    clf.fit(X, y, sample_weight=w * len(w) / w.sum())
    return clf, len(items), len(X)


def type_prior(train_runs):
    """Improve share per mutation type over the training data's densely labelled trees (each run equally)."""
    per_run = []
    for r in train_runs:
        m = np.isin(np.repeat(np.arange(r.n_samples), np.diff(r.lab_off)), np.flatnonzero(r.s_kind >= 2))
        if not m.any():
            continue
        types = M.TYPE_OF_SLOT[r.lab_slot[m]]
        per_run.append([r.lab_improve[m][types == t].mean() if (types == t).any() else np.nan for t in range(4)])
    return np.nanmean(np.array(per_run), 0)


def labelled(items):
    """[(kind, gains, improve shares, slots)] of the items, without scores."""
    out = []
    for r, s in items:
        llo, lhi = r.lab_off[s], r.lab_off[s + 1]
        out.append((int(r.s_kind[s]), r.lab_gain[llo:lhi], r.lab_improve[llo:lhi], r.lab_slot[llo:lhi]))
    return out


def calibration(scored):
    """Expected calibration error of sigmoid(score) for the improve share, on the dense trees' actions."""
    z = np.concatenate([s[1] for s in scored if s[0] >= 2])
    y = np.concatenate([s[3] for s in scored if s[0] >= 2])
    p = 1 / (1 + np.exp(-z))
    bins = np.minimum((p * 10).astype(int), 9)
    ece = sum(abs(p[bins == b].mean() - y[bins == b].mean()) * (bins == b).mean() for b in range(10)
              if (bins == b).any())
    return float(ece), float(p.mean()), float(y.mean())


def main():
    ap = argparse.ArgumentParser(description="Offline evaluation of GNN mutation choosers and the gate.")
    ap.add_argument("--models", nargs="+", default=["v1_tree"])
    ap.add_argument("--train", nargs="+", default=["v1"], help="training datasets (for the baselines)")
    ap.add_argument("--val", nargs="+", default=["v1_val"])
    ap.add_argument("--graphs", default="f1", help="the datasets' graphs_<name> folder (GNN/dataset.py --graphs)")
    ap.add_argument("--tag", default="", help="writes offline_<tag>.md/.json instead of offline.md/.json")
    ap.add_argument("--boosting-samples", type=int, default=60000, help="training samples for gradient boosting")
    ap.add_argument("--tau", type=float, default=1.0, help="temperature of the sampled-action metric")
    ap.add_argument("--eps", type=float, default=0.2, help="share of uniform choices in the sampled-action metric")
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    t0 = time.time()
    torch.set_num_threads(min(16, os.cpu_count() or 1))
    train_runs = [r for d in args.train for r in D.load(d, args.graphs)]
    val_runs = [r for d in args.val for r in D.load(d, args.graphs)]
    items = validation_items(val_runs, 10 ** 9, args.seed)
    base = labelled(items)
    results, notes = {}, {}

    for name in args.models:
        model, config = load_model(name)
        scored = score_samples(model, items, config["model"]["use_activities"])
        results[name] = M.evaluate(scored, args.tau, args.eps)
        notes[name] = {"parameters": config.get("parameters"), "best_epoch": config.get("best_epoch"),
                       "calibration": calibration(scored)}
        # per validation log (the main model only)
        if name == args.models[0]:
            per_log = {}
            for log in sorted({r.meta["log"] for r in val_runs}):
                idx = [i for i, (r, _) in enumerate(items) if r.meta["log"] == log]
                per_log[log] = M.evaluate([scored[i] for i in idx], args.tau, args.eps)
            results["_per_log"] = per_log

    prior = type_prior(train_runs)
    results["type_prior"] = M.evaluate([(k, prior[M.TYPE_OF_SLOT[sl]], g, y, sl) for k, g, y, sl in base],
                                       args.tau, args.eps)
    notes["type_prior"] = {"improve share per type": dict(zip(TYPES, np.round(prior, 4).tolist()))}

    clf, n_items, n_rows = fit_boosting(train_runs, args.boosting_samples, args.seed)
    scores = []
    for (r, s), (k, g, y, sl) in zip(items, base):
        p = clf.predict_proba(action_features(r, s))[:, 1]
        scores.append((k, np.log(np.clip(p, 1e-6, 1)) - np.log(np.clip(1 - p, 1e-6, 1)), g, y, sl))
    results["boosting"] = M.evaluate(scores, args.tau, args.eps)
    notes["boosting"] = {"training actions": n_rows}

    # the gate
    main_name = args.models[0]
    gate = {}
    for kind in ("dense_all", "dense_best"):
        g = results[main_name].get(kind)
        if not g:
            continue
        beats = {b: g["top1"] > results[b][kind]["top1"] for b in ["type_prior", "boosting"] + args.models[1:]
                 if kind in results[b]}
        gate[kind] = {"lift": g["lift"], "lift_ok": g["lift"] >= 2, "beats": beats,
                      "pass": g["lift"] >= 2 and all(beats.values())}

    out_dir = os.path.join(HERE, "models", main_name)
    stem = f"offline_{args.tag}" if args.tag else "offline"
    with open(os.path.join(out_dir, stem + ".json"), "w") as fh:
        json.dump({"results": results, "notes": notes, "gate": gate, "settings": vars(args)}, fh, indent=1)
    lines = [f"# Offline evaluation of {main_name}", "",
             f"Validation logs: {', '.join(sorted({r.meta['log'] for r in val_runs}))} ({len(val_runs)} runs). "
             f"Training data: {', '.join(args.train)} ({len(train_runs)} runs). An action's improve chance = the "
             f"share of its tries that improved the tree by more than 0.05. Top-1 = the improve chance of the "
             f"top-scored action; random = of a uniformly random action; GTM = of GTM's random choice (a random "
             f"type, then a random action); sampled = of an action drawn as the GNN chooser will (tau {args.tau}, "
             f"eps {args.eps}); lift = top-1 / random. Found = of the trees with an improving action, the share "
             f"where the top-scored action improves.", ""]
    for kind in ("dense_all", "dense_best", "dense_middle", "dense_worst"):
        lines += [f"## {kind.replace('dense_', '').replace('all', 'all densely labelled trees')}"
                  + (" trees" if kind != "dense_all" else ""), "",
                  "| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |",
                  "|---|---|---|---|---|---|---|---|---|---|"]
        for name in args.models + ["type_prior", "boosting"]:
            m = results[name].get(kind)
            if m:
                lines.append(f"| {name} | {m['trees']} | {100 * m['top1']:.2f} % | {100 * m['random']:.2f} % | "
                             f"{100 * m['gtm']:.2f} % | {100 * m['sampled']:.2f} % | {m['lift']:.2f} | "
                             f"{100 * m['found']:.1f} % | {m['ndcg5']:.3f} | {m['spearman']:.3f} |")
        lines.append("")
    lines += ["## Trajectory mutations (the actions GTM took): AUC of the score for beating the parent", "",
              "| Scorer | Best parent | Crossover child | Together |", "|---|---|---|---|"]
    for name in args.models + ["type_prior", "boosting"]:
        r = results[name]
        nan = float("nan")
        lines.append(f"| {name} | {r.get('auc_best_parent', nan):.3f} | {r.get('auc_crossover_child', nan):.3f} | "
                     f"{r.get('auc_trajectory', nan):.3f} |")
    lines += ["", f"## Per validation log ({main_name})", "",
              "| Log | Dense trees | Top-1 | Random | Lift | Best trees: top-1 | random | lift | AUC trajectory |",
              "|---|---|---|---|---|---|---|---|---|"]
    for log, r in results["_per_log"].items():
        a, b = r.get("dense_all", {}), r.get("dense_best", {})
        lines.append(f"| {log} | {a.get('trees', 0)} | {100 * a.get('top1', np.nan):.2f} % | "
                     f"{100 * a.get('random', np.nan):.2f} % | {a.get('lift', np.nan):.2f} | "
                     f"{100 * b.get('top1', np.nan):.2f} % | {100 * b.get('random', np.nan):.2f} % | "
                     f"{b.get('lift', np.nan):.2f} | {r.get('auc_trajectory', np.nan):.3f} |")
    ece, mean_p, mean_y = notes[main_name]["calibration"]
    lines += ["", f"Calibration of {main_name} (dense actions): expected calibration error {ece:.3f}; mean predicted "
              f"improve chance {mean_p:.3f}, observed {mean_y:.3f}. Type prior (improve share per type in the "
              f"training data's dense trees): {notes['type_prior']['improve share per type']}.", "",
              "## Gate", ""]
    for kind, g in gate.items():
        lines.append(f"- {kind.replace('dense_', '')} trees: lift {g['lift']:.2f} "
                     f"({'at least 2' if g['lift_ok'] else 'below 2'}); beats "
                     + ", ".join(f"{b} {'yes' if ok else 'NO'}" for b, ok in g["beats"].items())
                     + f" -> {'PASS' if g['pass'] else 'FAIL'}")
    lines.append(f"\n({time.time() - t0:.0f} s)")
    with open(os.path.join(out_dir, stem + ".md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
