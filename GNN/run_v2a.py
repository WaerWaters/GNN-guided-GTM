"""GNN v2, step 0 and item 1 (claude/gnn_v2_plan.md): the room for a better chooser, and GNN v2a = the same model as
GNN v1 (v1_tree: tree-only, hidden 48, 4 layers) trained on better data. Every step in one command on UCloud:

    headroom      GNN/headroom.py: on the validation logs' best trees (GNN v1 fast runs), how often today's
                  mutations, fully chosen mutations and two-step paths improve them -> GNN/results/headroom/summary.md
    record_v1     GNN v1's recordings (GNN/data/v1, v1_val; not in git): runs whose file is missing are recorded again
    record_v1_val with v1's settings (random mutations, seeds from 1000; validation: dense labels every 5th generation,
                  600 s); with all files there, nothing is recorded. Without any, ~13 CPU-hours (~20-30 min) + ~20 min
    record        GNN/record.py --dataset v2a: the training logs recorded with GNN v1 choosing (uniform share 0.2 for
                  exploration), so the data holds the trees a GNN-guided run reaches; real and tuning logs with 8 seeds
                  and 180 s runs (v1: 4 seeds, 60 s; BPI Challenge 2018 had 3 generations); the best tree densely
                  labelled every 5th generation (v1: every 10th); seeds from 3000 (v1: 1000)
    record_val    the same for the validation logs -> GNN/data/v2a_val (model choice and offline evaluation)
    graphs        GNN/dataset.py --graphs f1n for v1, v1_val, v2a and v2a_val: the swaps of single-child nodes (no
                  change to the model) left out of the labels
    train         GNN/train.py: v2a on v1 + v2a, early stopping on v1_val + v2a_val -> GNN/models/v2a
    evaluate      GNN/eval_offline.py: v2a against v1_tree (and the baselines) on the GNN-reached validation trees
                  (v2a_val, offline_v2a_val.md) and on the random-run ones (v1_val, offline_v1_val.md)
    export        GNN/export.py: GNN/models/v2a/weights.npz (checked against PyTorch)
    convergence   tests/convergence/run_convergence.py on the 6 validation logs (not BPIC15_3f, a training log), 22
                  seeds: gnn_v1_fast against gnn_v2a in one job -> GNN/results/v2a_convergence
    validation    tests/validation/run_validation.py, the same two on the same logs with the stagnation stop and the
                  pm4py metrics (F1) -> GNN/results/v2a_validation
The benchmark logs are not used (they are the test set: only for the final GNN v2).

Needs: Numba, PyTorch and scikit-learn (pip install numba -r GNN/requirements-train.txt), GNN/models/v1_tree and the
training and validation logs (GNN/GNN_training/event_logs). Every step is resumable: run the same
command again after a stop; finished steps are skipped (train: when GNN/models/v2a/model.pt exists; --retrain to
train again). --steps runs only some steps; --dry-run prints the commands.

Usage (from the repository root; UCloud 48 vCPUs):
    python GNN/run_v2a.py --memory-gb 280
"""
import argparse
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
STEPS = ["headroom", "record_v1", "record_v1_val", "record", "record_val", "graphs", "train", "evaluate", "export",
         "convergence", "validation"]
# GNN v1's recordings, as they were made (GNN/README.md, phase 2 and 3): record.py's defaults; validation denser
V1_RECORD = {"v1": [], "v1_val": ["--set", "validation", "--dense-every", "5", "--dense-seconds", "600"]}
VAL_LOGS = ["BPIC15_1f", "BPIC15_2f", "BPIC15_4f", "BPIC15_5f", "Receipt", "HospBilling"]
VERSIONS = ["gnn_v1_fast=GNN/versions/gnn_v1_fast", "gnn_v2a=GNN/versions/gnn_v2a"]
MEMORY_FROM = "tests/final/results_benchmark_first_population/table_runs.csv"
DRY_RUN = False


def run(cmd, label):
    print(f"\n[{time.strftime('%Y-%m-%d %H:%M:%S')}] {label}\n  {' '.join(cmd)}", flush=True)
    if DRY_RUN:
        return
    t0 = time.time()
    proc = subprocess.Popen(cmd, cwd=ROOT)
    interrupted = False
    while True:
        try:
            code = proc.wait()
            break
        except KeyboardInterrupt:   # the step got the same Ctrl-C: let it save and stop by itself
            interrupted = True
            print("\nwaiting for the step to stop ...", flush=True)
    if interrupted:
        raise KeyboardInterrupt
    if code != 0:
        sys.exit(f"{label} stopped (exit code {code}); run the same command again to continue")
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {label} done in {(time.time() - t0) / 3600:.2f} hours", flush=True)


def exists(*parts):
    return os.path.exists(os.path.join(ROOT, *parts))


def n_run_files(dataset):
    folder = os.path.join(ROOT, "GNN", "data", dataset, "runs")
    return len([f for f in os.listdir(folder) if f.endswith(".jsonl.gz")]) if os.path.isdir(folder) else 0


def record_v1(dataset, extra):
    """GNN v1's recording: record.py adds only the runs whose file is missing (none when they are all there)."""
    data = os.path.join(ROOT, "GNN", "data", dataset)
    if n_run_files(dataset) == 0 and not DRY_RUN:
        # a runs.csv / summary.md without run files (e.g. copied from the PC) is kept under another name: record.py
        # appends to runs.csv
        for name in ("runs.csv", "summary.md"):
            p = os.path.join(data, name)
            if os.path.exists(p):
                stem, ext = os.path.splitext(name)
                os.replace(p, os.path.join(data, f"{stem}_earlier{ext}"))
        print(f"\nGNN/data/{dataset}/runs has no run files: recording GNN v1's {dataset} again with v1's settings",
              flush=True)
    return extra


