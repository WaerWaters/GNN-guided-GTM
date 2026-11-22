"""Check step after run_bo.py: rerun the best settings of the search with more seeds and choose the defaults.

One trial of the search is a single run per log, and single GTM runs are noisy. So the --top best trials (by
mean score) are each run again with --seeds seeds (0..n-1) on the study's logs (its settings.json), with the same 60-second
limit, and their pm4py metrics on the full log are computed as in the results tables (F1, fitness, precision,
simplicity, generalization; --eval-timeout per metric). The chosen setting is the one with the highest mean score
(GTM's objective on the full log, over all its runs); if another setting is within --tie points of it, the one with
the higher consistency (share of runs with F1 >= --threshold) is chosen among them.

Outputs in results_bo/:
    check_runs.csv            one row per run (resumable: running the same command again skips finished runs)
    check_summary.csv / .md   per setting: mean score, per-log mean score, mean F1, consistency, and the settings
    best_parameters_bo.csv    the chosen setting, in the format of best_parameters.csv

Usage (from the repository root):
    python tests/bayesian_optimization/check_top.py          (logs read from GNN/GNN_training/event_logs/test)
    python tests/bayesian_optimization/check_top.py --top 8 --seeds 11
"""
import argparse
import os
import statistics
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
import multiprocessing as mp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bo_common as C  # noqa: E402

C.limit_threads()

RUN_FIELDS = (["trial", "log", "seed", "status", "score", "filtered_objective", "f1", "fitness", "precision",
               "simplicity", "generalization", "generations", "time_s", "stopped_by", "error"])


def top_trials(out_dir, k):
    rows = [r for r in C.read_csv(os.path.join(out_dir, "trials.csv")) if r["status"] == "ok" and r["score"]]
    best = {}
    for r in rows:  # a trial that was run twice (interrupted and rerun) counts once
        best[int(r["trial"])] = r
    ranked = sorted(best.values(), key=lambda r: float(r["score"]), reverse=True)[:k]
    out = []
    for r in ranked:
        p = {n: (int(float(r[n])) if C.SPACE[n][2] == "int" else float(r[n])) for n in C.PARAMS}
        out.append((int(r["trial"]), float(r["score"]), p))
    return out


def main():
    ap = argparse.ArgumentParser(description="Rerun the best settings of the search with more seeds.")
    ap.add_argument("--logs-dir", default=os.path.join(C.ROOT, "GNN", "GNN_training", "event_logs", "test"))
    ap.add_argument("--out-dir", default=os.path.join(HERE, "results_bo"))
    ap.add_argument("--top", type=int, default=8)
    ap.add_argument("--seeds", type=int, default=11)
    ap.add_argument("--time-limit", type=float, default=60)
    ap.add_argument("--stagnation-limit", type=int, default=50)
    ap.add_argument("--eval-timeout", type=float, default=1800, help="seconds per pm4py metric (default 1800)")
    ap.add_argument("--threshold", type=float, default=0.85, help="F1 for the consistency (default 0.85)")
    ap.add_argument("--tie", type=float, default=0.2, help="score points within which consistency decides (default 0.2)")
    ap.add_argument("--workers", type=int, default=0, help="GTM runs at the same time (default: physical cores)")
    args = ap.parse_args()
    args.logs_dir = os.path.abspath(args.logs_dir)
    import FastTokenBasedReplay  # noqa: F401
    C.set_logs(C.logs_of(args.out_dir))
    print(f"logs of the study: {', '.join(C.LOGS)}")

    trials = top_trials(args.out_dir, args.top)
    if not trials:
        sys.exit(f"no finished trials in {os.path.join(args.out_dir, 'trials.csv')}")
    print(f"Checking the {len(trials)} best trials: " + ", ".join(f"{t} ({s:.2f})" for t, s, _ in trials))

    path = os.path.join(args.out_dir, "check_runs.csv")
    done = {(int(r["trial"]), r["log"], int(r["seed"])) for r in C.read_csv(path) if r["status"] in ("ok", "eval_timeout")}
    tasks = []
    for trial, _, p in trials:
        for seed in range(args.seeds):
            for log in C.LOGS:
                if (trial, log, seed) not in done:
                    tasks.append((trial, dict(log=log, params=p, seed=seed, logs_dir=args.logs_dir,
                                              time_limit=args.time_limit, stagnation_limit=args.stagnation_limit,
                                              pm4py_metrics=True, eval_timeout=args.eval_timeout)))
    cores, _ = C.physical_cores()
    workers = args.workers or cores
    print(f"{len(tasks)} runs to do, {workers} at a time")
    if tasks:
        with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context("spawn")) as pool:
            futures = {pool.submit(C.run_one, task): trial for trial, task in tasks}
            for i, fut in enumerate(as_completed(futures), 1):
                r = fut.result()
                r["trial"] = futures[fut]
                C.append_rows(path, RUN_FIELDS, [r])
                print(f"[{time.strftime('%H:%M:%S')}] {i}/{len(tasks)} trial {r['trial']} {r['log']} seed {r['seed']}: "
                      f"{r['status']} score {r.get('score', float('nan'))} F1 {r.get('f1', '-')}", flush=True)
    summarize(args, trials)


