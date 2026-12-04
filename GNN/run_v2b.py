"""GNN v2b (claude/gnn_v2_plan.md item 2): GNN v1 keeps choosing the mutation; for a move or a removal a second model
chooses its details (src/gnn/details.py: where the block goes, at which position, in which shape) instead of
today's random ones. Every step in one command on UCloud:

    record        GNN/record_details.py --dataset v2b: GTM runs on the training logs with GNN v1 choosing (GNN v1
                  fast's settings), 60 of each run's moves and removals kept, every detail of each evaluated
                  (at most 400) and today's random details tried 4 times (seeds from 4000)
    record_val    the same on the validation logs (8 seeds, 150 mutations per run) -> GNN/data/v2b_val
    samples       GNN/dataset_details.py: the samples (graphs, candidates, DETAIL_FEATURES, gains)
    train         GNN/train_details.py: the detail model (GNN/model.DetailGNN) -> GNN/models/v2b
    evaluate      GNN/eval_details.py: against uniformly random details, today's details and gradient boosting on
                  the features alone, on the validation logs' mutations -> GNN/models/v2b/offline_details.md
    export        GNN/export.py: GNN/models/v2b/weights.npz (checked against PyTorch)
    convergence   tests/convergence/run_convergence.py on the 6 validation logs, 22 seeds, in one job: gnn_v1_fast,
                  gnn_v2b, the control gnn_v2b_uniform (GNN v1's actions, details uniformly random from the same
                  candidates) and gnn_v2b_share30 (GNN v2b with 30 % of the draws a move or a removal: GNN v1
                  rarely picks them) -> GNN/results/v2b_convergence
    validation    tests/validation/run_validation.py, the same four with the stagnation stop and the pm4py
                  metrics (F1) -> GNN/results/v2b_validation
The benchmark logs are not used (they are the test set: only for the final GNN v2).

Needs: Numba, PyTorch and scikit-learn (pip install numba -r GNN/requirements-train.txt), GNN/models/v1_tree, the
version folders GNN/versions/gnn_v1_fast, gnn_v2b, gnn_v2b_uniform and gnn_v2b_share30, and the training and validation logs
(GNN/GNN_training/event_logs). Every step is resumable: run the same command again after a stop; finished steps are
skipped (train: when GNN/models/v2b/model.pt exists; --retrain to train again). --steps runs only some steps;
--dry-run prints the commands.

Usage (from the repository root; UCloud 48 vCPUs):
    python GNN/run_v2b.py --memory-gb 280
"""
import argparse
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
STEPS = ["record", "record_val", "samples", "train", "evaluate", "export", "convergence", "validation"]
VAL_LOGS = ["BPIC15_1f", "BPIC15_2f", "BPIC15_4f", "BPIC15_5f", "Receipt", "HospBilling"]
VERSIONS = ["gnn_v1_fast", "gnn_v2b", "gnn_v2b_uniform", "gnn_v2b_share30"]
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


