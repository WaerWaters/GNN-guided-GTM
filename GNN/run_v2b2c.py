"""GNN v2b2c: GNN v2b2 with both of its models trained on labels judged on the full log L as well as on L_f
(GNN/judge_on_l.py): a mutation only counts as good when it improves the tree on L_f (GTM, which selects on L_f, keeps
the child) without making it worse on L. GTM itself is unchanged. Every step in one command on UCloud:

    judge_details   GNN/judge_on_l.py --format details: GNN v2b2's detail recordings v2b, v2b2 and v2b_val judged
                    on L -> GNN/data/v2bl, v2b2l, v2bl_val
    samples         GNN/dataset_details.py for them (and v2b_val, for the comparison on L_f)
    train_detail    GNN/train_details.py: the detail model v2b2c, v2b2's recipe (encoder from v1_tree, --ema 0.995,
                    60 epochs x 400 steps, patience 15) on the judged data
    eval_detail     GNN/eval_details.py: v2b2c against v2b2 on the judged validation data (offline_details_l.md) and
                    on L_f alone (offline_details_lf.md)
    export_detail   GNN/export.py: GNN/models/v2b2c/weights.npz
    judge_actions   GNN/judge_on_l.py --format record: GNN v2b2's action data v1d and v1d_val judged on L (each dense
                    tree's best actions tried again, moves and removals with v2b2c's details) -> GNN/data/v1dl,
                    v1dl_val
    graphs          GNN/dataset.py for v1dl and v1dl_val
    train_head      GNN/train.py: the action model v1dc_tree (v1_tree's recipe) on v1dl
    eval_head       GNN/eval_offline.py: v1dc_tree against v1d_tree on v1dl_val (offline_v1dl_val.md)
    export_head     GNN/export.py: GNN/models/v1dc_tree/weights.npz
    convergence     tests/convergence/run_convergence.py on the 6 validation logs, 22 seeds, five versions in one job:
                    gnn_v1_fast, gnn_v2b2, gnn_v2b2c and its two halves gnn_v2b2c_action (only the action model
                    judged on L) and gnn_v2b2c_detail (only the detail model) -> GNN/results/v2b2c_convergence
    validation      tests/validation/run_validation.py, the same five with the stagnation stop and the pm4py
                    metrics (F1 on the full log) -> GNN/results/v2b2c_validation
The benchmark logs are not used (they are the test set: only for the final GNN v2).

Needs: Numba, PyTorch and scikit-learn; GNN/models/v1_tree (weights.npz, model.pt), v1d_tree and v2b2 (weights.npz,
model.pt; GNN/run_v2b2.py); the recordings GNN/data/v2b, v2b2, v2b_val (details) and v1d, v1d_val (runs); the version
folders; the training and validation logs (L is read from them). Every step is resumable; finished steps are skipped
(the trainings: when the model.pt exists; --retrain to train again). --steps runs only some steps; --dry-run prints
the commands.

Usage (from the repository root; UCloud 48 vCPUs):
    python GNN/run_v2b2c.py --memory-gb 280
"""
import argparse
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
STEPS = ["judge_details", "samples", "train_detail", "eval_detail", "export_detail", "judge_actions", "graphs",
         "train_head", "eval_head", "export_head", "convergence", "validation"]
