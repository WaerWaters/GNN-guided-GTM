"""The final comparison: the GTM paper's published GTM against ours, each with and without our GNN (GNN v3), with
the benchmark and the convergence test, four versions in one job each.

    original      the GTM paper's published code with its hyperparameters (tests/original_gtm, GNN/versions/original):
                  its filter (a share of the most frequent variants), 30 trees, crossover in every tournament,
                  duplicates allowed; unchanged, including its validity check (at most 20 nodes per subtree) and
                  its tau counting; it returns its best tree on its filtered log
    original_gnn  the same with GNN v3's mutation choice (GNN/versions/original_gnn_v3;
                  tests/original_gtm/original.GNNTournamentMutator): v1d_tree + detail model v2b2, always two mutations
                  per mutated child, the second chosen with the second-step detail model v3d. The final choice on the
                  full log is part of our GTM, not of the GNN, so it is not added here
    ours          our GTM without the GNN: the baseline with the final choice on the full log and the fast
                  evaluation (GNN/versions/baseline_full_fast)
    ours_gnn      our GTM with the GNN: GNN v3 with the fast evaluation (GNN/versions/gnn_v3_fast)
ours and ours_gnn differ only by the GNN (its models, two mutations, the second-step detail model), and so do original
and original_gnn.

The fast evaluation is part of our GTM: each tree's Petri net for the replay is built straight from the tree instead
of through pm4py (the direct evaluation, src/TreeNet.py, README "Direct evaluation") and replayed by our own replay
(src/FastReplay, README "Fast replay"): the same scores to the last bit, runs 2-10x faster. The paper's GTM keeps its
own evaluation code (as published), with and without the GNN. --evaluation direct runs the second job again (the
direct evaluation with FastTokenBasedReplay: baseline_full_direct, gnn_v3_direct, GNN/results/final_original_direct_*),
--evaluation usual the first (baseline_full, gnn_v3, GNN/results/final_original_benchmark and _convergence).

Every final tree is scored the same way (our objective on the full log, pm4py metrics), 22 seeds. Each run has no
time limit and stops after 50 generations without improvement; the test scripts write the whole runs to
<folder>_no_limit and the same runs stopped at 60 s to <folder> (tests/README.md). Paired tests: every version
against original, ours_gnn against ours (the GNN in our GTM) and against original_gnn (our GTM changes, both with the
GNN), and original_gnn against ours (the GNN in the paper's GTM against our GTM without it).
    benchmark   -> GNN/results/final_original_fast_benchmark (60 s) and final_original_fast_benchmark_no_limit
    convergence -> GNN/results/final_original_fast_convergence (60 s) and final_original_fast_convergence_no_limit
With --evaluation fast the replay is checked first (tests/test_fast_replay.py: our replay against FastTokenBasedReplay,
bit for bit, with the installed packages); the job stops if it fails or FastReplay is not installed
(pip install ./src/FastReplay).

Every step is resumable: run the same command again after a stop. --steps runs only one; --dry-run prints the
commands.

Usage (from the repository root; UCloud 48 vCPUs):
    python tests/final/run_final_original_v3.py --memory-gb 280 --memory-share 1.0
"""
import argparse
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
STEPS = ["benchmark", "convergence"]
VERSIONS = {   # --evaluation: fast (our GTM with the fast evaluation), direct (the second job) or usual (the first)
    "fast": ["original=GNN/versions/original", "original_gnn=GNN/versions/original_gnn_v3",
             "ours=GNN/versions/baseline_full_fast", "ours_gnn=GNN/versions/gnn_v3_fast"],
    "direct": ["original=GNN/versions/original", "original_gnn=GNN/versions/original_gnn_v3",
               "ours=GNN/versions/baseline_full_direct", "ours_gnn=GNN/versions/gnn_v3_direct"],
    "usual": ["original=GNN/versions/original", "original_gnn=GNN/versions/original_gnn_v3",
              "ours=GNN/versions/baseline_full", "ours_gnn=GNN/versions/gnn_v3"],
}
PAIRS = ["ours:ours_gnn", "original_gnn:ours_gnn", "ours:original_gnn"]   # besides every version against original
MODELS = ["v1d_tree", "v2b2", "v3d"]   # GNN v3's weights (GNN/export.py)
# the logs' measured memory peaks: an earlier job with these four kinds of runs, else the first-population benchmark
MEMORY_FROM = ["GNN/results/final_original_direct_benchmark/table_runs.csv",
               "GNN/results/final_original_benchmark/table_runs.csv",
               "GNN/results/original_vs_ours_benchmark/table_runs.csv",
               "tests/final/results_benchmark_first_population/table_runs.csv"]