def main():
    ap = argparse.ArgumentParser(description="GNN v2b: GNN v1's mutations with chosen details.")
    ap.add_argument("--steps", nargs="+", choices=STEPS, default=STEPS)
    ap.add_argument("--memory-gb", type=float, default=0, help="memory to plan with (default: the job's limit)")
    ap.add_argument("--memory-share", type=float, default=1.0, help="share of it the test runs may use (1.0)")
    ap.add_argument("--workers", type=int, default=0, help="runs at the same time (default: all cores)")
    ap.add_argument("--seeds", type=int, default=22, help="seeds of the convergence and validation tests (22)")
    ap.add_argument("--retrain", action="store_true", help="train v2b again even if GNN/models/v2b/model.pt exists")
    ap.add_argument("--dry-run", action="store_true", help="only print the commands")
    args = ap.parse_args()
    global DRY_RUN
    DRY_RUN = args.dry_run
    py = sys.executable
    mem = ["--memory-gb", str(args.memory_gb)] if args.memory_gb else []
    workers = ["--workers", str(args.workers)] if args.workers else []

    # everything a later step needs, checked before the first (long) one starts
    sys.path.insert(0, ROOT)
    problems = []
    from src.gnn import fast
    if not fast.AVAILABLE:
        problems.append("Numba is not installed (pip install numba), or GTM_GNN_NUMBA=0 is set")
    if {"train", "evaluate", "export"} & set(args.steps):
        try:
            import torch  # noqa: F401
            import sklearn  # noqa: F401
        except ImportError:
            problems.append("PyTorch and scikit-learn are needed for train / evaluate / export: "
                            "pip install -r GNN/requirements-train.txt")
    if not exists("GNN", "models", "v1_tree", "weights.npz"):
        problems.append("missing GNN/models/v1_tree/weights.npz (GNN v1)")
    if {"convergence", "validation"} & set(args.steps):
        for v in VERSIONS:
            if not exists("GNN", "versions", v, "best_parameters_bo.csv"):
                problems.append(f"missing GNN/versions/{v}/best_parameters_bo.csv (upload the folder "
                                f"GNN/versions/{v})")
    if "record" in args.steps and not exists("GNN", "GNN_training", "event_logs", "training", "logs.csv"):
        problems.append("missing the training logs (GNN/GNN_training/event_logs/training/logs.csv)")
    if problems and not args.dry_run:
        sys.exit("cannot start:\n  - " + "\n  - ".join(problems))

    if "record" in args.steps:
        run([py, "GNN/record_details.py", "--dataset", "v2b"] + mem + workers,
            "record v2b (training logs: details of GNN v1's moves and removals)")
    if "record_val" in args.steps:
        run([py, "GNN/record_details.py", "--set", "validation", "--dataset", "v2b_val", "--items", "150",
             "--label-seconds", "900"] + mem + workers, "record v2b_val (validation logs)")
    if "samples" in args.steps:
        for d in ("v2b", "v2b_val"):
            run([py, "GNN/dataset_details.py", "--dataset", d] + workers, f"samples of {d}")
    if "train" in args.steps:
        if exists("GNN", "models", "v2b", "model.pt") and not args.retrain:
            print("\ntrain: GNN/models/v2b/model.pt exists (--retrain to train again)", flush=True)
        else:
            run([py, "GNN/train_details.py", "--train", "v2b", "--val", "v2b_val", "--name", "v2b"], "train v2b")
    if "evaluate" in args.steps:
        run([py, "GNN/eval_details.py", "--models", "v2b", "--train", "v2b", "--val", "v2b_val"],
            "offline evaluation of v2b")
    if "export" in args.steps:
        run([py, "GNN/export.py", "--models", "v2b", "--check", "v2b_val"], "export v2b")
    common = ["--log-set", "validation", "--logs", *VAL_LOGS, "--seeds", str(args.seeds), "--memory-share",
              str(args.memory_share), "--versions", *[f"{v}=GNN/versions/{v}" for v in VERSIONS]] + mem + workers
    if exists(MEMORY_FROM):
        common += ["--memory-from", MEMORY_FROM]
    if {"convergence", "validation"} & set(args.steps) and not exists("GNN", "models", "v2b", "weights.npz") \
            and not args.dry_run:
        sys.exit("missing GNN/models/v2b/weights.npz: run the export step first")
    if "convergence" in args.steps:
        run([py, "tests/convergence/run_convergence.py", "--out-dir", "GNN/results/v2b_convergence"] + common,
            "convergence test on the validation logs")
    if "validation" in args.steps:
        run([py, "tests/validation/run_validation.py", "--skip-rules", "--out-dir", "GNN/results/v2b_validation"]
            + common, "validation runs (F1)")
    print("\nDone. Results: GNN/data/v2b/summary.md and GNN/data/v2b_val/summary.md (the room on GNN v1's "
          "mutations), GNN/models/v2b/offline_details.md, GNN/results/v2b_convergence (convergence_paired.md, "
          "convergence_summary.md, gnn_summary.md) and GNN/results/v2b_validation (stats.md)", flush=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nStopped: run the same command again to continue.")
