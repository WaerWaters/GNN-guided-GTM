"""The second final tuning with the GNN (successive halving over seeds, tests/smac/tune_halving.py), the choice on the
validation logs, then the chosen setting (gnn_bo) against the old hyperparameters with the GNN (gnn_old) and the
baseline without the GNN.

1. tune        tests/smac/tune_halving.py --space gnn_fixed -> tests/smac/results_halving_gnn_fixed: 5 rounds of
               successive halving (1, 3, 9 seeds; about 4,940 GTM runs on the 5 tuning logs), a shortlist of 10, the
               check with 11 new seeds, the three best of the check as candidates c1, c2, c3. Temperature 0.1 and
               exploration share 0.1 are fixed (the first GNN tuning found no effect of either).
2. validation  c1, c2, c3 and gnn_old on the validation logs that are not tuning logs (BPIC15_1f, 2f, 4f, 5f,
               Receipt, Hospital Billing; BPIC15_3f is a tuning log), 11 seeds -> GNN/results/bo2_validation. gnn_bo
               = the candidate with the highest mean objective on the full log (mean over the logs of each log's
               mean); its settings become the study folder's best_parameters_bo.csv, the table is in the study
               folder's choice.md (also whether it beats gnn_old there).
3. benchmark   gnn_old, gnn_bo and the baseline (GTM's random choice, tests/smac/results_lv_restricted), 22 seeds
               -> GNN/results/bo2_benchmark
4. convergence the same three, 22 seeds, the full 60 s -> GNN/results/bo2_convergence
   Paired tests in both: gnn_bo and the baseline against gnn_old, and gnn_bo against the baseline.

Every step is resumable: run the same command again after a stop. --steps runs only some steps; --dry-run prints
the commands.

Usage (from the repository root; UCloud 48 vCPUs):
    python tests/final/run_final_halving.py --memory-gb 280 --memory-share 1.0
"""
import argparse
import csv
import os
import shutil
import statistics
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
STEPS = ["tune", "validation", "benchmark", "convergence"]
STUDY = "tests/smac/results_halving_gnn_fixed"
GNN_OLD = "GNN/versions/gnn_tree_t01"
BASELINE = "tests/smac/results_lv_restricted"
CHOICE_LOGS = ["BPIC15_1f", "BPIC15_2f", "BPIC15_4f", "BPIC15_5f", "Receipt", "HospBilling"]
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
        except KeyboardInterrupt:   # the step got the same Ctrl-C: let it save and stop by itself
            interrupted = True
            print("\nwaiting for the step to stop ...", flush=True)
    if interrupted:
        raise KeyboardInterrupt
    if code != 0:
        sys.exit(f"{label} stopped (exit code {code}); run the same command again to continue")
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {label} done in {(time.time() - t0) / 3600:.2f} hours", flush=True)


