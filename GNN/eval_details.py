"""GNN v2b: the offline evaluation of a detail model on the validation logs' recorded moves and removals, against
the baselines, and its gate.

Scorers (each gives every labelled candidate a score; train_details.metrics turns scores into metrics):
    the models      --models (GNN/models/<name>, GNN/model.DetailGNN)
    uniform         every candidate the same score: a uniformly random detail (the control gnn_v2b_uniform)
    boosting        gradient boosting on the candidates' DETAIL_FEATURES alone (no message passing), trained to
                    predict the gain on the training data
and two references without a score: today's random details (the recorded tries) and the best candidate.
The gate: a detail drawn as GTM draws it (detail_tau 0.1, detail_eps 0.1) improves the tree more often than today's
random details and a uniformly random detail (for all mutations and for those of a best parent), and the model's
top-scored detail improves more often than boosting's.

Writes GNN/models/<first model>/offline_details.md and offline_details.json (with --tag T:
offline_details_T.md / .json).

Usage (from the repository root):
    python GNN/eval_details.py --models v2b --train v2b --val v2b_val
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

import dataset_details as D  # noqa: E402
from model import DetailGNN  # noqa: E402
from train_details import GAIN_CLIP, metrics, score_samples, subsets  # noqa: E402

COLUMNS = [("top1", "Top-1 improves"), ("sampled", "Sampled improves"), ("uniform", "Uniform improves"),
           ("today", "Today improves"), ("best", "Best improves"), ("top1_gain", "Top-1 gain"),
           ("sampled_gain", "Sampled gain"), ("uniform_gain", "Uniform gain"), ("found", "Found"),
           ("ndcg5", "NDCG@5")]


def load_model(name):
    folder = os.path.join(HERE, "models", name)
    with open(os.path.join(folder, "config.json")) as fh:
        config = json.load(fh)
    model = DetailGNN(config["model"]["hidden"], config["model"]["layers"])
    model.load_state_dict(torch.load(os.path.join(folder, "model.pt"), weights_only=True))
    model.eval()
    return model, config


def fit_boosting(train_runs, max_candidates, seed):
    from sklearn.ensemble import HistGradientBoostingRegressor
    rng = np.random.default_rng(seed)
    X = np.concatenate([r.c_x for r in train_runs])
    y = np.clip(np.concatenate([r.c_gain for r in train_runs]), -GAIN_CLIP, GAIN_CLIP)
    if len(y) > max_candidates:
        pick = rng.choice(len(y), max_candidates, replace=False)
        X, y = X[pick], y[pick]
    reg = HistGradientBoostingRegressor(max_iter=300, learning_rate=0.05, max_leaf_nodes=31, random_state=seed)
    reg.fit(X, y)
    return reg, len(y)


def main():
    ap = argparse.ArgumentParser(description="Offline evaluation of GNN v2b's detail model.")
    ap.add_argument("--models", nargs="+", default=["v2b"])
    ap.add_argument("--train", nargs="+", default=["v2b"], help="training datasets (for the boosting baseline)")
    ap.add_argument("--val", nargs="+", default=["v2b_val"])
    ap.add_argument("--tau", type=float, default=0.1, help="detail_tau of the 'sampled' column (as in GTM)")
    ap.add_argument("--eps", type=float, default=0.1, help="detail_eps of the 'sampled' column (as in GTM)")
    ap.add_argument("--boosting-candidates", type=int, default=400000)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--tag", default="", help="writes offline_details_<tag>.md / .json (several validation sets)")
    args = ap.parse_args()
    t0 = time.time()
    random.seed(args.seed)
    val_runs = [r for d in args.val for r in D.load(d)]
    items = [(r, s) for r in val_runs for s in range(r.n_samples)]
    scored = {}
    for name in args.models:
        model, _ = load_model(name)
        scored[name] = score_samples(model, items)
    base = scored[args.models[0]]
    scored["uniform"] = [(np.zeros(len(g)), g, *rest) for _, g, *rest in base]
    train_runs = [r for d in args.train for r in D.load(d)]
    reg, n_fit = fit_boosting(train_runs, args.boosting_candidates, args.seed)
    off = 0
    boost = []
    for (run, s), (_, g, *rest) in zip(items, base):
        lo, hi = run.cand_off[s], run.cand_off[s + 1]
        boost.append((reg.predict(run.c_x[lo:hi]), g, *rest))
    scored["boosting"] = boost
    results = {name: {k: metrics(v, args.tau, args.eps) for k, v in subsets(sc).items()}
               for name, sc in scored.items()}

    first = args.models[0]
    r = results[first]
    checks = {
        "sampled beats today (all)": r["all"]["sampled"] > r["all"]["today"],
        "sampled beats uniform (all)": r["all"]["sampled"] > r["all"]["uniform"],
        "sampled beats today (best parent)": r["best parent"]["sampled"] > r["best parent"]["today"],
        "top-1 beats boosting (all)": r["all"]["top1"] > results["boosting"]["all"]["top1"],
    }
    lines = [f"# Offline evaluation of {first} (GNN v2b's details)", "",
             f"Validation logs: {', '.join(sorted({r.meta['log'] for r in val_runs}))} ({len(val_runs)} runs, "
             f"{len(items):,} moves and removals GNN v1 chose). Training data: {', '.join(args.train)}. A detail "
             "improves the tree when the child's objective on L_f is more than 0.05 above the reference (the tree's, "
             "or for a crossover child its best parent's). Top-1 = the top-scored candidate; sampled = drawn as GTM "
             f"draws it (detail_tau {args.tau}, detail_eps {args.eps}); uniform = a uniformly random candidate; today = "
             "today's random details; best = some candidate improves; gains in objective points (clipped to +-10); "
             "found = of the mutations with an improving candidate, the share whose top-scored one improves.", ""]
    for subset in ["all", "best parent", "crossover child", "move", "removal"]:
        n = results[first][subset]["samples"]
        lines += [f"## {subset} ({n:,} mutations)", "",
                  "| Scorer | " + " | ".join(h for _, h in COLUMNS) + " |", "|---|" + "---|" * len(COLUMNS)]
        for name in list(args.models) + ["boosting", "uniform"]:
            m = results[name][subset]
            cells = []
            for k, _ in COLUMNS:
                v = m[k]
                if k in ("top1_gain", "sampled_gain", "uniform_gain"):
                    cells.append(f"{v:+.3f}")
                elif k == "ndcg5":
                    cells.append(f"{v:.3f}")
                else:
                    cells.append(f"{100 * v:.2f} %")
            lines.append(f"| {name} | " + " | ".join(cells) + " |")
        lines.append("")
    lines += ["## Gate", ""] + [f"- {k}: {'yes' if v else 'NO'}" for k, v in checks.items()]
    lines += ["", f"-> {'PASS' if all(checks.values()) else 'FAIL'}", "",
              f"(boosting fitted on {n_fit:,} candidates; {time.time() - t0:.0f} s)"]
    out = os.path.join(HERE, "models", first)
    suffix = f"_{args.tag}" if args.tag else ""
    with open(os.path.join(out, f"offline_details{suffix}.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(os.path.join(out, f"offline_details{suffix}.json"), "w") as fh:
        json.dump({"results": results, "gate": checks}, fh, indent=1)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