OUT = {
    "fast": {"benchmark": "GNN/results/final_original_fast_benchmark",
             "convergence": "GNN/results/final_original_fast_convergence"},
    "direct": {"benchmark": "GNN/results/final_original_direct_benchmark",
               "convergence": "GNN/results/final_original_direct_convergence"},
    "usual": {"benchmark": "GNN/results/final_original_benchmark",
              "convergence": "GNN/results/final_original_convergence"},
}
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


def main():
    ap = argparse.ArgumentParser(description="The GTM paper's GTM against ours, with and without GNN v3.")
    ap.add_argument("--steps", nargs="+", choices=STEPS, default=STEPS)
    ap.add_argument("--seeds", type=int, default=22, help="seeds per log and version (default 22)")
    ap.add_argument("--workers", type=int, default=0, help="runs at the same time (default: all cores)")
    ap.add_argument("--memory-gb", type=float, default=0, help="memory to plan with (default: the job's limit)")
    ap.add_argument("--memory-share", type=float, default=0.8, help="share of it the runs may use (default 0.8)")
    ap.add_argument("--evaluation", choices=["fast", "direct", "usual"], default="fast",
                    help="our GTM's evaluation: fast (default; new results folders), direct (the second job) or "
                         "usual (the first job)")
    ap.add_argument("--dry-run", action="store_true", help="only print the commands")
    args = ap.parse_args()
    global DRY_RUN
    DRY_RUN = args.dry_run
    versions, out = VERSIONS[args.evaluation], OUT[args.evaluation]
    for spec in versions:
        folder = spec.split("=", 1)[1]
        if not os.path.exists(os.path.join(ROOT, folder, "best_parameters_bo.csv")):
            sys.exit(f"missing {folder}/best_parameters_bo.csv")
    for model in MODELS:
        weights = os.path.join(ROOT, "GNN", "models", model, "weights.npz")
        if not os.path.exists(weights) and not args.dry_run:
            sys.exit(f"missing the GNN's weights {weights} (GNN/export.py)")
    py = sys.executable
    if args.evaluation == "fast":   # our replay must be installed and give FastTokenBasedReplay's scores here
        try:
            import FastReplay  # noqa: F401
        except ImportError:
            sys.exit("FastReplay is not installed: pip install ./src/FastReplay")
        run([py, "-m", "unittest", "tests.test_fast_replay"], "check of the fast replay")
    common = ["--seeds", str(args.seeds), "--memory-gb", str(args.memory_gb), "--memory-share", str(args.memory_share),
              "--versions", *versions, "--pairs", *PAIRS]
    if args.workers:
        common += ["--workers", str(args.workers)]
    memory_from = next((f for f in MEMORY_FROM if os.path.exists(os.path.join(ROOT, f))), None)
    if memory_from:
        common += ["--memory-from", memory_from]
    if "benchmark" in args.steps:
        run([py, "tests/validation/run_validation.py", "--log-set", "benchmark", "--skip-rules", "--out-dir",
             out["benchmark"]] + common, "benchmark")
    if "convergence" in args.steps:
        run([py, "tests/convergence/run_convergence.py", "--out-dir", out["convergence"]] + common, "convergence test")
    print(f"\nDone. Results: {out['benchmark']} (stats.md, table_summary_*.md) and {out['convergence']} "
          "(convergence_paired.md, convergence_summary.md, figures): the runs stopped at 60 s; the whole runs (no time "
          "limit) in the same folders with _no_limit", flush=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nStopped: run the same command again to continue.")
