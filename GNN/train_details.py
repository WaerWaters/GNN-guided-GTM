"""GNN v2b: training the detail model (GNN/model.DetailGNN) on the samples of GNN/dataset_details.py, with early
stopping on the validation logs.

A batch draws runs uniformly, then one of the run's recorded moves or removals. Losses, per sample, averaged over the
batch:
    rank      ListNet: cross-entropy between softmax(scores) over the sample's candidates and
              softmax(gain / --rank-temperature) (gains clipped to +-10 objective points)
    improve   binary cross-entropy of the score against "the candidate improves by more than 0.05" (improving
              candidates weighted --pos-weight times), weighted --improve-weight
Early stopping: on the validation samples, the improve chance of a detail drawn as GTM will draw it (detail_tau 0.1,
detail_eps 0.1; metrics()), checked every epoch.

--init-encoder NAME starts the encoder from a trained GNN's (GNN/models/NAME/model.pt, e.g. GNN v1's v1_tree: the
same encoder, trained on far more trees). --ema DECAY evaluates and saves an exponential moving average of the
weights (updated every step) instead of the last weights: steadier from epoch to epoch.

--init NAME (GNN v3d) starts the whole model from a trained detail model's weights (GNN/models/NAME/model.pt):
fine-tuning. The start is judged on the validation data as epoch 0 and kept if no epoch beats it.

Writes GNN/models/<name>/: model.pt (the best epoch's weights), config.json, history.csv.

Usage (from the repository root; needs PyTorch, see GNN/requirements-train.txt):
    python GNN/train_details.py --train v2b --val v2b_val --name v2b
"""
import argparse
import copy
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

import dataset_details as D  # noqa: E402
from model import DetailGNN, n_parameters, to_torch  # noqa: E402
from src.gnn.details import DETAIL_FEATURES  # noqa: E402
from src.gnn.graph import GLOBAL_FEATURES, TREE_FEATURES  # noqa: E402

GAIN = 0.05
GAIN_CLIP = 10.0


def metrics(scored, tau=0.1, eps=0.1):
    """Offline metrics of a detail scorer, scored = [(scores, gains, today's improve share, removal, crossover)]:
    the means over the samples of
        top1        the chance that the top-scored candidate improves (ties: their mean)
        sampled     the same for a candidate drawn as GTM draws it: (1 - eps) softmax(score / tau) + eps uniform
        uniform     a uniformly random candidate (the control)
        today       today's random details (record_details.py's tries)
        best        some candidate improves (the most a chooser could reach)
        top1_gain   the gain of the top-scored candidate (clipped to +-10 points), and the same for sampled / uniform
        found       of the samples with an improving candidate, the share whose top-scored candidate improves
        ndcg5       NDCG@5 of the ranking, relevance max(gain, 0) (samples with an improving candidate)"""
    keys = ["top1", "sampled", "uniform", "today", "best", "top1_gain", "sampled_gain", "uniform_gain", "found",
            "ndcg5"]
    acc = {k: [] for k in keys}
    for score, gain, today, *_ in scored:
        score = np.asarray(score, np.float64)
        g = np.clip(np.asarray(gain, np.float64), -GAIN_CLIP, GAIN_CLIP)
        imp = (np.asarray(gain) > GAIN).astype(np.float64)
        top = np.flatnonzero(score == score.max())
        z = (score - score.max()) / tau
        p = np.exp(z)
        p = (1 - eps) * p / p.sum() + eps / len(score)
        acc["top1"].append(imp[top].mean())
        acc["sampled"].append(float(p @ imp))
        acc["uniform"].append(imp.mean())
        if today == today:   # not NaN
            acc["today"].append(today)
        acc["best"].append(float(imp.any()))
        acc["top1_gain"].append(g[top].mean())
        acc["sampled_gain"].append(float(p @ g))
        acc["uniform_gain"].append(g.mean())
        if imp.any():
            acc["found"].append(imp[top].mean())
            rel = np.maximum(np.asarray(gain, np.float64), 0)
            order = np.argsort(-score, kind="stable")[:5]
            disc = 1 / np.log2(np.arange(2, 2 + len(order)))
            ideal = np.sort(rel)[::-1][:5]
            acc["ndcg5"].append(float((rel[order] * disc).sum() / max((ideal * disc[:len(ideal)]).sum(), 1e-12)))
    return {k: (float(np.mean(v)) if v else float("nan")) for k, v in acc.items()} | {"samples": len(scored)}