def summarize(args, trials):
    runs = {}
    for r in C.read_csv(os.path.join(args.out_dir, "check_runs.csv")):
        if r["status"] in ("ok", "eval_timeout") and r["score"]:
            runs[(int(r["trial"]), r["log"], int(r["seed"]))] = r  # a later row replaces an earlier one
    rows = []
    for trial, search_score, p in trials:
        rs = [r for (t, _, s), r in runs.items() if t == trial and s < args.seeds]
        if not rs:
            continue
        f1s = [float(r["f1"]) for r in rs if r.get("f1")]
        row = {"trial": trial, "search_score": round(search_score, 3), "runs": len(rs),
               "score": round(statistics.mean(float(r["score"]) for r in rs), 3),
               "score_sd": round(statistics.pstdev(float(r["score"]) for r in rs), 3),
               "f1": round(statistics.mean(f1s), 4) if f1s else "",
               "consistency": round(sum(f >= args.threshold for f in f1s) / len(f1s), 3) if f1s else ""}
        for log in C.LOGS:
            lr = [r for r in rs if r["log"] == log]
            row[f"{log}_score"] = round(statistics.mean(float(r["score"]) for r in lr), 3) if lr else ""
            lf = [float(r["f1"]) for r in lr if r.get("f1")]
            row[f"{log}_f1"] = round(statistics.mean(lf), 4) if lf else ""
        elite, rand_rate, tour = C.normalized_rates(p)
        row.update(p, elite_rate_scaled=round(elite, 4), random_creation_rate_scaled=round(rand_rate, 4),
                   tournament_rate_scaled=round(tour, 4))
        rows.append(row)
    if not rows:
        return
    rows.sort(key=lambda r: r["score"], reverse=True)
    top = rows[0]["score"]
    close = [r for r in rows if top - r["score"] <= args.tie]
    chosen = max(close, key=lambda r: (r["consistency"] if r["consistency"] != "" else -1, r["score"]))
    for r in rows:
        r["chosen"] = "yes" if r is chosen else ""
    fields = list(rows[0].keys())
    stem = os.path.join(args.out_dir, "check_summary")
    import csv
    with open(stem + ".csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    show = ["trial", "chosen", "runs", "score", "score_sd", "f1", "consistency"] + [f"{log}_score" for log in C.LOGS] + [
        "population_size", "elite_rate_scaled", "random_creation_rate_scaled", "tournament_rate_scaled",
        "tournament_size", "log_filtering", "tournament_mutation_rate", "crossover_probability", "coverage", "min_support", "floor"]
    lines = ["| " + " | ".join(show) + " |", "|" + "---|" * len(show)]
    for r in rows:
        lines.append("| " + " | ".join(str(round(r[c], 3)) if isinstance(r[c], float) else str(r[c]) for c in show) + " |")
    note = (f"Each setting run with seeds 0-{args.seeds - 1} on {', '.join(C.LOGS)} ({args.time_limit:.0f} s per run). "
            f"score = GTM's objective on the full log (0-100), mean over all runs; consistency = share of runs with "
            f"F1 >= {args.threshold:.2f}. Chosen: highest score, or among the settings within {args.tie} points of "
            f"it the one with the highest consistency.")
    with open(stem + ".md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n\n" + note + "\n")
    print("\n" + "\n".join(lines) + "\n\n" + note)

    # the chosen setting in the format of best_parameters.csv (the three rates scaled to sum to 1)
    best = {"population_size": chosen["population_size"], "elite_rate": chosen["elite_rate_scaled"],
            "random_creation_rate": chosen["random_creation_rate_scaled"],
            "tournament_rate": chosen["tournament_rate_scaled"],
            "tournament_size": round(chosen["tournament_size"], 4),
            "tournament_mutation_rate": round(chosen["tournament_mutation_rate"], 4),
            "crossover_probability": round(chosen["crossover_probability"], 4),
            "log_filtering": round(chosen["log_filtering"], 5),
            "coverage": round(chosen["coverage"], 4),
            "min_support": round(chosen["min_support"], 6), "activity_floor": round(chosen["floor"], 4)}
    with open(os.path.join(args.out_dir, "best_parameters_bo.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(best))
        w.writeheader()
        w.writerow(best)
    print(f"\nChosen: trial {chosen['trial']} -> best_parameters_bo.csv")


if __name__ == "__main__":
    main()
