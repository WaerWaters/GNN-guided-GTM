"""Model size: GNN v3's three models (action v1d_tree, detail v2b2, second-step detail v3d) retrained smaller and
bigger, then tested in GTM on the validation logs. Does a bigger model improve the results, and does a smaller one
keep them while making GTM faster?

Every size is trained with the original recipe on the same data, only --hidden and --layers change; the reference
size (48 x 4) is retrained the same way as a control, so the comparison between sizes is not mixed up with data or
retraining effects (if a dataset has to be recorded again, the control is the fair reference, not gnn_v3). Per size S
(named h<hidden>l<layers>, e.g. h32l3):
    action model      GNN/train.py --train v1d --val v1d_val --tree-only -> GNN/models/v1d_tree_S (as v1d_tree)
    detail model      GNN/train_details.py --train v2b v2b2 --val v2b_val, encoder started from v1d_tree_S (v2b2 used
                      v1_tree's, which exists only at 48 x 4), weights' moving average 0.995, 60 epochs x 400 steps,
                      patience 15 -> GNN/models/v2b2_S
    second-step model GNN/train_details.py --train v3d --val v3d_val --init v2b2_S, learning rate 5e-4, 30 epochs x 400
                      steps, patience 10 -> GNN/models/v3d_S (as v3d)
    exported (GNN/export.py, PyTorch and NumPy compared on the validation data); version GNN/versions/gnn_v3_S = gnn_v3
    with these three models (everything else unchanged)

Steps (each resumable; --steps runs some, --dry-run prints the commands, --retrain trains a model that exists again):
    data          checks the training data and makes what is missing with the commands that made it first:
                  v1d, v1d_val graphs (GNN/record.py -> relabel_details.py with v2b2 -> dataset.py); v2b, v2b_val, v2b2
                  samples (record_details.py -> dataset_details.py); v3d, v3d_val samples (record_v3d.py ->
                  dataset_details.py). Whatever is recorded again is listed in GNN/results/size_offline.md
    train         the sizes' pipelines in parallel (PyTorch threads shared out over the cores); each pipeline's output
                  in GNN/results/size_training/<S>.log
    versions      GNN/versions/gnn_v3_S
    offline       GNN/results/size_offline.md: parameters, best epoch and validation metrics of every model
    convergence   tests/convergence/run_convergence.py on the 6 validation logs, 22 seeds
                  -> GNN/results/size_convergence
    validation    tests/validation/run_validation.py, stagnation stop, F1 and the GNN's share of the run
                  -> GNN/results/size_validation (gnn_summary.md: ms per GNN call and share of the run per version)
Versions in the tests: the control gnn_v3_h48l4 first (every version is compared with it), the other sizes, and
gnn_v3 (the original models) last.

Needs Numba, PyTorch and scikit-learn; the training data or what it is made from (GNN/data/v1, v1_val runs; the
detail recordings); GNN/models/v1_tree, v2b, v2b2 (to record data again if needed); the training and validation logs.

Usage (from the repository root; UCloud 48 vCPUs; ~2-3 h, more if data has to be recorded again):
    python GNN/run_size.py --memory-gb 280
    python GNN/run_size.py --sizes 16x2 32x3 48x4 96x4 64x6 --memory-gb 280     # the default sizes
    python GNN/run_size.py --steps data --dry-run                                # what would be made
    python GNN/run_size.py --steps train versions offline --quick                # a few-minute pipeline check
"""
import argparse
import csv
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
STEPS = ["data", "train", "versions", "offline", "convergence", "validation"]
DEFAULT_SIZES = ["16x2", "32x3", "48x4", "96x4", "64x6"]
CONTROL = "48x4"
VAL_LOGS = ["BPIC15_1f", "BPIC15_2f", "BPIC15_4f", "BPIC15_5f", "Receipt", "HospBilling"]
MEMORY_FROM = "tests/final/results_benchmark_first_population/table_runs.csv"
V1_RECORD = {"v1": [], "v1_val": ["--set", "validation", "--dense-every", "5", "--dense-seconds", "600"]}
# the commands that made the detail data (GNN/run_v2b.py, run_v2b2.py, run_v3d.py; removed on 10 Dec 2026)
DETAIL_RECORD = {
    "v2b": ["GNN/record_details.py", "--dataset", "v2b"],
    "v2b_val": ["GNN/record_details.py", "--set", "validation", "--dataset", "v2b_val", "--items", "150",
                "--label-seconds", "900"],
    "v2b2": ["GNN/record_details.py", "--dataset", "v2b2", "--seed-start", "5000", "--items", "150", "--seeds-real",
             "8", "--detail-model", "GNN/models/v2b/weights.npz", "--detail-share", "0.3"],
    "v3d": ["GNN/record_v3d.py", "--dataset", "v3d"],
    "v3d_val": ["GNN/record_v3d.py", "--set", "validation", "--dataset", "v3d_val", "--label-seconds", "600"],
}
DRY_RUN = False
SUFFIX = ""   # "_quick" for --quick: its models and versions get their own names


