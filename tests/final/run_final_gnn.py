"""The final tuning of GTM with the GNN, then the comparison against the old hyperparameters.

1. Tuning with the GNN (tests/smac/tune.py --space gnn -> tests/smac/results_tune_gnn): the same procedure as the
   baseline's study (SMAC, 1000 trials of one setting x one seed on the 5 tuning logs, 100 Sobol start trials, racing
   up to 6 seeds, check of the shortlist with 11 new seeds). Space (Daniel's, 3 Dec 2026): the baseline's restricted
   space with population 20-50, tournament share 0.2-1, mutation 0.6-1 and crossover 0-0.5, plus the GNN chooser's
   temperature gnn_tau (0.01-1, log) and exploration share gnn_eps (0-0.5). Model v1_tree, scope all.
2. Tuning without the GNN (tune.py --space random -> tests/smac/results_tune_random; left out with --gnn-only): the
   same ranges and procedure, GTM's random choice, the current code. The baseline's hyperparameters were tuned with an
   earlier first population (samples of the variants of L, repeats replaced; the baseline is now L_f with repeats
   kept), so part of a gain of the GNN tuning over them could be retuning for the current code. random_bo is tuned
   exactly like gnn_bo, so gnn_bo against random_bo is the GNN's effect with both tuned the same way.
3. The versions in one job per test, 22 seeds (0-21) each:
       gnn_old    GNN/versions/gnn_tree_t01: the old hyperparameters with the GNN (tau 0.1, eps 0.1); the base
       gnn_bo     tests/smac/results_tune_gnn
       baseline   tests/smac/results_lv_restricted: the old hyperparameters, GTM's random choice
       random_bo  tests/smac/results_tune_random (not with --gnn-only)
   Paired tests: every version against gnn_old, and gnn_bo against baseline and random_bo, random_bo against
   baseline.
       validation logs (BPIC15_1f/2f/4f/5f, Receipt, Hospital Billing; report only) -> GNN/results/final_validation
       benchmark (10 logs; F1 and the pm4py metrics)                                 -> GNN/results/final_benchmark
       convergence (benchmark logs, full 60 s, no stagnation stop)                 -> GNN/results/final_convergence

Every step is resumable (each script keeps its finished runs): run the same command again after a stop. --steps runs
only some steps (tune, validation, benchmark, convergence).

Usage (from the repository root; UCloud 48 vCPUs):
    python tests/final/run_final_gnn.py --memory-gb 280 --memory-share 1.0
"""
import argparse
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
STEPS = ["tune", "validation", "benchmark", "convergence"]
MEMORY_FROM = {"validation": "tests/final/results_validation_lv/table_runs.csv",
               "benchmark": "tests/final/results_benchmark_first_population/table_runs.csv"}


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
        except KeyboardInterrupt:   # the step got the same Ctrl-C: let it save its state and stop by itself
            interrupted = True
            print("\nwaiting for the step to save its state and stop ...", flush=True)
    if interrupted:
        raise KeyboardInterrupt
    if code != 0:
        sys.exit(f"{label} stopped (exit code {code}); run the same command again to continue")
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {label} done in {(time.time() - t0) / 3600:.2f} hours", flush=True)


def main():
    ap = argparse.ArgumentParser(description="Final tuning with the GNN, then the comparison with the old "
                                             "hyperparameters.")
    ap.add_argument("--steps", nargs="+", choices=STEPS, default=STEPS)
    ap.add_argument("--gnn-only", action="store_true",
                    help="only the tuning with the GNN (no retuning of GTM's random choice, no random_bo)")
    ap.add_argument("--n-trials", type=int, default=1000, help="trials per tuning (default 1000, as the baseline's)")
    ap.add_argument("--seeds", type=int, default=22, help="seeds per log and version in the tests (default 22)")
    ap.add_argument("--workers", type=int, default=0, help="runs at the same time (default: all cores)")
    ap.add_argument("--memory-gb", type=float, default=0, help="memory to plan with (default: the job's limit)")
    ap.add_argument("--memory-share", type=float, default=0.8, help="share of it the runs may use (default 0.8)")
    ap.add_argument("--dry-run", action="store_true", help="only print the commands")
    args = ap.parse_args()
    global DRY_RUN
    DRY_RUN = args.dry_run
    py = sys.executable
    common = ["--memory-gb", str(args.memory_gb), "--memory-share", str(args.memory_share)]
    if args.workers:
        common += ["--workers", str(args.workers)]
    tunings = [("gnn", "tests/smac/results_tune_gnn")] + ([] if args.gnn_only else
                                                            [("random", "tests/smac/results_tune_random")])
    if "tune" in args.steps:
        for space, out in tunings:
            run([py, "tests/smac/tune.py", "--space", space, "--out-dir", out, "--n-trials", str(args.n_trials)]
                + common, f"tuning ({space} space) -> {out}")

    versions = ["gnn_old=GNN/versions/gnn_tree_t01", "gnn_bo=tests/smac/results_tune_gnn",
                "baseline=tests/smac/results_lv_restricted"]
    pairs = ["baseline:gnn_bo"]
    if not args.gnn_only:
        versions.append("random_bo=tests/smac/results_tune_random")
        pairs += ["random_bo:gnn_bo", "baseline:random_bo"]
    for spec in versions:
        folder = spec.split("=", 1)[1]
        if (not os.path.exists(os.path.join(ROOT, folder, "best_parameters_bo.csv")) and set(args.steps) - {"tune"}
                and not args.dry_run):
            sys.exit(f"missing {folder}/best_parameters_bo.csv: run the tuning first (--steps tune)")

    def memory_from(kind):
        path = MEMORY_FROM[kind]
        return ["--memory-from", path] if os.path.exists(os.path.join(ROOT, path)) else []

    seeds = ["--seeds", str(args.seeds)]
    if "validation" in args.steps:
        run([py, "tests/validation/run_validation.py", "--log-set", "validation", "--out-dir",
             "GNN/results/final_validation", "--versions", *versions, "--pairs", *pairs] + seeds + common
            + memory_from("validation"), "validation logs")
    if "benchmark" in args.steps:
        run([py, "tests/validation/run_validation.py", "--log-set", "benchmark", "--out-dir",
             "GNN/results/final_benchmark", "--versions", *versions, "--pairs", *pairs] + seeds + common
            + memory_from("benchmark"), "benchmark")
    if "convergence" in args.steps:
        run([py, "tests/convergence/run_convergence.py", "--out-dir", "GNN/results/final_convergence",
             "--versions", *versions, "--pairs", *pairs] + seeds + common + memory_from("benchmark"),
            "convergence test")
    print("\nDone. Results: tests/smac/results_tune_gnn/summary.md"
          + ("" if args.gnn_only else ", tests/smac/results_tune_random/summary.md")
          + ", GNN/results/final_validation, final_benchmark, final_convergence", flush=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nStopped: run the same command again to continue.")
