"""Phase 4: a trained GNN (GNN/models/<name>/model.pt) as a NumPy weight file, GNN/models/<name>/weights.npz, which
GTM reads with src/gnn/infer.py (no PyTorch at run time). The file holds every weight under its PyTorch name and the
model's configuration (hidden size, layers, activity nodes or not, feature lists), and is checked against PyTorch on
the given dataset's samples before it is written. A GNN v2b detail model (GNN/model.DetailGNN, its config has
"detail") is checked on a detail dataset (GNN/dataset_details.py) with src/gnn/infer.DetailModel.

Usage (from the repository root):
    python GNN/export.py --models v1_tree --check v1_val     # GNN v1 (GNN/models/v1_tree)
    python GNN/export.py --models v2b --check v2b_val        # GNN v2b's detail model
"""
import argparse
import json
import os
import sys

import numpy as np
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)

from model import GNN, DetailGNN, to_torch  # noqa: E402
from src.gnn.graph import GLOBAL_FEATURES, TREE_FEATURES  # noqa: E402
from src.gnn.infer import DetailModel, GNNModel  # noqa: E402
from src.gnn.log_context import ACT_EDGE_FEATURES, ACT_FEATURES  # noqa: E402


def export(name):
    folder = os.path.join(HERE, "models", name)
    with open(os.path.join(folder, "config.json")) as fh:
        config = json.load(fh)
    detail = bool(config["model"].get("detail"))
    checks = [("tree_features", TREE_FEATURES), ("global_features", GLOBAL_FEATURES)]
    if detail:
        from src.gnn.details import DETAIL_FEATURES
        checks.append(("detail_features", DETAIL_FEATURES))
    else:
        checks += [("act_features", ACT_FEATURES), ("act_edge_features", ACT_EDGE_FEATURES)]
    for key, names in checks:
        if config.get(key) != list(names):
            sys.exit(f"{name}: its {key} differ from src/gnn's; the model was trained on other features")
    model = (DetailGNN(config["model"]["hidden"], config["model"]["layers"]) if detail
             else GNN(**config["model"]))
    model.load_state_dict(torch.load(os.path.join(folder, "model.pt"), weights_only=True))
    arrays = {k: v.detach().numpy().astype(np.float32) for k, v in model.state_dict().items()}
    meta = {"model": config["model"], "features": config["features"], "name": name,
            "best_epoch": config.get("best_epoch"), "train": config.get("train")}
    path = os.path.join(folder, "weights.npz")
    np.savez(path, __config__=np.array(json.dumps(meta)), **arrays)
    return model, path


def check(model, path, datasets, n=64, graphs="f1"):
    """The largest difference between PyTorch's and NumPy's scores on n samples of the datasets."""
    import dataset as D
    numpy_model = GNNModel.load(path)
    worst = 0.0
    for d in datasets:
        runs = D.load(d, graphs)
        items = [(r, s) for r in runs[:8] for s in range(min(r.n_samples, n // 8))]
        b = D.batch(items, numpy_model.use_activities)
        with torch.no_grad():
            z_t, g_t = model(to_torch(b))
        z_n, g_n = numpy_model.forward_batch(b)
        worst = max(worst, float(np.abs(z_t.numpy() - z_n).max()), float(np.abs(g_t.numpy() - g_n).max()))
    return worst


def check_details(model, path, datasets, n=64):
    """The same for a detail model: PyTorch's and NumPy's candidate scores on n samples of detail datasets."""
    import dataset_details as DD
    numpy_model = DetailModel.load(path)
    worst = 0.0
    for d in datasets:
        runs = DD.load(d)
        items = [(r, s) for r in runs[:8] for s in range(min(r.n_samples, n // 8))]
        b = DD.batch(items)
        with torch.no_grad():
            z_t = model(to_torch(b)).numpy()
        worst = max(worst, float(np.abs(z_t - numpy_model.forward_candidates(b)).max()))
    return worst


def main():
    ap = argparse.ArgumentParser(description="Trained GNNs as NumPy weight files for GTM.")
    ap.add_argument("--models", nargs="+", default=["v1_tree"])
    ap.add_argument("--check", nargs="*", default=[], help="datasets to compare PyTorch and NumPy on")
    ap.add_argument("--graphs", default="f1", help="the check datasets' graphs_<name> folder (GNN/dataset.py)")
    args = ap.parse_args()
    for name in args.models:
        model, path = export(name)
        note = ""
        if args.check:
            diff = (check_details(model.eval(), path, args.check) if isinstance(model, DetailGNN)
                    else check(model.eval(), path, args.check, graphs=args.graphs))
            note = f"; largest difference from PyTorch {diff:.2e}"
            if diff > 1e-3:
                sys.exit(f"{name}: NumPy and PyTorch disagree ({diff:.2e})")
        print(f"{name}: {path} ({os.path.getsize(path) / 1024:.0f} KB){note}")


if __name__ == "__main__":
    main()