def choose(out_dir, candidates):
    """gnn_bo = the candidate with the highest mean full-log objective on the validation logs."""
    rows = [r for r in csv.DictReader(open(os.path.join(ROOT, out_dir, "table_runs.csv"), encoding="utf-8"))
            if r.get("status") == "ok" and r.get("full_objective") not in (None, "")]
    versions = ["gnn_old"] + candidates
    table = {}
    for v in versions:
        per_log = {}
        for lg in CHOICE_LOGS:
            mine = [r for r in rows if r["version"] == v and r["log"] == lg]
            if mine:
                f1 = [float(r["f1"]) for r in mine if r.get("f1") not in (None, "")]
                per_log[lg] = (statistics.mean(float(r["full_objective"]) for r in mine),
                               statistics.mean(f1) if f1 else float("nan"),
                               sum(1 for f in f1 if f >= 0.85) / len(mine), len(mine))
        if len(per_log) < len(CHOICE_LOGS):
            sys.exit(f"validation results incomplete for {v} ({len(per_log)} of {len(CHOICE_LOGS)} logs)")
        table[v] = per_log
    score = {v: statistics.mean(x[0] for x in table[v].values()) for v in versions}
    best = max(candidates, key=lambda v: (score[v], -candidates.index(v)))
    lines = [f"Validation logs that are not tuning logs ({', '.join(CHOICE_LOGS)}), "
             f"{min(x[3] for v in versions for x in table[v].values())} seeds; mean objective on the full log per "
             f"log, then the mean over the logs (F1 and the share of runs with F1 >= 0.85 in brackets). The candidate "
             f"with the highest mean is gnn_bo.", "",
             "| Version | " + " | ".join(CHOICE_LOGS) + " | Mean |", "|---|" + "---|" * (len(CHOICE_LOGS) + 1)]
    for v in versions:
        lines.append(f"| {v}{' (chosen)' if v == best else ''} | " + " | ".join(
            f"{table[v][lg][0]:.2f} ({table[v][lg][1]:.3f}, {100 * table[v][lg][2]:.0f} %)" for lg in CHOICE_LOGS)
            + f" | {score[v]:.2f} |")
    verdict = ("better than" if score[best] > score["gnn_old"] else "not better than")
    lines += ["", f"Chosen: {best} (mean {score[best]:.2f}), {verdict} gnn_old on these logs ({score['gnn_old']:.2f}; "
                  f"difference {score[best] - score['gnn_old']:+.2f})."]
    study = os.path.join(ROOT, STUDY)
    src = os.path.join(study, "candidates", best)
    for name in ("best_parameters_bo.csv", "settings.json"):
        shutil.copyfile(os.path.join(src, name), os.path.join(study, name))
    with open(os.path.join(study, "choice.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)
    return best


def main():
    ap = argparse.ArgumentParser(description="Second final tuning with the GNN (successive halving), the choice on "
                                             "the validation logs, then gnn_bo against gnn_old.")
    ap.add_argument("--steps", nargs="+", choices=STEPS, default=STEPS)
    ap.add_argument("--seeds", type=int, default=22, help="seeds per log in the benchmark and convergence (22)")
    ap.add_argument("--validation-seeds", type=int, default=11, help="seeds per log for the choice (11)")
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

    def memory_from(kind):
        path = MEMORY_FROM[kind]
        return ["--memory-from", path] if os.path.exists(os.path.join(ROOT, path)) else []

    if "tune" in args.steps:
        run([py, "tests/smac/tune_halving.py", "--space", "gnn_fixed", "--out-dir", STUDY] + common,
            f"tuning (successive halving) -> {STUDY}")
    candidates = ["c1", "c2", "c3"]
    if "validation" in args.steps:
        found = [c for c in candidates if os.path.exists(os.path.join(ROOT, STUDY, "candidates", c,
                                                                      "best_parameters_bo.csv"))]
        if not found and not args.dry_run:
            sys.exit(f"no candidates in {STUDY}/candidates: run the tuning first (--steps tune)")
        candidates = found or candidates
        run([py, "tests/validation/run_validation.py", "--log-set", "validation", "--logs", *CHOICE_LOGS,
             "--out-dir", "GNN/results/bo2_validation", "--seeds", str(args.validation_seeds), "--versions",
             f"gnn_old={GNN_OLD}", *[f"{c}={STUDY}/candidates/{c}" for c in candidates]] + common
            + memory_from("validation"), "choice on the validation logs")
        if not args.dry_run:
            choose("GNN/results/bo2_validation", candidates)
            run([py, "tests/smac/tune_halving.py", "--space", "gnn_fixed", "--out-dir", STUDY, "--summary-only"],
                "summary of the tuning with the choice")
    elif not args.dry_run and set(args.steps) & {"benchmark", "convergence"} \
            and not os.path.exists(os.path.join(ROOT, STUDY, "choice.md")):
        sys.exit(f"no choice yet ({STUDY}/choice.md): run the validation step first (--steps validation)")
    versions = [f"gnn_old={GNN_OLD}", f"gnn_bo={STUDY}", f"baseline={BASELINE}"]
    pairs = ["--pairs", "baseline:gnn_bo"]   # besides every version against gnn_old
    seeds = ["--seeds", str(args.seeds)]
    if "benchmark" in args.steps:
        run([py, "tests/validation/run_validation.py", "--log-set", "benchmark", "--out-dir",
             "GNN/results/bo2_benchmark", "--versions", *versions, *pairs] + seeds + common + memory_from("benchmark"),
            "benchmark")
    if "convergence" in args.steps:
        run([py, "tests/convergence/run_convergence.py", "--out-dir", "GNN/results/bo2_convergence",
             "--versions", *versions, *pairs] + seeds + common + memory_from("benchmark"), "convergence test")
    print(f"\nDone. Results: {STUDY}/summary.md (with choice.md), GNN/results/bo2_validation, bo2_benchmark, "
          f"bo2_convergence", flush=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nStopped: run the same command again to continue.")