def size_name(size):
    h, l = size.lower().split("x")
    return f"h{int(h)}l{int(l)}"


def models_of(size):
    s = size_name(size)
    return {"action": f"v1d_tree_{s}{SUFFIX}", "detail": f"v2b2_{s}{SUFFIX}", "step": f"v3d_{s}{SUFFIX}"}


def version_of(size):
    return f"gnn_v3_{size_name(size)}{SUFFIX}"


def path(*parts):
    return os.path.join(ROOT, *parts)


def count(folder, suffix):
    d = path(*folder) if isinstance(folder, (list, tuple)) else folder
    return len([f for f in os.listdir(d) if f.endswith(suffix)]) if os.path.isdir(d) else 0


def run(cmd, label, log=None):
    """Runs a step; False if it failed (the caller decides). log: a file for its output (parallel steps)."""
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n[{stamp}] {label}\n  {' '.join(cmd)}", flush=True)
    if DRY_RUN:
        return True
    t0 = time.time()
    if log:
        os.makedirs(os.path.dirname(log), exist_ok=True)
        with open(log, "a", encoding="utf-8") as fh:
            fh.write(f"\n[{stamp}] {label}\n  {' '.join(cmd)}\n")
            fh.flush()
            code = subprocess.call(cmd, cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT)
    else:
        code = subprocess.call(cmd, cwd=ROOT)
    took = (time.time() - t0) / 60
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {label}: {'done' if code == 0 else f'FAILED (exit {code})'} "
          f"in {took:.1f} min", flush=True)
    return code == 0


def must(ok, label):
    if not ok:
        sys.exit(f"{label} stopped; run the same command again to continue")


# ---------------------------------------------------------------- data

def data_status():
    """{dataset: (ready, has the recording it is made from)}."""
    out = {}
    for d in ("v1d", "v1d_val"):
        src = "v1" if d == "v1d" else "v1_val"
        out[d] = (count(["GNN", "data", d, "graphs_f1"], ".npz") > 0,
                  count(["GNN", "data", src, "runs"], ".jsonl.gz") > 0)
    for d in DETAIL_RECORD:
        out[d] = (count(["GNN", "data", d, "samples_d1"], ".npz") > 0,
                  count(["GNN", "data", d, "details"], ".jsonl.gz") > 0)
    return out


NEEDS = {   # what recording a dataset again needs, besides the logs
    "v1": [], "v1_val": [],
    "v2b": ["GNN/models/v1_tree/weights.npz"], "v2b_val": ["GNN/models/v1_tree/weights.npz"],
    "v2b2": ["GNN/models/v1_tree/weights.npz", "GNN/models/v2b/weights.npz"],
    "v3d": ["GNN/versions/gnn_v3c_k2/best_parameters_bo.csv"],
    "v3d_val": ["GNN/versions/gnn_v3c_k2/best_parameters_bo.csv"],
}


