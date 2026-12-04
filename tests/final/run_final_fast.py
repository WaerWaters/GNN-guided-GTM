"""GNN v1 with the compiled GNN code (src/gnn/fast.py: Numba) against GNN v1's results from before: the benchmark and
the convergence test, the new runs paired seed by seed with the runs of the 4-way comparison (3 Dec 2026,
tests/final/run_final_original.py), which ran GNN v1 with the NumPy code. Only these two versions:

    gnn_v1        GNN v1 as it ran in the 4-way comparison (its ours_gnn runs; NumPy code)      taken from the results
    gnn_v1_fast   GNN v1 with the compiled code (GNN/versions/gnn_v1_fast: the same settings)  run now

The two runs of a pair are in different jobs, so they can differ by the machine as well as by the code; the GNN's
share of the run time (gnn_summary.md) is measured inside each run and depends little on the machine.

The old runs are copied (with the version renamed) from GNN/results/original_vs_ours_benchmark and
original_vs_ours_convergence into the new result folders before anything runs, so the test scripts treat them as
done and run only gnn_v1_fast. Same settings as the 4-way job: 10 benchmark logs, seeds 0-21, 60 s, stagnation 50 in
the benchmark, the full 60 s in the convergence test.
    benchmark   -> GNN/results/fast_benchmark     (stats.md: gnn_v1_fast against gnn_v1; gnn_summary.md)
    convergence -> GNN/results/fast_convergence   (convergence_paired.md, convergence_summary.md, gnn_summary.md)

Needs Numba (pip install numba); the script stops without it, since gnn_v1_fast would then run the NumPy code.
Every step is resumable: run the same command again after a stop. --steps runs only one; --dry-run prints the
commands.

Usage (from the repository root; UCloud 48 vCPUs, as the 4-way job):
    python tests/final/run_final_fast.py --memory-gb 280 --memory-share 1.0
"""
import argparse
import csv
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
STEPS = ["benchmark", "convergence"]
# step -> (the 4-way job's results, the new results, the runs file, the script)
TESTS = {
    "benchmark": ("GNN/results/original_vs_ours_benchmark", "GNN/results/fast_benchmark", "table_runs.csv",
                  "tests/validation/run_validation.py"),
    "convergence": ("GNN/results/original_vs_ours_convergence", "GNN/results/fast_convergence",
                    "convergence_points.csv", "tests/convergence/run_convergence.py"),
}
OLD = {"ours_gnn": "gnn_v1"}   # version in the 4-way job -> name here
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


def copy_old_runs(src_dir, dst_dir, runs_file):
    """The 4-way job's runs of GNN v1 (and its chooser statistics) into the new folder, with the version renamed; only
    once (a folder that has its runs file already is left as it is)."""
    dst_runs = os.path.join(ROOT, dst_dir, runs_file)
    if os.path.exists(dst_runs):
        return
    for name in (runs_file, "gnn_stats.csv"):
        src = os.path.join(ROOT, src_dir, name)
        if not os.path.exists(src):
            if name == runs_file:
                sys.exit(f"missing {src}: the 4-way comparison's results are needed")
            continue
        with open(src, newline="") as fh:
            reader = csv.DictReader(fh)
            fields = reader.fieldnames
            rows = [dict(r, version=OLD[r["version"]]) for r in reader if r["version"] in OLD]
        if DRY_RUN:
            print(f"would copy {len(rows)} rows of {src} to {os.path.join(dst_dir, name)}")
            continue
        os.makedirs(os.path.join(ROOT, dst_dir), exist_ok=True)
        tmp = os.path.join(ROOT, dst_dir, name + ".tmp")
        with open(tmp, "w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
        os.replace(tmp, os.path.join(ROOT, dst_dir, name))
        print(f"copied {len(rows)} rows of {src_dir}/{name} ({', '.join(f'{a} as {b}' for a, b in OLD.items())})")


def main():
    ap = argparse.ArgumentParser(description="GNN v1 with the compiled code against GNN v1's earlier runs.")
    ap.add_argument("--steps", nargs="+", choices=STEPS, default=STEPS)
    ap.add_argument("--workers", type=int, default=0, help="runs at the same time (default: all cores)")
    ap.add_argument("--memory-gb", type=float, default=0, help="memory to plan with (default: the job's limit)")
    ap.add_argument("--memory-share", type=float, default=0.8, help="share of it the runs may use (default 0.8)")
    ap.add_argument("--dry-run", action="store_true", help="only print the commands")
    args = ap.parse_args()
    global DRY_RUN
    DRY_RUN = args.dry_run

    sys.path.insert(0, ROOT)
    from src.gnn import fast
    if not fast.AVAILABLE and not args.dry_run:
        sys.exit("Numba is not installed (pip install numba), or GTM_GNN_NUMBA=0 is set: gnn_v1_fast would run the "
                 "NumPy code")
    if not os.path.exists(os.path.join(ROOT, "GNN", "models", "v1_tree", "weights.npz")) and not args.dry_run:
        sys.exit("missing GNN/models/v1_tree/weights.npz")
    if not args.dry_run:
        t0 = time.time()
        fast.warm_up()   # compile once here, so the runs load the kernels from the disk cache
        print(f"compiled GNN code ready ({time.time() - t0:.1f} s)", flush=True)

    versions = ["gnn_v1=GNN/versions/gnn_tree_t01", "gnn_v1_fast=GNN/versions/gnn_v1_fast"]   # gnn_v1 first: the base
    py = sys.executable
    common = ["--seeds", "22", "--memory-gb", str(args.memory_gb), "--memory-share", str(args.memory_share),
              "--versions", *versions]
    if args.workers:
        common += ["--workers", str(args.workers)]
    if os.path.exists(os.path.join(ROOT, MEMORY_FROM)):
        common += ["--memory-from", MEMORY_FROM]
    for step in args.steps:
        src_dir, dst_dir, runs_file, script = TESTS[step]
        copy_old_runs(src_dir, dst_dir, runs_file)
        extra = ["--log-set", "benchmark", "--skip-rules"] if step == "benchmark" else []
        run([py, script, *extra, "--out-dir", dst_dir] + common, step)
    print("\nDone. Results: GNN/results/fast_benchmark (stats.md, table_summary_*.md, gnn_summary.md) and "
          "GNN/results/fast_convergence (convergence_paired.md, convergence_summary.md, gnn_summary.md)", flush=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nStopped: run the same command again to continue.")
