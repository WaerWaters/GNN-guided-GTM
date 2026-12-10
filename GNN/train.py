"""Phase 3: training the GNN (GNN/model.py) on the samples of GNN/dataset.py, with early stopping on the validation
logs. Every run counts the same: a batch draws runs uniformly, then a sample of the run (a densely labelled tree with
probability --dense-share when the run has one, else a trajectory sample).

Losses, per sample averaged over its labelled actions, then over the batch:
    improve   binary cross-entropy of the improve logit against the share of the action's tries that improved by more
              than 0.05 (improving tries weighted --pos-weight times)
    gain      Huber loss of the expected gain (in units of 5 objective points; gains clipped to +-10 points)
    rank      on densely labelled trees: cross-entropy between softmax(logits) over the tree's actions and
              softmax(gain / --rank-temperature) (ListNet)
Early stopping: NDCG@5 on the validation logs' densely labelled trees (GNN/metrics.py), checked every epoch.

--init NAME (GNN v3d) starts from a trained model's weights (GNN/models/NAME/model.pt; the same --hidden, --layers and
--tree-only): fine-tuning. The start is judged on the validation data as epoch 0 and kept if no epoch beats it.

Writes GNN/models/<name>/: model.pt (the best epoch's weights), config.json (model, features, training settings),
history.csv (losses and validation metrics per epoch).

Usage (from the repository root; needs PyTorch, see GNN/requirements-train.txt):
    python GNN/train.py --train v1 --val v1_val --name v1
"""
import argparse
import csv
import json
import os
import random
import sys
import time

import numpy as np
import torch
import torch.nn.functional as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)

import dataset as D  # noqa: E402
import metrics as M  # noqa: E402
from model import GNN, n_parameters, to_torch  # noqa: E402
from src.gnn.graph import GLOBAL_FEATURES, SLOTS, TREE_FEATURES  # noqa: E402
from src.gnn.log_context import ACT_EDGE_FEATURES, ACT_FEATURES  # noqa: E402

GAIN_CLIP = 10.0


class Sampler:
    """Batches with every run equally likely; within a run a dense sample with probability dense_share."""

    def __init__(self, runs, dense_share, seed):
        self.runs = runs
        self.rng = random.Random(seed)
        self.dense = [np.flatnonzero(r.s_kind >= 2) for r in runs]
        self.traj = [np.flatnonzero(r.s_kind < 2) for r in runs]
        self.dense_share = dense_share

    def draw(self, n):
        items = []
        for _ in range(n):
            i = self.rng.randrange(len(self.runs))
            pool = self.dense[i] if len(self.dense[i]) and (not len(self.traj[i])
                                                             or self.rng.random() < self.dense_share) else self.traj[i]
            items.append((self.runs[i], int(pool[self.rng.randrange(len(pool))])))
        return items


def losses(model, b, args):
    logits, gains = model(b)
    z = logits[b["l_node"], b["l_slot"]]
    g = gains[b["l_node"], b["l_slot"]]
    y = b["l_improve"]
    target_gain = b["l_gain"].clamp(-GAIN_CLIP, GAIN_CLIP)
    n_graphs = b["n_graphs"]
    per_label_count = torch.zeros(n_graphs).index_add_(0, b["l_graph"], torch.ones(len(y)))
    w = 1.0 / per_label_count.clamp(min=1)[b["l_graph"]]          # every sample weighs the same
    bce = F.binary_cross_entropy_with_logits(z, y, reduction="none",
                                             pos_weight=torch.tensor(args.pos_weight))
    huber = F.smooth_l1_loss(g / 5, target_gain / 5, reduction="none", beta=1.0)
    loss_imp = (bce * w).sum() / n_graphs
    loss_gain = (huber * w).sum() / n_graphs
    # listwise loss on the densely labelled trees (labels of a sample are contiguous)
    rank_terms = []
    offsets = torch.cumsum(per_label_count, 0).long()
    starts = offsets - per_label_count.long()
    for s in torch.nonzero(b["s_kind"] >= 2).flatten().tolist():
        lo, hi = int(starts[s]), int(offsets[s])
        if hi - lo < 2:
            continue
        p_t = torch.softmax(target_gain[lo:hi] / args.rank_temperature, 0)
        rank_terms.append(-(p_t * torch.log_softmax(z[lo:hi], 0)).sum())
    loss_rank = torch.stack(rank_terms).mean() if rank_terms else torch.zeros(())
    total = loss_imp + args.gain_weight * loss_gain + args.rank_weight * loss_rank
    return total, {"improve": loss_imp.item(), "gain": loss_gain.item(), "rank": loss_rank.item()}