def subsets(scored):
    """The samples by kind (move / removal) and tree (best parent / crossover child)."""
    out = {"all": scored}
    out["move"] = [s for s in scored if not s[3]]
    out["removal"] = [s for s in scored if s[3]]
    out["best parent"] = [s for s in scored if not s[4]]
    out["crossover child"] = [s for s in scored if s[4]]
    return out


class Sampler:
    def __init__(self, runs, seed):
        self.runs = runs
        self.rng = random.Random(seed)

    def draw(self, n):
        out = []
        for _ in range(n):
            r = self.runs[self.rng.randrange(len(self.runs))]
            out.append((r, self.rng.randrange(r.n_samples)))
        return out


def losses(model, b, args):
    z = model(b)
    g = b["c_gain"].clamp(-GAIN_CLIP, GAIN_CLIP)
    y = (b["c_gain"] > GAIN).float()
    off = b["c_off"].tolist()
    rank, imp = [], []
    bce = F.binary_cross_entropy_with_logits(z, y, reduction="none", pos_weight=torch.tensor(args.pos_weight))
    for i in range(len(off) - 1):
        lo, hi = off[i], off[i + 1]
        if hi - lo < 2:
            continue
        target = torch.softmax(g[lo:hi] / args.rank_temperature, 0)
        rank.append(-(target * torch.log_softmax(z[lo:hi], 0)).sum())
        imp.append(bce[lo:hi].mean())
    loss_rank = torch.stack(rank).mean()
    loss_imp = torch.stack(imp).mean()
    return loss_rank + args.improve_weight * loss_imp, {"rank": loss_rank.item(), "improve": loss_imp.item()}


@torch.no_grad()
def score_samples(model, items, batch_size=128):
    """[(scores, gains, today's improve share, removal, crossover)] of every item."""
    model.eval()
    out = []
    for i in range(0, len(items), batch_size):
        chunk = items[i:i + batch_size]
        b = D.batch(chunk)
        z = model(to_torch(b)).numpy()
        off = b["c_off"]
        for j, (run, s) in enumerate(chunk):
            out.append((z[off[j]:off[j + 1]], b["c_gain"][off[j]:off[j + 1]], float(run.i_today_improve[s]),
                        bool(run.i_removal[s]), bool(run.i_cx[s])))
    model.train()
    return out


