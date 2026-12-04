"""GNN v2b2 (claude/gnn_v2_plan.md, after GNN v2b's test): a better detail model, an action model that knows what a
move or a removal with chosen details is worth, and other shares of moves and removals. Every step in one command on
UCloud:

    record          GNN/record_details.py --dataset v2b2: a second detail recording on the training logs (seeds from
                    5000, 150 mutations per run, 8 seeds for the real and tuning logs), the runs choosing as GNN v2b
                    with 30 % moves and removals (GNN v1 + the detail model v2b), so the trees are those v2b reaches
    samples         GNN/dataset_details.py for v2b, v2b2 and v2b_val (the ones there are kept)
    train_detail    GNN/train_details.py: the detail model v2b2 on v2b + v2b2 (about 3x v2b's data), the encoder
                    started from GNN v1's (v1_tree), a moving average of the weights (--ema 0.995), up to 60 epochs
                    with patience 15
    eval_detail     GNN/eval_details.py: v2b2 against v2b and the baselines on v2b_val
    export_detail   GNN/export.py: GNN/models/v2b2/weights.npz
    record_v1       GNN v1's recordings (GNN/data/v1, v1_val; the run files are not in git): runs whose file is missing
    record_v1_val   are recorded with v1's settings (GNN/record.py: random mutations, seeds from 1000; validation: dense
                    labels every 5th generation, 600 s); with all files there, nothing is recorded. Without any, ~13
                    CPU-hours (~20-30 min on 48 vCPUs) + ~20 min
    relabel         GNN/relabel_details.py: GNN v1's recordings (GNN/data/v1, v1_val) with every move and removal
                    labelled with v2b2's details (3 tries each, as GTM draws them) -> GNN/data/v1d, v1d_val
    graphs          GNN/dataset.py for v1d and v1d_val (graphs f1, as GNN v1)
    train_head      GNN/train.py: the action model v1d_tree (v1_tree's recipe: tree only, the same settings) on v1d
    eval_head       GNN/eval_offline.py: v1d_tree against v1_tree on v1d_val (offline_v1d_val.md)
    export_head     GNN/export.py: GNN/models/v1d_tree/weights.npz
    convergence     tests/convergence/run_convergence.py on the 6 validation logs, 22 seeds, seven versions in one job:
                    gnn_v1_fast, gnn_v2b_share30 (GNN v2b's best so far), gnn_v2b2_s30 / s50 / s70 (GNN v1's actions,
                    v2b2's details, 30 / 50 / 70 % moves and removals), gnn_v2b2 (GNN v2b2: the action model v1d_tree,
                    v2b2's details, no share; called gnn_v2b2_head in the first results) and gnn_v2b2_head_s30 (the
                    same with 30 %) -> GNN/results/v2b2_convergence
    validation      tests/validation/run_validation.py, the same seven with the stagnation stop and the pm4py
                    metrics (F1) -> GNN/results/v2b2_validation
The benchmark logs are not used (they are the test set: only for the final GNN v2).

Needs: Numba, PyTorch and scikit-learn; GNN/models/v1_tree (weights.npz and model.pt) and GNN/models/v2b (weights.npz);
GNN v2b's detail recordings GNN/data/v2b and v2b_val (GNN/run_v2b.py); the version folders; the training and
validation logs. Every
step is resumable; finished steps are skipped (the trainings: when the model.pt exists; --retrain to train again).
--steps runs only some steps; --dry-run prints the commands.

Usage (from the repository root; UCloud 48 vCPUs):
    python GNN/run_v2b2.py --memory-gb 280
"""
import argparse
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
STEPS = ["record", "samples", "train_detail", "eval_detail", "export_detail", "record_v1", "record_v1_val", "relabel",
         "graphs", "train_head", "eval_head", "export_head", "convergence", "validation"]
# GNN v1's recordings, as they were made (GNN/README.md, phases 2 and 3): record.py's defaults; validation denser
V1_RECORD = {"v1": [], "v1_val": ["--set", "validation", "--dense-every", "5", "--dense-seconds", "600"]}
VAL_LOGS = ["BPIC15_1f", "BPIC15_2f", "BPIC15_4f", "BPIC15_5f", "Receipt", "HospBilling"]
VERSIONS = ["gnn_v1_fast", "gnn_v2b_share30", "gnn_v2b2_s30", "gnn_v2b2_s50", "gnn_v2b2_s70", "gnn_v2b2",
            "gnn_v2b2_head_s30"]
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


