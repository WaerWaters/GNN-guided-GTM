"""The final tuning (9 Dec 2026): our GTM and GNN v3 tuned separately in the wide space, runs scored at the stagnation
stop, then each tuned setting against today's on the validation logs.

The user's choices (9 Dec): tune GTM and GTM with GNN separately; score runs at the stagnation stop (with the GTM
paper's 60 s timeout as a cap); the GNN's temperature and exploration share in the GNN one, for the action choice and
for the detail models' choice. The first tuning (restricted space, population 20-100, stagnation limit 20-150 searched;
tests/smac/results_budget_gtm) pinned population, tournament share, crossover and activity floor at their range
edges, so (USER 9 Dec) every parameter gets a wide range (tests/smac/spaces/wide_*.json) and (USER 17:47) the
stagnation limit is no longer searched: every run stops after 50 generations without improvement, or at 60 s. The
restricted studies cannot be continued (their runs used other stagnation limits), so both tunings start fresh; 6 hours
each.
    tune_gtm     tests/smac/tune_budget.py on GNN/versions/baseline_full_fast, tests/smac/spaces/wide_gtm.json,
                 --gtm-hours (6) -> tests/smac/results_wide_gtm
    tune_gnn     the same on GNN/versions/gnn_v3_fast, wide_gnn.json, --gnn-hours (6) -> tests/smac/results_wide_gnn
    validation   tests/validation/run_validation.py on the 6 validation logs (BPIC15_3f is a tuning log), 22 seeds,
                 runs with the 60 s timeout and the stagnation limit 50 (--timed-runs): gtm (today's
                 baseline_full_fast) first, gtm_tuned, gnn (gnn_v3_fast), gnn_tuned; paired tests gtm:gtm_tuned,
                 gnn:gnn_tuned, gtm_tuned:gnn_tuned -> GNN/results/tuning_validation (pm4py's metrics within 600 s
                 / 2 GB per step in the run)
    recompute    pm4py's metrics of the validation runs past those limits, from their saved trees
A tuned setting replaces today's only if it is better on the validation logs (the full-log objective first, F1
beside); the benchmark logs (the test set) come after that, once.

Every step is resumable: run the same command again after a stop (a tuning goes on where it stopped, within its
hours). --steps runs only some; --dry-run prints the commands.

Usage (from the repository root; UCloud; needs scikit-learn, scipy, Numba and pip install ./src/FastReplay):
    python tests/final/run_tuning.py
"""
import argparse
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
STEPS = ["tune_gtm", "tune_gnn", "validation", "recompute"]
TUNINGS = {"tune_gtm": ("GNN/versions/baseline_full_fast", "tests/smac/spaces/wide_gtm.json",
                        "tests/smac/results_wide_gtm"),
           "tune_gnn": ("GNN/versions/gnn_v3_fast", "tests/smac/spaces/wide_gnn.json", "tests/smac/results_wide_gnn")}
VAL_LOGS = ["BPIC15_1f", "BPIC15_2f", "BPIC15_4f", "BPIC15_5f", "Receipt", "HospBilling"]
VERSIONS = ["gtm=GNN/versions/baseline_full_fast", "gtm_tuned=tests/smac/results_wide_gtm",
            "gnn=GNN/versions/gnn_v3_fast", "gnn_tuned=tests/smac/results_wide_gnn"]
PAIRS = ["gtm:gtm_tuned", "gnn:gnn_tuned", "gtm_tuned:gnn_tuned"]
MEMORY_FROM = ["GNN/results/direct_validation/table_runs.csv", "GNN/results/v3c_validation/table_runs.csv"]
OUT = "GNN/results/tuning_validation"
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
    ap = argparse.ArgumentParser(description="Our GTM and GNN v3 tuned separately (stagnation stop), then checked.")
    ap.add_argument("--steps", nargs="+", choices=STEPS, default=STEPS)
    ap.add_argument("--gtm-hours", type=float, default=6, help="hours of the GTM tuning, its check included (6)")
    ap.add_argument("--gnn-hours", type=float, default=6, help="hours of the GNN v3 tuning, its check included (6)")
    ap.add_argument("--seeds", type=int, default=22, help="seeds of the validation runs (22)")
    ap.add_argument("--workers", type=int, default=0, help="runs at the same time (default: all cores)")
    ap.add_argument("--memory-gb", type=float, default=0, help="validation: memory to plan with (default: the job's)")
    ap.add_argument("--log-cache", type=int, default=2,
                    help="tuning: logs each worker keeps loaded (2; 5 keeps all)")
    ap.add_argument("--dry-run", action="store_true", help="only print the commands")
    args = ap.parse_args()
    global DRY_RUN
    DRY_RUN = args.dry_run
    py = sys.executable
    workers = ["--workers", str(args.workers)] if args.workers else []
    if not args.dry_run:
        problems = []
        for mod, what in (("sklearn", "scikit-learn"), ("scipy", "scipy"), ("numba", "numba"),
                          ("FastReplay", "./src/FastReplay")):
            try:
                __import__(mod)
            except ImportError:
                problems.append(f"{mod} is not installed (pip install {what})")
        for name in ("v1d_tree", "v2b2", "v3d"):
            if not os.path.exists(os.path.join(ROOT, "GNN", "models", name, "weights.npz")):
                problems.append(f"missing GNN/models/{name}/weights.npz")
        if problems:
            sys.exit("cannot start:\n  - " + "\n  - ".join(problems))
    for step in ("tune_gtm", "tune_gnn"):
        if step in args.steps:
            version, space, out = TUNINGS[step]
            hours = args.gtm_hours if step == "tune_gtm" else args.gnn_hours
            run([py, "tests/smac/tune_budget.py", "--version", version, "--space", space, "--hours", f"{hours:g}",
                 "--out-dir", out, "--log-cache", str(args.log_cache)] + workers,
                f"{step}: {version} for {hours:g} h -> {out}")
    if {"validation", "recompute"} & set(args.steps):
        for _, _, out in TUNINGS.values():
            if not os.path.exists(os.path.join(ROOT, out, "best_parameters_bo.csv")) and not args.dry_run:
                sys.exit(f"missing {out}/best_parameters_bo.csv: run the tuning first")
    common = ["--log-set", "validation", "--logs", *VAL_LOGS, "--skip-rules", "--out-dir", OUT, "--timed-runs",
              "--time-limit", "60", "--seeds", str(args.seeds), "--memory-gb", str(args.memory_gb),
              "--memory-share", "1.0", "--versions", *VERSIONS, "--pairs", *PAIRS] + workers
    memory_from = next((f for f in MEMORY_FROM if os.path.exists(os.path.join(ROOT, f))), None)
    if memory_from:
        common += ["--memory-from", memory_from]
    if "validation" in args.steps:
        run([py, "tests/validation/run_validation.py", "--eval-timeout", "600"] + common,
            "validation: today's settings against the tuned ones (60 s timeout, stagnation limit 50)")
    if "recompute" in args.steps:
        run([py, "tests/validation/run_validation.py", "--recompute-timeouts", "0"] + common,
            "pm4py's metrics of the timed-out validation runs")
    print(f"\nDone. Results: tests/smac/results_wide_gtm and results_wide_gnn (summary.md: the chosen setting "
          f"against today's on the tuning logs; configs.csv every setting) and {OUT} (stats.md, table_summary_*.md: "
          f"the tuned settings against today's on the validation logs)", flush=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nStopped: run the same command again to continue.")