def make_data(args, py, mem, workers):
    made = []
    status = data_status()
    for d, (ready, recorded) in status.items():
        print(f"  {d}: {'ready' if ready else 'missing'}"
              f"{'' if ready else (' (its recording is there)' if recorded else ' (to be recorded again)')}",
              flush=True)
    to_record = [("v1" if d == "v1d" else "v1_val") if d in ("v1d", "v1d_val") else d
                 for d, (ready, recorded) in status.items() if not ready and not recorded]
    problems = [f"{d} needs {f}" for d in to_record for f in NEEDS[d] if not os.path.exists(path(f))]
    if any(not d.endswith("_val") for d in to_record) and not os.path.exists(
            path("GNN", "GNN_training", "event_logs", "training", "logs.csv")):
        problems.append("recording training data needs the training logs (GNN/GNN_training/event_logs/training)")
    if problems and not DRY_RUN:
        sys.exit("data: cannot record again:\n  - " + "\n  - ".join(problems))
    # the action model's data: GNN v1's recordings relabelled with v2b2's details, then graphs
    for d in ("v1d", "v1d_val"):
        ready, recorded = status[d]
        if ready:
            continue
        src = "v1" if d == "v1d" else "v1_val"
        if not recorded:
            must(run([py, "GNN/record.py", "--dataset", src] + V1_RECORD[src] + mem + workers, f"record {src}"),
                 f"record {src}")
            made.append(f"{src} (GNN v1's recording)")
        must(run([py, "GNN/relabel_details.py", "--source", src, "--dataset", d, "--detail-model",
                  "GNN/models/v2b2/weights.npz"] + workers, f"relabel {src} -> {d}"), f"relabel {d}")
        must(run([py, "GNN/dataset.py", "--dataset", d] + workers, f"graphs of {d}"), f"graphs of {d}")
        made.append(f"{d} (relabelled and graphs)")
    for d, cmd in DETAIL_RECORD.items():
        ready, recorded = status[d]
        if ready:
            continue
        if not recorded:
            must(run([py] + cmd + mem + workers, f"record {d}"), f"record {d}")
            made.append(f"{d} (recorded again)")
        must(run([py, "GNN/dataset_details.py", "--dataset", d] + workers, f"samples of {d}"), f"samples of {d}")
        made.append(f"{d} (samples)")
    if DRY_RUN:
        return made
    with open(path("GNN", "results", "size_data.json"), "w", encoding="utf-8") as fh:
        json.dump({"made": made, "before": {k: list(v) for k, v in status.items()}}, fh, indent=1)
    return made


# ---------------------------------------------------------------- training

def train_size(size, py, threads, retrain, quick=False):
    """One size's three models in order (the detail model starts from the action model's encoder, the second-step
    model from the detail model), each exported. Returns (size, [failed steps])."""
    h, l = (str(int(x)) for x in size.lower().split("x"))
    m = models_of(size)
    log = path("GNN", "results", "size_training", size_name(size) + SUFFIX + ".log")
    common = ["--hidden", h, "--layers", l, "--threads", str(threads), "--seed", "0"]
    tail = ["--epochs", "2", "--steps", "10"] if quick else []   # argparse keeps the last value
    jobs = [
        (m["action"], [py, "GNN/train.py", "--train", "v1d", "--val", "v1d_val", "--name", m["action"], "--tree-only"]
         + common + tail, "v1d_val"),
        (m["detail"], [py, "GNN/train_details.py", "--train", "v2b", "v2b2", "--val", "v2b_val", "--name",
                       m["detail"], "--init-encoder", m["action"], "--ema", "0.995", "--epochs", "60", "--steps",
                       "400", "--patience", "15"] + common + tail, "v2b_val"),
        (m["step"], [py, "GNN/train_details.py", "--train", "v3d", "--val", "v3d_val", "--name", m["step"], "--init",
                     m["detail"], "--lr", "5e-4", "--ema", "0.995", "--epochs", "30", "--steps", "400", "--patience",
                     "10"] + common + tail, "v3d_val"),
    ]
    failed = []
    for name, cmd, check in jobs:
        if os.path.exists(path("GNN", "models", name, "model.pt")) and not retrain:
            print(f"  {name}: model.pt exists (--retrain to train again)", flush=True)
        elif not run(cmd, f"train {name}", log):
            failed.append(f"train {name}")
            break
        if not os.path.exists(path("GNN", "models", name, "weights.npz")) or retrain:
            if not run([py, "GNN/export.py", "--models", name, "--check", check], f"export {name}", log):
                failed.append(f"export {name}")
                break
    return size, failed


def write_versions(sizes):
    src = path("GNN", "versions", "gnn_v3", "best_parameters_bo.csv")
    with open(src, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for size in sizes:
        m = models_of(size)
        row = dict(rows[0])
        row["gnn_model"] = row["gnn_step_model"] = f"GNN/models/{m['action']}/weights.npz"
        row["gnn_detail_model"] = f"GNN/models/{m['detail']}/weights.npz"
        row["gnn_step_detail_model"] = f"GNN/models/{m['step']}/weights.npz"
        folder = path("GNN", "versions", version_of(size))
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "best_parameters_bo.csv"), "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(row))
            w.writeheader()
            w.writerow(row)
        h, l = size.lower().split("x")
        with open(os.path.join(folder, "settings.json"), "w", encoding="utf-8") as fh:
            json.dump({"label": f"GNN v3, models {int(h)} wide x {int(l)} layers (retrained)",
                       "note": "GNN v3 with its three models retrained at this size by GNN/run_size.py"}, fh, indent=1)
        print(f"  {version_of(size)}: {m['action']}, {m['detail']}, {m['step']}", flush=True)


# ---------------------------------------------------------------- offline table