def has_files(folder, ext):
    path = os.path.join(ROOT, folder)
    return os.path.isdir(path) and any(f.endswith(ext) for f in os.listdir(path))


def main():
    ap = argparse.ArgumentParser(description="GNN v2b2: a better detail model, a retrained action model, shares.")
    ap.add_argument("--steps", nargs="+", choices=STEPS, default=STEPS)
    ap.add_argument("--memory-gb", type=float, default=0, help="memory to plan with (default: the job's limit)")
    ap.add_argument("--memory-share", type=float, default=1.0, help="share of it the test runs may use (1.0)")
    ap.add_argument("--workers", type=int, default=0, help="runs at the same time (default: all cores)")
    ap.add_argument("--seeds", type=int, default=22, help="seeds of the convergence and validation tests (22)")
    ap.add_argument("--retrain", action="store_true", help="train the two models again even if their model.pt exist")
    ap.add_argument("--dry-run", action="store_true", help="only print the commands")
    args = ap.parse_args()
    global DRY_RUN
    DRY_RUN = args.dry_run
    py = sys.executable
    mem = ["--memory-gb", str(args.memory_gb)] if args.memory_gb else []
    workers = ["--workers", str(args.workers)] if args.workers else []
    steps = set(args.steps)

    # everything a later step needs, checked before the first (long) one starts
    sys.path.insert(0, ROOT)
    problems = []
    from src.gnn import fast
    if not fast.AVAILABLE:
        problems.append("Numba is not installed (pip install numba), or GTM_GNN_NUMBA=0 is set")
    if steps & {"train_detail", "eval_detail", "export_detail", "train_head", "eval_head", "export_head"}:
        try:
            import torch  # noqa: F401
            import sklearn  # noqa: F401
        except ImportError:
            problems.append("PyTorch and scikit-learn are needed: pip install -r GNN/requirements-train.txt")
    for f in ("weights.npz", "model.pt"):
        if not exists("GNN", "models", "v1_tree", f):
            problems.append(f"missing GNN/models/v1_tree/{f} (GNN v1)")
    if "record" in steps and not exists("GNN", "models", "v2b", "weights.npz"):
        problems.append("missing GNN/models/v2b/weights.npz (GNN v2b's detail model, GNN/run_v2b.py)")
    if "record" in steps and not exists("GNN", "GNN_training", "event_logs", "training", "logs.csv"):
        problems.append("missing the training logs (GNN/GNN_training/event_logs/training/logs.csv)")
    if steps & {"samples", "train_detail"}:
        for d in ("v2b", "v2b_val"):
            if not (has_files(f"GNN/data/{d}/details", ".jsonl.gz") or has_files(f"GNN/data/{d}/samples_d1",
                                                                                   ".npz")):
                problems.append(f"missing GNN/data/{d} (GNN v2b's detail recordings, GNN/run_v2b.py)")
    if "relabel" in steps:
        for d in V1_RECORD:
            if f"record_{d}" not in steps and not has_files(f"GNN/data/{d}/runs", ".jsonl.gz"):
                problems.append(f"missing GNN/data/{d}/runs (GNN v1's recordings; the step record_{d} records them)")
    if steps & {"record_v1", "record_v1_val"} and not exists("GNN", "GNN_training", "event_logs", "training",
                                                               "logs.csv"):
        problems.append("missing the training logs (GNN/GNN_training/event_logs/training/logs.csv)")
    if steps & {"convergence", "validation"}:
        for v in VERSIONS:
            if not exists("GNN", "versions", v, "best_parameters_bo.csv"):
                problems.append(f"missing GNN/versions/{v}/best_parameters_bo.csv (upload the folder)")
    if problems and not args.dry_run:
        sys.exit("cannot start:\n  - " + "\n  - ".join(problems))

    if "record" in steps:
        run([py, "GNN/record_details.py", "--dataset", "v2b2", "--seed-start", "5000", "--items", "150",
             "--seeds-real", "8", "--detail-model", "GNN/models/v2b/weights.npz", "--detail-share", "0.3"]
            + mem + workers, "record v2b2 (training logs, runs choosing as GNN v2b with 30 % moves and removals)")
    if "samples" in steps:
        for d in ("v2b", "v2b2", "v2b_val"):
            run([py, "GNN/dataset_details.py", "--dataset", d] + workers, f"samples of {d}")
    if "train_detail" in steps:
        if exists("GNN", "models", "v2b2", "model.pt") and not args.retrain:
            print("\ntrain_detail: GNN/models/v2b2/model.pt exists (--retrain to train again)", flush=True)
        else:
            run([py, "GNN/train_details.py", "--train", "v2b", "v2b2", "--val", "v2b_val", "--name", "v2b2",
                 "--init-encoder", "v1_tree", "--ema", "0.995", "--epochs", "60", "--steps", "400", "--patience",
                 "15"], "train the detail model v2b2")
    if "eval_detail" in steps:
        run([py, "GNN/eval_details.py", "--models", "v2b2", "v2b", "--train", "v2b", "v2b2", "--val", "v2b_val"],
            "offline evaluation of v2b2 (and v2b)")
    if "export_detail" in steps:
        run([py, "GNN/export.py", "--models", "v2b2", "--check", "v2b_val"], "export v2b2")
    if steps & {"relabel", "convergence", "validation"} and not exists("GNN", "models", "v2b2", "weights.npz") \
            and not args.dry_run:
        sys.exit("missing GNN/models/v2b2/weights.npz: run the export_detail step first")
    for d, extra in V1_RECORD.items():
        if f"record_{d}" in steps:
            run([py, "GNN/record.py", "--dataset", d] + extra + mem + workers,
                f"GNN v1's recording {d} (only the runs whose file is missing)")
    if "relabel" in steps:
        for src, dst in (("v1", "v1d"), ("v1_val", "v1d_val")):
            run([py, "GNN/relabel_details.py", "--source", src, "--dataset", dst, "--detail-model",
                 "GNN/models/v2b2/weights.npz"] + workers, f"relabel {src} -> {dst}")
    if "graphs" in steps:
        for d in ("v1d", "v1d_val"):
            run([py, "GNN/dataset.py", "--dataset", d] + workers, f"graphs of {d}")
    if "train_head" in steps:
        if exists("GNN", "models", "v1d_tree", "model.pt") and not args.retrain:
            print("\ntrain_head: GNN/models/v1d_tree/model.pt exists (--retrain to train again)", flush=True)
        else:
            run([py, "GNN/train.py", "--train", "v1d", "--val", "v1d_val", "--name", "v1d_tree", "--tree-only"],
                "train the action model v1d_tree")
    if "eval_head" in steps:
        run([py, "GNN/eval_offline.py", "--models", "v1d_tree", "v1_tree", "--train", "v1d", "--val", "v1d_val",
             "--tag", "v1d_val"], "offline evaluation of v1d_tree (and v1_tree) on v1d_val")
    if "export_head" in steps:
        run([py, "GNN/export.py", "--models", "v1d_tree", "--check", "v1d_val"], "export v1d_tree")
    common = ["--log-set", "validation", "--logs", *VAL_LOGS, "--seeds", str(args.seeds), "--memory-share",
              str(args.memory_share), "--versions", *[f"{v}=GNN/versions/{v}" for v in VERSIONS]] + mem + workers
    if exists(MEMORY_FROM):
        common += ["--memory-from", MEMORY_FROM]
    if steps & {"convergence", "validation"} and not exists("GNN", "models", "v1d_tree", "weights.npz") \
            and not args.dry_run:
        sys.exit("missing GNN/models/v1d_tree/weights.npz: run the export_head step first")
    if "convergence" in steps:
        run([py, "tests/convergence/run_convergence.py", "--out-dir", "GNN/results/v2b2_convergence"] + common,
            "convergence test on the validation logs")
    if "validation" in steps:
        run([py, "tests/validation/run_validation.py", "--skip-rules", "--out-dir", "GNN/results/v2b2_validation"]
            + common, "validation runs (F1)")
    print("\nDone. Results: GNN/data/v2b2/summary.md, GNN/models/v2b2/offline_details.md and history.csv, "
          "GNN/data/v1d/relabel_summary.md and v1d_val/relabel_summary.md, GNN/models/v1d_tree/offline_v1d_val.md and "
          "history.csv, GNN/results/v2b2_convergence (convergence_paired.md, convergence_summary.md, gnn_summary.md) "
          "and GNN/results/v2b2_validation (stats.md)", flush=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nStopped: run the same command again to continue.")