VAL_LOGS = ["BPIC15_1f", "BPIC15_2f", "BPIC15_4f", "BPIC15_5f", "Receipt", "HospBilling"]
VERSIONS = ["gnn_v1_fast", "gnn_v2b2", "gnn_v2b2c", "gnn_v2b2c_action", "gnn_v2b2c_detail"]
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
    ap = argparse.ArgumentParser(description="GNN v2b2c: GNN v2b2 judged on the full log.")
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
    for m, files in (("v1_tree", ("weights.npz", "model.pt")), ("v1d_tree", ("weights.npz", "model.pt")),
                     ("v2b2", ("weights.npz", "model.pt"))):
        for f in files:
            if not exists("GNN", "models", m, f):
                problems.append(f"missing GNN/models/{m}/{f} (GNN/run_v2b2.py made it)")
    if "judge_details" in steps:
        for d in ("v2b", "v2b2", "v2b_val"):
            if not has_files(f"GNN/data/{d}/details", ".jsonl.gz"):
                problems.append(f"missing GNN/data/{d}/details (GNN v2b2's detail recordings)")
    if "judge_actions" in steps:
        for d in ("v1d", "v1d_val"):
            if not has_files(f"GNN/data/{d}/runs", ".jsonl.gz"):
                problems.append(f"missing GNN/data/{d}/runs (GNN/run_v2b2.py's relabel step made it)")
    if steps & {"judge_details", "judge_actions"}:
        if not exists("GNN", "GNN_training", "event_logs", "training", "logs.csv"):
            problems.append("missing the training logs (GNN/GNN_training/event_logs/training/logs.csv): L is read "
                            "from them")
    if steps & {"convergence", "validation"}:
        for v in VERSIONS:
            if not exists("GNN", "versions", v, "best_parameters_bo.csv"):
                problems.append(f"missing GNN/versions/{v}/best_parameters_bo.csv (upload the folder)")
    if problems and not args.dry_run:
        sys.exit("cannot start:\n  - " + "\n  - ".join(problems))

    if "judge_details" in steps:
        for src, dst in (("v2b", "v2bl"), ("v2b2", "v2b2l"), ("v2b_val", "v2bl_val")):
            run([py, "GNN/judge_on_l.py", "--format", "details", "--source", src, "--dataset", dst] + workers,
                f"judge {src} on L -> {dst}")
    if "samples" in steps:
        for d in ("v2bl", "v2b2l", "v2bl_val", "v2b_val"):
            run([py, "GNN/dataset_details.py", "--dataset", d] + workers, f"samples of {d}")
    if "train_detail" in steps:
        if exists("GNN", "models", "v2b2c", "model.pt") and not args.retrain:
            print("\ntrain_detail: GNN/models/v2b2c/model.pt exists (--retrain to train again)", flush=True)
        else:
            run([py, "GNN/train_details.py", "--train", "v2bl", "v2b2l", "--val", "v2bl_val", "--name", "v2b2c",
                 "--init-encoder", "v1_tree", "--ema", "0.995", "--epochs", "60", "--steps", "400", "--patience",
                 "15"], "train the detail model v2b2c")
    if "eval_detail" in steps:
        run([py, "GNN/eval_details.py", "--models", "v2b2c", "v2b2", "--train", "v2bl", "v2b2l", "--val", "v2bl_val",
             "--tag", "l"], "offline evaluation of v2b2c on the judged validation data")
        run([py, "GNN/eval_details.py", "--models", "v2b2c", "v2b2", "--train", "v2bl", "v2b2l", "--val", "v2b_val",
             "--tag", "lf"], "offline evaluation of v2b2c on L_f alone")
    if "export_detail" in steps:
        run([py, "GNN/export.py", "--models", "v2b2c", "--check", "v2bl_val"], "export v2b2c")
    if steps & {"judge_actions", "convergence", "validation"} and not exists("GNN", "models", "v2b2c",
                                                                              "weights.npz") and not args.dry_run:
        sys.exit("missing GNN/models/v2b2c/weights.npz: run the export_detail step first")
    if "judge_actions" in steps:
        for src, dst in (("v1d", "v1dl"), ("v1d_val", "v1dl_val")):
            run([py, "GNN/judge_on_l.py", "--format", "record", "--source", src, "--dataset", dst,
                 "--detail-model", "GNN/models/v2b2c/weights.npz"] + workers, f"judge {src} on L -> {dst}")
    if "graphs" in steps:
        for d in ("v1dl", "v1dl_val"):
            run([py, "GNN/dataset.py", "--dataset", d] + workers, f"graphs of {d}")
    if "train_head" in steps:
        if exists("GNN", "models", "v1dc_tree", "model.pt") and not args.retrain:
            print("\ntrain_head: GNN/models/v1dc_tree/model.pt exists (--retrain to train again)", flush=True)
        else:
            run([py, "GNN/train.py", "--train", "v1dl", "--val", "v1dl_val", "--name", "v1dc_tree", "--tree-only"],
                "train the action model v1dc_tree")
    if "eval_head" in steps:
        run([py, "GNN/eval_offline.py", "--models", "v1dc_tree", "v1d_tree", "--train", "v1dl", "--val", "v1dl_val",
             "--tag", "v1dl_val"], "offline evaluation of v1dc_tree (and v1d_tree) on v1dl_val")
    if "export_head" in steps:
        run([py, "GNN/export.py", "--models", "v1dc_tree", "--check", "v1dl_val"], "export v1dc_tree")
    common = ["--log-set", "validation", "--logs", *VAL_LOGS, "--seeds", str(args.seeds), "--memory-share",
              str(args.memory_share), "--versions", *[f"{v}=GNN/versions/{v}" for v in VERSIONS]] + mem + workers
    if exists(MEMORY_FROM):
        common += ["--memory-from", MEMORY_FROM]
    if steps & {"convergence", "validation"} and not exists("GNN", "models", "v1dc_tree", "weights.npz") \
            and not args.dry_run:
        sys.exit("missing GNN/models/v1dc_tree/weights.npz: run the export_head step first")
    if "convergence" in steps:
        run([py, "tests/convergence/run_convergence.py", "--out-dir", "GNN/results/v2b2c_convergence"] + common,
            "convergence test on the validation logs")
    if "validation" in steps:
        run([py, "tests/validation/run_validation.py", "--skip-rules", "--out-dir", "GNN/results/v2b2c_validation"]
            + common, "validation runs (F1)")
    print("\nDone. Results: GNN/data/v2bl/summary_l.md, v2b2l/summary_l.md, v2bl_val/summary_l.md, "
          "v1dl/summary_l.md, v1dl_val/summary_l.md (how often an improvement on L_f is worse on L), "
          "GNN/models/v2b2c/offline_details_l.md and offline_details_lf.md, GNN/models/v1dc_tree/offline_v1dl_val.md, "
          "GNN/results/v2b2c_convergence and GNN/results/v2b2c_validation", flush=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nStopped: run the same command again to continue.")