def offline_table(sizes):
    def cfg(name):
        p = path("GNN", "models", name, "config.json")
        return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None

    def minutes(name):
        p = path("GNN", "models", name, "history.csv")
        if not os.path.exists(p):
            return ""
        with open(p, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        return f"{sum(float(r.get('seconds') or 0) for r in rows) / 60:.0f}"

    def f(x, digits=3):
        return "" if x is None else (f"{x:.{digits}f}" if isinstance(x, float) else str(x))

    rows = [("gnn_v3 (original models)", {"action": "v1d_tree", "detail": "v2b2", "step": "v3d"})] + \
        [(f"{size_name(s)}{' (control)' if s == CONTROL else ''}", models_of(s)) for s in sizes]
    L = ["# Model size: the retrained models offline", ""]
    made = path("GNN", "results", "size_data.json")
    if os.path.exists(made):
        info = json.load(open(made, encoding="utf-8"))
        L += [f"Training data made in this job: {', '.join(info['made']) if info['made'] else 'none (all there)'}.",
              ""]
    L += ["Action model, validation v1d_val (dense labels; best = the populations' best trees; early stopping on "
          "NDCG@5 of all dense trees):", "",
          "| Models | Parameters | Best epoch | Minutes | NDCG@5 | Top-1 improves | Top-1 improves (best) "
          "| Sampled improves (best) | Random (best) | AUC trajectory |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for label, m in rows:
        c = cfg(m["action"])
        if not c:
            L.append(f"| {label} | missing | | | | | | | | |")
            continue
        bv = c.get("best_validation", {})
        da, db = bv.get("dense_all", {}), bv.get("dense_best", {})
        L.append(f"| {label} | {c.get('parameters')} | {c.get('best_epoch')} | {minutes(m['action'])} "
                 f"| {f(da.get('ndcg5'))} | {f(da.get('top1'))} | {f(db.get('top1'))} | {f(db.get('sampled'))} "
                 f"| {f(db.get('random'))} | {f(bv.get('auc_trajectory'))} |")
    for key, title in (("detail", "Detail model, validation v2b_val"),
                       ("step", "Second-step detail model, validation v3d_val")):
        L += ["", f"{title} (share of moves and removals whose detail improves the tree; early stopping on the "
              "sampled share):", "",
              "| Models | Parameters | Best epoch | Minutes | Sampled improves | Top-1 improves | Uniform improves "
              "| Found | NDCG@5 |",
              "|---|---|---|---|---|---|---|---|---|"]
        for label, m in rows:
            c = cfg(m[key])
            if not c:
                L.append(f"| {label} | missing | | | | | | | |")
                continue
            bv = c.get("best_validation", {})
            L.append(f"| {label} | {c.get('parameters')} | {c.get('best_epoch')} | {minutes(m[key])} "
                     f"| {f(bv.get('sampled'), 4)} | {f(bv.get('top1'), 4)} | {f(bv.get('uniform'), 4)} "
                     f"| {f(bv.get('found'))} | {f(bv.get('ndcg5'))} |")
    L += ["", "Online results: GNN/results/size_convergence and GNN/results/size_validation (gnn_summary.md: the "
          "GNN's ms per call and share of the run per version)."]
    text = "\n".join(L) + "\n"
    with open(path("GNN", "results", f"size_offline{SUFFIX}.md"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text, flush=True)


def main():
    ap = argparse.ArgumentParser(description="GNN v3's models retrained smaller and bigger, tested in GTM.")
    ap.add_argument("--steps", nargs="+", choices=STEPS, default=STEPS)
    ap.add_argument("--sizes", nargs="+", default=DEFAULT_SIZES, help="HIDDENxLAYERS (default 16x2 32x3 48x4 96x4 "
                    "64x6; 48x4 is the control and should stay)")
    ap.add_argument("--seeds", type=int, default=22, help="seeds of the convergence and validation tests (22)")
    ap.add_argument("--logs", nargs="+", default=VAL_LOGS, help="validation logs of the tests (the 6 of the BO)")
    ap.add_argument("--memory-gb", type=float, default=0, help="memory to plan with (default: the job's limit)")
    ap.add_argument("--memory-share", type=float, default=1.0, help="share of it the test runs may use (1.0)")
    ap.add_argument("--workers", type=int, default=0, help="runs at the same time (default: all cores)")
    ap.add_argument("--train-parallel", type=int, default=0, help="sizes trained at the same time (default: all)")
    ap.add_argument("--retrain", action="store_true", help="train (and export) a model again even if it exists")
    ap.add_argument("--quick", action="store_true", help="a pipeline check: 2 epochs x 10 steps per model, "
                    "named ..._quick (not a result; the real models are untouched)")
    ap.add_argument("--dry-run", action="store_true", help="only print the commands")
    args = ap.parse_args()
    global DRY_RUN, SUFFIX
    DRY_RUN = args.dry_run
    SUFFIX = "_quick" if args.quick else ""
    steps = set(args.steps)
    sizes = list(dict.fromkeys(args.sizes))
    if CONTROL not in sizes:
        print(f"note: the control size {CONTROL} is not among the sizes; versions are compared with the first one",
              flush=True)
    order = sorted(sizes, key=lambda s: (s != CONTROL, sizes.index(s)))   # the control first

    problems = []
    sys.path.insert(0, ROOT)
    from src.gnn import details, fast
    if not fast.AVAILABLE:
        problems.append("Numba is not installed (pip install numba)")
    if steps & {"data", "train"}:
        for mod in ("torch", "sklearn"):
            try:
                __import__(mod)
            except ImportError:
                problems.append(f"{mod} is not installed (pip install -r GNN/requirements-train.txt)")
    for name in ("v1d_tree", "v2b2", "v3d"):
        if not os.path.exists(path("GNN", "models", name, "weights.npz")):
            problems.append(f"missing GNN/models/{name}/weights.npz (gnn_v3, the comparison)")
    if not os.path.exists(path("GNN", "versions", "gnn_v3", "best_parameters_bo.csv")):
        problems.append("missing GNN/versions/gnn_v3/best_parameters_bo.csv")
    if steps & {"convergence", "validation"} and not os.path.isdir(path("GNN", "GNN_training", "event_logs",
                                                                        "bo_candidates")):
        problems.append("missing the validation logs (GNN/GNN_training/event_logs/bo_candidates)")
    if problems and not args.dry_run:
        sys.exit("cannot start:\n  - " + "\n  - ".join(problems))
    if not args.dry_run:
        fast.warm_up()
        details.warm_up()
    py = sys.executable
    mem = ["--memory-gb", str(args.memory_gb)]
    workers = ["--workers", str(args.workers)] if args.workers else []
    os.makedirs(path("GNN", "results"), exist_ok=True)

    if "data" in steps:
        print("\ndata: checking the training data", flush=True)
        made = make_data(args, py, mem, workers)
        print(f"data: made {made if made else 'nothing (all there)'}", flush=True)
    if "train" in steps:
        missing = [d for d, (ready, _) in data_status().items() if not ready]
        if missing and not args.dry_run:
            sys.exit(f"train: missing training data {missing} (run the data step)")
        cores = os.cpu_count() or 1
        parallel = args.train_parallel or len(sizes)
        threads = max(1, min(16, cores // parallel))
        print(f"\ntrain: {len(sizes)} sizes, {parallel} at a time, {threads} PyTorch threads each; logs in "
              f"GNN/results/size_training/", flush=True)
        with ThreadPoolExecutor(max_workers=parallel) as pool:
            results = list(pool.map(lambda s: train_size(s, py, threads, args.retrain, args.quick), sizes))
        failed = [(s, f) for s, f in results if f]
        if failed:
            sys.exit("train stopped: " + "; ".join(f"{size_name(s)}: {', '.join(f)}" for s, f in failed)
                     + " (see GNN/results/size_training/; run the same command again to continue)")
    if "versions" in steps:
        print("\nversions:", flush=True)
        if not args.dry_run:
            write_versions(order)
    if "offline" in steps and not args.dry_run:
        offline_table(order)
    versions = [version_of(s) for s in order] + ["gnn_v3"]
    common = ["--log-set", "validation", "--logs", *args.logs, "--seeds", str(args.seeds), "--memory-share",
              str(args.memory_share), "--versions", *[f"{v}=GNN/versions/{v}" for v in versions]] + mem + workers
    if os.path.exists(path(MEMORY_FROM)):
        common += ["--memory-from", MEMORY_FROM]
    if "convergence" in steps:
        must(run([py, "tests/convergence/run_convergence.py", "--out-dir", f"GNN/results/size_convergence{SUFFIX}"]
                 + common, "convergence test on the validation logs"), "convergence")
    if "validation" in steps:
        must(run([py, "tests/validation/run_validation.py", "--skip-rules", "--out-dir",
                  f"GNN/results/size_validation{SUFFIX}"] + common, "validation runs (F1, GNN time)"), "validation")
    print("\nDone. Results: GNN/results/size_offline.md, size_convergence, size_validation", flush=True)


if __name__ == "__main__":
    main()