@torch.no_grad()
def score_samples(model, items, use_activities, batch_size=128):
    """[(sample kind, scores, gains, improve shares, slots)] for GNN/metrics.evaluate."""
    model.eval()
    out = []
    for i in range(0, len(items), batch_size):
        chunk = items[i:i + batch_size]
        b = D.batch(chunk, use_activities)
        logits, _ = model(to_torch(b))
        z = logits[torch.from_numpy(b["l_node"]), torch.from_numpy(b["l_slot"])].numpy()
        for j, (run, s) in enumerate(chunk):
            m = b["l_graph"] == j
            out.append((int(run.s_kind[s]), z[m], b["l_gain"][m], b["l_improve"][m], b["l_slot"][m]))
    model.train()
    return out


def validation_items(runs, max_trajectory, seed):
    rng = random.Random(seed)
    dense = [(r, int(s)) for r in runs for s in np.flatnonzero(r.s_kind >= 2)]
    traj = [(r, int(s)) for r in runs for s in np.flatnonzero(r.s_kind < 2)]
    if len(traj) > max_trajectory:
        traj = rng.sample(traj, max_trajectory)
    return dense + traj


def main():
    ap = argparse.ArgumentParser(description="Training the GNN on recorded mutations.")
    ap.add_argument("--train", nargs="+", default=["v1"], help="training datasets (GNN/data/<name>)")
    ap.add_argument("--val", nargs="+", default=["v1_val"], help="validation datasets")
    ap.add_argument("--graphs", default="f1", help="the datasets' graphs_<name> folder (GNN/dataset.py --graphs)")
    ap.add_argument("--name", default="v1", help="model name (GNN/models/<name>)")
    ap.add_argument("--hidden", type=int, default=48)
    ap.add_argument("--layers", type=int, default=4)
    ap.add_argument("--tree-only", action="store_true", help="no activity nodes (ablation)")
    ap.add_argument("--epochs", type=int, default=40)
    ap.add_argument("--steps", type=int, default=400, help="batches per epoch")
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--lr", type=float, default=2e-3)
    ap.add_argument("--weight-decay", type=float, default=1e-5)
    ap.add_argument("--dense-share", type=float, default=0.5)
    ap.add_argument("--pos-weight", type=float, default=5.0)
    ap.add_argument("--gain-weight", type=float, default=0.5)
    ap.add_argument("--rank-weight", type=float, default=1.0)
    ap.add_argument("--rank-temperature", type=float, default=0.5)
    ap.add_argument("--patience", type=int, default=8, help="epochs without a better validation NDCG@5")
    ap.add_argument("--val-trajectory", type=int, default=20000, help="trajectory samples for the validation AUC")
    ap.add_argument("--threads", type=int, default=0, help="PyTorch threads (default: the cores, at most 16)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--init", default=None, help="start from GNN/models/NAME/model.pt (fine-tuning; epoch 0 = the "
                                                 "start, kept if no epoch is better)")
    args = ap.parse_args()
    torch.manual_seed(args.seed)
    # small graphs: many threads mostly wait on each other (default: at most 16)
    torch.set_num_threads(args.threads or min(16, os.cpu_count() or 1))
    use_act = not args.tree_only
    train_runs = [r for d in args.train for r in D.load(d, args.graphs)]
    val_runs = [r for d in args.val for r in D.load(d, args.graphs)]
    train_logs = {r.meta["log"] for r in train_runs}
    overlap = train_logs & {r.meta["log"] for r in val_runs}
    if overlap:
        sys.exit(f"logs in both training and validation data: {sorted(overlap)}")
    print(f"training: {len(train_runs)} runs, {sum(r.n_samples for r in train_runs):,} samples; validation: "
          f"{len(val_runs)} runs, {sum(r.n_samples for r in val_runs):,} samples", flush=True)
    model = GNN(args.hidden, args.layers, use_act)
    print(f"model: {n_parameters(model):,} parameters, {torch.get_num_threads()} threads", flush=True)
    if args.init:
        model.load_state_dict(torch.load(os.path.join(HERE, "models", args.init, "model.pt"), weights_only=True))
        print(f"weights from {args.init}", flush=True)
    opt = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=args.weight_decay)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=args.epochs)
    sampler = Sampler(train_runs, args.dense_share, args.seed)
    val_items = validation_items(val_runs, args.val_trajectory, args.seed)
    out_dir = os.path.join(HERE, "models", args.name)
    os.makedirs(out_dir, exist_ok=True)
    config = {"model": model.config, "features": D.FEATURES, "tree_features": TREE_FEATURES,
              "act_features": ACT_FEATURES, "act_edge_features": ACT_EDGE_FEATURES,
              "global_features": GLOBAL_FEATURES, "slots": [list(s) for s in SLOTS], "train": args.train,
              "val": args.val, "settings": vars(args), "parameters": n_parameters(model),
              "train_logs": sorted(train_logs)}
    history, best, bad = [], -1.0, 0
    for epoch in range(0 if args.init else 1, args.epochs + 1):
        t0 = time.time()
        sums = {"loss": 0.0, "improve": 0.0, "gain": 0.0, "rank": 0.0}
        for _ in range(args.steps if epoch else 0):   # epoch 0: the start, judged as it is
            b = to_torch(D.batch(sampler.draw(args.batch), use_act))
            loss, parts = losses(model, b, args)
            opt.zero_grad()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0)
            opt.step()
            sums["loss"] += loss.item()
            for k, v in parts.items():
                sums[k] += v
        if epoch:
            sched.step()
        train_s = time.time() - t0
        m = M.evaluate(score_samples(model, val_items, use_act))
        dense = m.get("dense_all", {})
        bestm = m.get("dense_best", {})
        row = {"epoch": epoch, **{k: round(v / args.steps, 4) if epoch else "" for k, v in sums.items()},
               "val_ndcg5": round(dense.get("ndcg5", float("nan")), 4),
               "val_lift": round(dense.get("lift", float("nan")), 3),
               "val_lift_best": round(bestm.get("lift", float("nan")), 3),
               "val_top1_best": round(bestm.get("top1", float("nan")), 4),
               "val_random_best": round(bestm.get("random", float("nan")), 4),
               "val_auc_trajectory": round(m.get("auc_trajectory", float("nan")), 4),
               "seconds": round(time.time() - t0, 1), "train_seconds": round(train_s, 1)}
        history.append(row)
        score = dense.get("ndcg5", 0.0)
        improved = score > best
        if improved:
            best, bad = score, 0
            torch.save(model.state_dict(), os.path.join(out_dir, "model.pt"))
            config["best_epoch"] = epoch
            config["best_validation"] = m
        else:
            bad += 1
        print(" ".join(f"{k}={v}" for k, v in row.items()) + (" *" if improved else ""), flush=True)
        with open(os.path.join(out_dir, "history.csv"), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(row))
            w.writeheader()
            w.writerows(history)
        with open(os.path.join(out_dir, "config.json"), "w") as fh:
            json.dump(config, fh, indent=1)
        if bad >= args.patience:
            print(f"stopped: no better validation NDCG@5 for {args.patience} epochs", flush=True)
            break
    print(f"best epoch {config.get('best_epoch')}: validation NDCG@5 {best:.4f}; saved in {out_dir}")


if __name__ == "__main__":
    main()