def main():
    ap = argparse.ArgumentParser(description="Training GNN v2b's detail model.")
    ap.add_argument("--train", nargs="+", default=["v2b"])
    ap.add_argument("--val", nargs="+", default=["v2b_val"])
    ap.add_argument("--name", default="v2b")
    ap.add_argument("--hidden", type=int, default=48)
    ap.add_argument("--layers", type=int, default=4)
    ap.add_argument("--epochs", type=int, default=40)
    ap.add_argument("--steps", type=int, default=300, help="batches per epoch")
    ap.add_argument("--batch", type=int, default=32, help="samples (mutations) per batch")
    ap.add_argument("--lr", type=float, default=2e-3)
    ap.add_argument("--weight-decay", type=float, default=1e-5)
    ap.add_argument("--rank-temperature", type=float, default=0.5)
    ap.add_argument("--improve-weight", type=float, default=0.5)
    ap.add_argument("--pos-weight", type=float, default=5.0)
    ap.add_argument("--tau", type=float, default=0.1, help="detail_tau of the early-stopping metric (as in GTM)")
    ap.add_argument("--eps", type=float, default=0.1, help="detail_eps of the early-stopping metric (as in GTM)")
    ap.add_argument("--patience", type=int, default=8)
    ap.add_argument("--init-encoder", default=None, help="start the encoder from GNN/models/<name>/model.pt")
    ap.add_argument("--ema", type=float, default=0.0, help="decay of the weights' moving average (0: off)")
    ap.add_argument("--threads", type=int, default=0, help="PyTorch threads (default: the cores, at most 16)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--init", default=None, help="start the whole model from GNN/models/NAME/model.pt (fine-tuning; "
                                                 "epoch 0 = the start, kept if no epoch is better)")
    args = ap.parse_args()
    torch.manual_seed(args.seed)
    torch.set_num_threads(args.threads or min(16, os.cpu_count() or 1))
    train_runs = [r for d in args.train for r in D.load(d)]
    val_runs = [r for d in args.val for r in D.load(d)]
    overlap = {r.meta["log"] for r in train_runs} & {r.meta["log"] for r in val_runs}
    if overlap:
        sys.exit(f"logs in both training and validation data: {sorted(overlap)}")
    print(f"training: {len(train_runs)} runs, {sum(r.n_samples for r in train_runs):,} mutations, "
          f"{sum(len(r.c_gain) for r in train_runs):,} candidates; validation: {len(val_runs)} runs, "
          f"{sum(r.n_samples for r in val_runs):,} mutations", flush=True)
    model = DetailGNN(args.hidden, args.layers)
    print(f"model: {n_parameters(model):,} parameters, {torch.get_num_threads()} threads", flush=True)
    if args.init_encoder:
        init = torch.load(os.path.join(HERE, "models", args.init_encoder, "model.pt"), weights_only=True)
        own = model.state_dict()
        take = {k: v for k, v in init.items() if k.split(".")[0] in ("enc_tree", "enc_glob", "layers")
                and k in own and own[k].shape == v.shape}
        missing = [k for k in own if k.split(".")[0] in ("enc_tree", "enc_glob", "layers") and k not in take]
        if missing:
            sys.exit(f"--init-encoder {args.init_encoder}: its encoder does not match ({missing[:3]} ...)")
        model.load_state_dict(take, strict=False)
        print(f"encoder from {args.init_encoder}: {len(take)} tensors", flush=True)
    if args.init:
        if args.init_encoder:
            sys.exit("--init and --init-encoder: one or the other")
        model.load_state_dict(torch.load(os.path.join(HERE, "models", args.init, "model.pt"), weights_only=True))
        print(f"weights from {args.init}", flush=True)
    ema = copy.deepcopy(model) if args.ema else None
    opt = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=args.weight_decay)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=args.epochs)
    sampler = Sampler(train_runs, args.seed)
    val_items = [(r, s) for r in val_runs for s in range(r.n_samples)]
    out_dir = os.path.join(HERE, "models", args.name)
    os.makedirs(out_dir, exist_ok=True)
    config = {"model": model.config, "features": D.FEATURES, "detail_features": DETAIL_FEATURES,
              "tree_features": TREE_FEATURES, "global_features": GLOBAL_FEATURES, "train": args.train,
              "val": args.val, "settings": vars(args), "parameters": n_parameters(model),
              "train_logs": sorted({r.meta["log"] for r in train_runs})}
    history, best, bad = [], -1.0, 0
    for epoch in range(0 if args.init else 1, args.epochs + 1):
        t0 = time.time()
        sums = {"loss": 0.0, "rank": 0.0, "improve": 0.0}
        for _ in range(args.steps if epoch else 0):   # epoch 0: the start, judged as it is
            b = to_torch(D.batch(sampler.draw(args.batch)))
            loss, parts = losses(model, b, args)
            opt.zero_grad()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0)
            opt.step()
            if ema is not None:
                with torch.no_grad():
                    for pe, pm in zip(ema.parameters(), model.parameters()):
                        pe.mul_(args.ema).add_(pm, alpha=1 - args.ema)
            sums["loss"] += loss.item()
            for k, v in parts.items():
                sums[k] += v
        if epoch:
            sched.step()
        train_s = time.time() - t0
        judged = ema if ema is not None else model
        m = metrics(score_samples(judged, val_items), args.tau, args.eps)
        row = {"epoch": epoch, **{k: round(v / args.steps, 4) if epoch else "" for k, v in sums.items()},
               **{f"val_{k}": round(m[k], 4) for k in ("sampled", "top1", "uniform", "today", "best", "top1_gain",
                                                       "sampled_gain", "found", "ndcg5")},
               "seconds": round(time.time() - t0, 1), "train_seconds": round(train_s, 1)}
        history.append(row)
        score = m["sampled"]
        improved = score > best
        if improved:
            best, bad = score, 0
            torch.save(judged.state_dict(), os.path.join(out_dir, "model.pt"))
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
            print(f"stopped: no better validation improve chance for {args.patience} epochs", flush=True)
            break
    print(f"best epoch {config.get('best_epoch')}: validation improve chance (sampled) {best:.4f}; saved in {out_dir}")


if __name__ == "__main__":
    main()