def main():
    ap = argparse.ArgumentParser(description="GNN v2: step 0 (headroom) and v2a (better data).")
    ap.add_argument("--steps", nargs="+", choices=STEPS, default=STEPS)
    ap.add_argument("--memory-gb", type=float, default=0, help="memory to plan with (default: the job's limit)")
    ap.add_argument("--memory-share", type=float, default=1.0, help="share of it the test runs may use (1.0)")
    ap.add_argument("--workers", type=int, default=0, help="runs at the same time (default: all cores)")
    ap.add_argument("--seeds", type=int, default=22, help="seeds of the convergence and validation tests (22)")
    ap.add_argument("--retrain", action="store_true", help="train v2a again even if GNN/models/v2a/model.pt exists")
    ap.add_argument("--dry-run", action="store_true", help="only print the commands")
    args = ap.parse_args()
    global DRY_RUN
    DRY_RUN = args.dry_run
    py = sys.executable
    mem = ["--memory-gb", str(args.memory_gb)] if args.memory_gb else []
    workers = ["--workers", str(args.workers)] if args.workers else []

    sys.path.insert(0, ROOT)
    from src.gnn import fast
    if not fast.AVAILABLE and not args.dry_run:
        sys.exit("Numba is not installed (pip install numba), or GTM_GNN_NUMBA=0 is set")
    needs_torch = {"train", "evaluate", "export"} & set(args.steps)
    if needs_torch and not args.dry_run:
        try:
            import torch  # noqa: F401
            import sklearn  # noqa: F401
        except ImportError:
            sys.exit("PyTorch and scikit-learn are needed for train / evaluate / export: "
                     "pip install -r GNN/requirements-train.txt")
    for d in V1_RECORD:
        if "graphs" in args.steps and f"record_{d}" not in args.steps and n_run_files(d) == 0 and not args.dry_run:
            sys.exit(f"missing GNN/data/{d}/runs: add the step record_{d} (records GNN v1's {d} again)")

    if "headroom" in args.steps:
        run([py, "GNN/headroom.py", "--seeds", "8"] + mem + workers, "step 0: headroom")
    for d, extra in V1_RECORD.items():
        if f"record_{d}" in args.steps:
            run([py, "GNN/record.py", "--dataset", d] + record_v1(d, extra) + mem + workers,
                f"GNN v1's recording {d} (only the missing runs)")
    if "record" in args.steps:
        run([py, "GNN/record.py", "--dataset", "v2a", "--chooser", "gnn", "--gnn-eps", "0.2", "--seed-start", "3000",
             "--seeds-real", "8", "--time-limit-real", "180", "--dense-every-best", "5", "--dense-seconds", "600"]
            + mem + workers, "record v2a (training logs, GNN v1 choosing)")
    if "record_val" in args.steps:
        run([py, "GNN/record.py", "--set", "validation", "--dataset", "v2a_val", "--chooser", "gnn", "--gnn-eps",
             "0.2", "--seed-start", "3000", "--dense-every", "5", "--dense-seconds", "600"] + mem + workers,
            "record v2a_val (validation logs, GNN v1 choosing)")
    if "graphs" in args.steps:
        for d in ("v1", "v1_val", "v2a", "v2a_val"):
            run([py, "GNN/dataset.py", "--dataset", d, "--graphs", "f1n"] + workers, f"graphs f1n of {d}")
    if "train" in args.steps:
        if exists("GNN", "models", "v2a", "model.pt") and not args.retrain:
            print("\ntrain: GNN/models/v2a/model.pt exists (--retrain to train again)", flush=True)
        else:
            run([py, "GNN/train.py", "--train", "v1", "v2a", "--val", "v1_val", "v2a_val", "--name", "v2a",
                 "--tree-only", "--graphs", "f1n"], "train v2a")
    if "evaluate" in args.steps:
        for val in ("v2a_val", "v1_val"):
            run([py, "GNN/eval_offline.py", "--models", "v2a", "v1_tree", "--train", "v1", "v2a", "--val", val,
                 "--graphs", "f1n", "--tag", val], f"offline evaluation on {val}")
    if "export" in args.steps:
        run([py, "GNN/export.py", "--models", "v2a", "--check", "v2a_val", "--graphs", "f1n"], "export v2a")
    common = ["--log-set", "validation", "--logs", *VAL_LOGS, "--seeds", str(args.seeds), "--memory-share",
              str(args.memory_share), "--versions", *VERSIONS] + mem + workers
    if exists(MEMORY_FROM):
        common += ["--memory-from", MEMORY_FROM]
    if {"convergence", "validation"} & set(args.steps) and not exists("GNN", "models", "v2a", "weights.npz") \
            and not args.dry_run:
        sys.exit("missing GNN/models/v2a/weights.npz: run the export step first")
    if "convergence" in args.steps:
        run([py, "tests/convergence/run_convergence.py", "--out-dir", "GNN/results/v2a_convergence"] + common,
            "convergence test on the validation logs")
    if "validation" in args.steps:
        run([py, "tests/validation/run_validation.py", "--skip-rules", "--out-dir", "GNN/results/v2a_validation"]
            + common, "validation runs (F1)")
    print("\nDone. Results: GNN/results/headroom/summary.md, GNN/models/v2a/offline_v2a_val.md and "
          "offline_v1_val.md, GNN/results/v2a_convergence (convergence_paired.md, convergence_summary.md) and "
          "GNN/results/v2a_validation (stats.md)", flush=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nStopped: run the same command again to continue.")
