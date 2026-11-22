"""The final tuning of our version of GTM (activity floor A, BO on the four logs), in one command:

1. Bayesian optimization: the four BO logs (2013-cp, 2012, Sepsis, BPIC14_f), 500 trials of
   which the first 100 are random, 3 seeds per log per trial, 60 s runs, sampler seed 1 (the earlier A study used 0,
   so this study does not start from the same random trials)        -> tests/bayesian_optimization/results_bo_floor_A_final
2. check_top.py: the 8 best trials again with 11 seeds; chooses the setting (best_parameters_bo.csv)
3. plot_bo.py: the figures of the study
4. benchmark: the chosen setting (A_final) and the earlier one (A_ext, 200 trials) on the 10 benchmark logs, 11 seeds,
   60 s, paired tests of A_ext against A_final                     -> tests/final/results_benchmark_A_final

Every step can be resumed: running the same command again continues where it stopped. It stops at the first step that
fails.

Usage (from the repository root):
    python tests/final/run_final_A.py
"""
import argparse
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
BO = os.path.join(ROOT, "tests", "bayesian_optimization")


def step(name, cmd):
    print(f"\n{'=' * 100}\n[{time.strftime('%Y-%m-%d %H:%M:%S')}] {name}\n  " + " ".join(cmd) + f"\n{'=' * 100}",
          flush=True)
    t0 = time.time()
    code = subprocess.call(cmd, cwd=ROOT)
    if code != 0:
        sys.exit(f"\n{name} failed (exit code {code}). Fix it and run the same command again to continue.")
    print(f"[{time.strftime('%H:%M:%S')}] {name} done in {(time.time() - t0) / 60:.1f} min", flush=True)


def main():
    ap = argparse.ArgumentParser(description="Final BO of floor A (500 trials), check, figures, benchmark.")
    ap.add_argument("--n-trials", type=int, default=500)
    ap.add_argument("--startup", type=int, default=100, help="random trials before TPE takes over (default 100)")
    ap.add_argument("--sampler-seed", type=int, default=1)
    ap.add_argument("--out-dir", default=os.path.join(BO, "results_bo_floor_A_final"))
    ap.add_argument("--compare-with", default="results_bo_floor_A_extended",
                    help="earlier study run next to it on the benchmark (default results_bo_floor_A_extended)")
    ap.add_argument("--logs-dir", default=os.path.join(ROOT, "GNN", "GNN_training", "event_logs", "test"),
                    help="folder with the BO's logs and the benchmark logs")
    args = ap.parse_args()
    py = sys.executable
    logs = ["--logs-dir", args.logs_dir]
    t0 = time.time()

    step("Bayesian optimization (floor A, 4 logs)",
         [py, os.path.join(BO, "run_bo.py"), "--n-trials", str(args.n_trials),
          "--startup", str(args.startup), "--sampler-seed", str(args.sampler_seed), "--out-dir", args.out_dir] + logs)
    step("Check of the best settings", [py, os.path.join(BO, "check_top.py"), "--out-dir", args.out_dir] + logs)
    step("Figures", [py, os.path.join(BO, "plot_bo.py"), "--out-dir", args.out_dir])
    versions = [f"A_final={args.out_dir}"]
    if args.compare_with and os.path.exists(os.path.join(BO, args.compare_with, "best_parameters_bo.csv")):
        versions.append(f"A_ext={args.compare_with}")
    else:
        print(f"(no {args.compare_with}/best_parameters_bo.csv: the benchmark runs A_final alone)")
    step("Benchmark", [py, os.path.join(ROOT, "tests", "validation", "run_validation.py"), "--log-set", "benchmark",
                       "--versions", *versions, "--out-dir", os.path.join(HERE, "results_benchmark_A_final")] + logs)
    print(f"\nAll done in {(time.time() - t0) / 3600:.1f} hours.")


if __name__ == "__main__":
    main()
