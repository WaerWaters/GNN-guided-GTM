"""Convergence test: how fast each version finds its model.

Every version runs on the 10 benchmark logs (--log-set validation: the validation logs, for choosing GNN settings)
with 11 seeds (--seeds) for the full time limit (60 s; no stagnation stop, so every
run has a whole curve). After each generation the best tree found so far is noted; whenever it changes, its
objective on the FULL log is computed afterwards (GTM's objective, C++ replay, the score of the tuning), so versions with
different variant filters are compared on the same scale. The clock of a run is that of the algorithm itself; the
full-log evaluations are made after the run and do not count.

The objective on the filtered log is only comparable within a version: each version's tuning chose its own filter, so the
same tree gets another filtered-log score under another version, so every figure uses the full log.

A run's clock starts before the variant filtering, so its first point is when the first population has been made and
evaluated (filtering, inductive miner, replay): that start-up time is part of the 60 s and differs per version and log.
Over time the curves therefore start at different times; the summary gives the seconds to the first generation.

Versions: --versions NAME=FOLDER as in tests/validation/run_validation.py (FOLDER: a study with best_parameters_bo.csv;
default restricted=tests/smac/results_lv_restricted, the setting of best_parameters.csv).

Outputs (--out-dir, default tests/convergence/results_convergence):
    convergence_points.csv   per run: every change of the best tree (generation, seconds, objective on the filtered
                             log and on the full log) and a last row "end" (generations and time of the whole run)
    convergence_checkpoints.csv / .md   per log and version: the mean full-log objective at fixed generations (10 ...
                             400) and seconds (5 ... 60)
    convergence_paired.md / .csv   every version against the first, and each pair of --pairs A:B (same seed):
                             differences at fixed generations and
                             seconds per log and over all logs (Wilcoxon), and the runs whose full-log objective fell
    gnn_stats.csv, gnn_summary.md   versions with the GNN chooser: its share of the run time, ms per call, cache,
                             fallbacks (per run / per log and version)
    convergence_summary.csv / .md   per log and version (means over the seeds): final objective on the full log,
                             generations, seconds to the first generation (mean and slowest seed), and the time and
                             generation at which a run reached 95 % and 99 % of its own improvement (from its first
                             generation to its end)
    convergence_time.png/.pdf         mean objective on the full log over time, per log (band: lowest to highest seed);
                             drawn from the time every seed has its first generation
    convergence_generations.png/.pdf  the same over generations, up to the generation every seed reached
    convergence_mean_time.png/.pdf, convergence_mean_generations.png/.pdf   the mean over all logs of each log's
                             mean (full log objective), one line per version, over time and over generations (up to
                             the generation every run of every log reached). Over time a version's line starts when
                             every run of every log has its first generation (the legend says when), so the mean does
                             not jump when a slow log joins
    stagnation_<version>.png/.pdf, stagnation_<version>_linear.png/.pdf   per log every seed's curve and where GTM's
                             stagnation stop (limit 50, as in the benchmark) would have ended it (plot_stagnation.py;
                             seconds on a log and a linear axis)

Resumable: runs that are in convergence_points.csv are not run again. --plot-only rebuilds the outputs.

Usage (from the repository root):
    python tests/convergence/run_convergence.py --versions a=tests/smac/results_lv_restricted b=FOLDER --seeds 22
"""
import argparse
import csv
import math
import multiprocessing as mp
import os
import random
import statistics
import sys
import time
from concurrent.futures import ProcessPoolExecutor, wait, FIRST_COMPLETED

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tests", "bayesian_optimization"))
sys.path.insert(0, os.path.join(ROOT, "tests", "validation"))
import bo_common as C  # noqa: E402
import run_validation as V  # noqa: E402

LOGS = dict(V.LOG_SETS["benchmark"][0])
POINT_FIELDS = ["log", "version", "seed", "kind", "generation", "time_s", "filtered_objective", "full_objective",
                "status", "error"]
LEVELS = (0.95, 0.99)  # share of a run's own improvement


# ------------------------------------------------------------------------------------------------ one run
def run(task):
    import numpy as np
    from src.FileLoader import FileLoader
    from src.Objective import Objective
    from src.utils import build_hyperparameters
    from src.GeneticAlgorithm import GeneticAlgorithm, call_with_big_stack
    from src.SupressPrints import SuppressPrints

    base = {"log": task["log"], "version": task["version"], "seed": task["seed"]}
    try:
        with SuppressPrints():
            el = FileLoader.load_eventlog(os.path.join(task["logs_dir"], V.FILES[task["log"]]))
        random.seed(task["seed"])
        np.random.seed(task["seed"])
        original = (V.original_module() if str(task["settings"].get("algorithm", "")).lower() == "original"
                    else None)
        if original is not None:   # the GTM paper's published code (tests/original_gtm/original.py)
            ga, hp = original.new_run(task["settings"])
        else:
            hp = build_hyperparameters(**V.hp_arguments(task["settings"]))
            ga = GeneticAlgorithm()

        # note the best tree so far after every generation, with the run's clock (works with any version's code)
        best = {"fitness": None, "tree": None}
        changes = []
        observe = ga.monitor.observe

        def watch(generation, population, *rest):
            observe(generation, population, *rest)
            elapsed = time.time() - ga.start_time
            tree = population.get_best_tree()
            f = tree.get_fitness()
            if f is not None and (best["fitness"] is None or f > best["fitness"]):
                best.update(fitness=f, tree=tree)
                changes.append((len(ga.monitor.generations) - 1, elapsed, f, tree))
            watch.last = (len(ga.monitor.generations) - 1, elapsed)
        watch.last = (0, 0.0)
        ga.monitor.observe = watch

        with SuppressPrints():
            if original is not None:
                original.run_ga(ga, hp, el, task["time_limit"], task["stagnation_limit"])
            else:
                ga.run(eventlog=el, stagnation_limit=task["stagnation_limit"], time_limit=task["time_limit"], **hp)

        full = Objective(dict(C.OBJECTIVE))
        ours = original.to_our_tree if original is not None else (lambda t: t)   # scored like every version's
        with SuppressPrints():
            full.set_event_log(el)
            # with GTM's big stack: a very deep tree must not end the run's record in a RecursionError
            scores = call_with_big_stack(lambda: [full.fitness(ours(tree)) for _, _, _, tree in changes])
        rows = []
        for (generation, elapsed, f, tree), score in zip(changes, scores):
            rows.append(dict(base, kind="change", generation=generation, time_s=round(elapsed, 3),
                             filtered_objective=round(f, 4), full_objective=round(score, 4), status="ok", error=""))
        last = rows[-1] if rows else {}
        rows.append(dict(base, kind="end", generation=watch.last[0], time_s=round(watch.last[1], 3),
                         filtered_objective=last.get("filtered_objective", ""),
                         full_objective=last.get("full_objective", ""), status="ok" if rows else "error",
                         error="" if rows else "no generation was evaluated"))
        chooser = getattr(hp["mutator"], "chooser", None)
        if hasattr(chooser, "summary"):   # the GNN chooser: its time and calls (gnn_stats.csv)
            rows[-1]["gnn"] = dict(chooser.summary(), run_seconds=watch.last[1])
        return rows
    except Exception as e:
        return [dict(base, kind="end", status="error", error=f"{type(e).__name__}: {e}"[:300])]


# ------------------------------------------------------------------------------------------------ curves
def runs_of(points):
    """(log, version, seed) -> (change points [(generation, time, full)], end (generation, time)) of finished runs."""
    runs = {}
    for r in points:
        key = (r["log"], r["version"], int(r["seed"]))
        if r["kind"] == "change":
            runs.setdefault(key, {"changes": [], "end": None})["changes"].append(
                (int(r["generation"]), float(r["time_s"]), float(r["full_objective"]), float(r["filtered_objective"])))
        elif r["status"] == "ok":
            runs.setdefault(key, {"changes": [], "end": None})["end"] = (int(r["generation"]), float(r["time_s"]))
    return {k: (sorted(v["changes"]), v["end"]) for k, v in runs.items() if v["end"] and v["changes"]}


def value_at(changes, x, index, field=2):
    """The full-log (field 2) or filtered-log (field 3) objective of the best tree at generation / time x (index 0 /
    1); None before the first."""
    value = None
    for c in changes:
        if c[index] <= x:
            value = c[field]
        else:
            break
    return value


def reached(changes, share):
    """(generation, time) at which a run first had `share` of its own improvement (first to last value)."""
    first, final = changes[0][2], changes[-1][2]
    target = first + share * (final - first)
    for g, t, v, _ in changes:
        if v >= target - 1e-9:
            return g, t
    return changes[-1][0], changes[-1][1]


def summary(args, runs):
    rows = []
    for log in LOGS:
        for v in VERSIONS:
            rs = [runs[k] for k in runs if k[0] == log and k[1] == v]
            if not rs:
                continue
            row = {"Log": log, "Version": v, "Runs": len(rs),
                   "Final objective (full log)": round(statistics.mean(c[-1][2] for c, _ in rs), 3),
                   "Objective after 1st generation": round(statistics.mean(c[0][2] for c, _ in rs), 3),
                   "Generations": round(statistics.mean(e[0] + 1 for _, e in rs), 1),
                   "Seconds": round(statistics.mean(e[1] for _, e in rs), 1),
                   "Generations per second": round(statistics.mean((e[0] + 1) / max(e[1], 1e-9) for _, e in rs), 2),
                   "Seconds to 1st generation": round(statistics.mean(c[0][1] for c, _ in rs), 2),
                   "Seconds to 1st generation (slowest seed)": round(max(c[0][1] for c, _ in rs), 2)}
            for share in LEVELS:
                hits = [reached(c, share) for c, _ in rs]
                row[f"Time to {share:.0%} (s)"] = round(statistics.mean(t for _, t in hits), 2)
                row[f"Generation at {share:.0%}"] = round(statistics.mean(g for g, _ in hits), 1)
            rows.append(row)
    if not rows:
        return
    by_v = {}
    for r in rows:
        by_v.setdefault(r["Version"], []).append(r)
    for v, rs in by_v.items():
        avg = {"Log": "Average over the logs", "Version": v, "Runs": ""}
        for k in rows[0]:
            if k not in avg:
                avg[k] = round(statistics.mean(r[k] for r in rs), 3)
        rows.append(avg)
    stem = os.path.join(args.out_dir, "convergence_summary")
    with open(stem + ".csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    with open(stem + ".md", "w", encoding="utf-8") as fh:
        fh.write("# Convergence\n\nMeans over the seeds. Objective: GTM's objective (0-100) of the best tree so far "
                 "on the full log. 'Time to 95 %': seconds until a run had 95 % of its own improvement from its first "
                 "generation to the end of the run. 'Seconds to 1st generation': start-up (filtering, first population and its "
                 "evaluation), part of the run's time.\n\n")
        fh.write("| " + " | ".join(rows[0]) + " |\n|" + "---|" * len(rows[0]) + "\n")
        for r in rows:
            fh.write("| " + " | ".join(str(r[k]) for k in rows[0]) + " |\n")
    print(f"wrote {stem}.csv/.md")


def figures(args, runs):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    logs = [lg for lg in LOGS if any(k[0] == lg for k in runs)]
    if not logs:
        return
    for name, index, xlabel in (("time", 1, "Seconds"), ("generations", 0, "Generation")):
        cols = min(5, len(logs))
        rows_n = math.ceil(len(logs) / cols)
        fig, axes = plt.subplots(rows_n, cols, figsize=(3.4 * cols, 2.9 * rows_n), dpi=200, squeeze=False)
        for ax, log in zip(axes.flat, logs):
            for v in VERSIONS:
                rs = [runs[k] for k in runs if k[0] == log and k[1] == v]
                if not rs:
                    continue
                if index == 1:
                    end = args.time_limit or max(e[1] for _, e in rs)
                    xs = [end * i / 240 for i in range(241)]
                else:
                    end = min(e[0] for _, e in rs)  # every seed reached this generation
                    xs = list(range(0, end + 1, max(1, end // 300)))
                mean, lo, hi, xs_ok = [], [], [], []
                for x in xs:
                    vals = [value_at(c, x, index) for c, e in rs if x <= (e[1] if index == 1 else e[0])]
                    vals = [y for y in vals if y is not None]
                    if not vals:
                        continue
                    if len(vals) < len(rs):  # not every seed has its first generation yet
                        continue
                    xs_ok.append(x)
                    mean.append(statistics.mean(vals))
                    lo.append(min(vals))
                    hi.append(max(vals))
                if not xs_ok:
                    continue
                ax.plot(xs_ok, mean, color=V.COLOR[v], linewidth=1.4, label=v)
                ax.fill_between(xs_ok, lo, hi, color=V.COLOR[v], alpha=0.15, linewidth=0)
            ax.set_title(log, fontsize=10)
            ax.tick_params(labelsize=8)
            ax.grid(alpha=0.3)
        for ax in list(axes.flat)[len(logs):]:
            ax.axis("off")
        for ax in axes[:, 0]:
            ax.set_ylabel("Objective (full log)", fontsize=9)
        for ax in axes[-1, :]:
            ax.set_xlabel(xlabel, fontsize=9)
        handles, labels = [], []
        for ax in axes.flat:  # every version, even if the first log lacks one
            for h, lab in zip(*ax.get_legend_handles_labels()):
                if lab not in labels:
                    handles.append(h)
                    labels.append(lab)
        fig.legend(handles, labels, loc="upper center", ncol=len(labels), fontsize=9, frameon=False)
        fig.tight_layout(rect=(0, 0, 1, 0.94))
        for ext in ("png", "pdf"):
            fig.savefig(os.path.join(args.out_dir, f"convergence_{name}.{ext}"))
        plt.close(fig)
    print(f"wrote convergence_time and convergence_generations figures in {args.out_dir}")
    mean_figures(args, runs, logs, plt)


def mean_figures(args, runs, logs, plt):
    """The mean over all logs of each log's mean over its seeds, one line per version: over time and over
    generations. Only the full log's objective: the versions' filtered logs differ."""
    kinds = [("time", 1, 2, "Seconds", "Objective fitness (full log)"),
             ("generations", 0, 2, "Generation", "Objective fitness (full log)")]
    for name, index, field, xlabel, ylabel in kinds:
        per_version = {v: {lg: [runs[k] for k in runs if k[0] == lg and k[1] == v] for lg in logs} for v in VERSIONS}
        per_version = {v: {lg: rs for lg, rs in d.items() if rs} for v, d in per_version.items()}
        per_version = {v: d for v, d in per_version.items() if d}
        if not per_version:
            continue
        # the x range every run of every log (of every version) reached
        ends = [min(e[index] for _, e in rs) for d in per_version.values() for rs in d.values()]
        end = min(ends)
        xs = ([end * i / 240 for i in range(241)] if index == 1 else list(range(0, int(end) + 1)))
        fig, ax = plt.subplots(figsize=(7, 4.2), dpi=200)
        for v, d in per_version.items():
            ys = []
            for x in xs:
                log_means = []
                for rs in d.values():
                    vals = [value_at(c, x, index, field=field) for c, _ in rs]
                    vals = [y for y in vals if y is not None]
                    if len(vals) == len(rs):
                        log_means.append(statistics.mean(vals))
                ys.append(statistics.mean(log_means) if len(log_means) == len(d) else float("nan"))
            label = f"{v} ({len(d)} logs)"
            if index == 1:  # when every run of every log has its first generation: where the line starts
                start = max(c[0][1] for rs in d.values() for c, _ in rs)
                label = f"{v} ({len(d)} logs; every run has a model after {start:.0f} s)"
            ax.plot(xs, ys, color=V.COLOR[v], linewidth=1.8, label=label)
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)
        ax.set_xlim(0, end)
        ax.grid(alpha=0.3)
        ax.legend(fontsize=9)
        ax.set_title(f"Mean over the logs of each log's mean over {args.seeds} seeds", fontsize=10)
        fig.tight_layout()
        for ext in ("png", "pdf"):
            fig.savefig(os.path.join(args.out_dir, f"convergence_mean_{name}.{ext}"))
        plt.close(fig)
    print(f"wrote the figures of the mean over the logs in {args.out_dir}")


def build_outputs(args):
    runs = runs_of(C.read_csv(os.path.join(args.out_dir, "convergence_points.csv")))
    summary(args, runs)
    checkpoints(args, runs)
    paired(args, runs)
    gnn_summary(args)
    figures(args, runs)
    stagnation_figures(args)


CHECK_GENERATIONS = (10, 25, 50, 100, 200, 400)
CHECK_SECONDS = (5, 10, 20, 30, 45, 60)


def checkpoints(args, runs):
    """convergence_checkpoints.csv / .md: per log and version, the mean full-log objective of the best tree so far
    at fixed generations (the quality of the search per generation) and at fixed seconds (with its cost), over the
    seeds that got that far (a generation is shown only when every seed reached it)."""
    rows = []
    for log in LOGS:
        for v in VERSIONS:
            rs = [runs[k] for k in runs if k[0] == log and k[1] == v]
            if not rs:
                continue
            row = {"Log": log, "Version": v, "Runs": len(rs)}
            for g in CHECK_GENERATIONS:
                vals = [value_at(c, g, 0) for c, e in rs if e[0] >= g]
                row[f"gen {g}"] = round(statistics.mean(vals), 3) if len(vals) == len(rs) and None not in vals else ""
            for t in CHECK_SECONDS:
                vals = [value_at(c, t, 1) for c, _ in rs]
                row[f"{t} s"] = round(statistics.mean(vals), 3) if None not in vals else ""
            rows.append(row)
    if not rows:
        return
    stem = os.path.join(args.out_dir, "convergence_checkpoints")
    with open(stem + ".csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    cols = list(rows[0])
    with open(stem + ".md", "w", encoding="utf-8") as fh:
        fh.write("# Objective at fixed generations and seconds\n\nMean over the seeds of GTM's objective (full log) "
                 "of the best tree so far. A generation column is empty when a seed did not reach it; a seconds "
                 "column is empty when a seed had no generation by then.\n\n")
        fh.write("| " + " | ".join(cols) + " |\n|" + "---|" * len(cols) + "\n")
        for r in rows:
            fh.write("| " + " | ".join(str(r[c]) for c in cols) + " |\n")
    print(f"wrote {stem}.md")


def gnn_summary(args):
    """gnn_summary.md (run_validation.gnn_summary): the GNN chooser's share of the run time per log and version."""
    V.gnn_summary(args.out_dir, LOGS)


def paired(args, runs):
    """convergence_paired.md / .csv: every version against the first (same log and seed): the difference of the
    full-log objective of the best tree so far at fixed generations and seconds, per log and over all logs (mean,
    median, wins / losses, Wilcoxon p); and the runs whose full-log objective fell by more than DROP points from its
    highest value during the run (the best tree on the filtered log got worse on the whole log)."""
    versions = list(VERSIONS)
    if len(versions) < 2:
        return
    pairs = V.pairs_of(versions, getattr(args, "pairs", []))
    points = [("gen", g) for g in (10, 25, 50, 100)] + [("s", t) for t in (10, 20, 30, 60)]

    def value(changes, end, kind, x):
        if kind == "gen":
            return value_at(changes, x, 0) if end[0] >= x else None
        return value_at(changes, x, 1)
    rows, lines = [], [f"# Every version against {versions[0]}" + (" (and the pairs of --pairs)"
                                                                   if len(pairs) > len(versions) - 1 else ""), "",
                       "Difference of GTM's objective on the full log of the best tree so far (version minus the "
                       "one it is compared with, same log and seed), at fixed generations and seconds. Wins / losses: "
                       "pairs more than 0.05 higher / lower. A generation is compared only where both runs reached "
                       "it.", ""]
    for base, new in pairs:
        lines += [f"## {new} against {base}", "",
                  "| Log | " + " | ".join(f"{'gen ' if k == 'gen' else ''}{x}{' s' if k == 's' else ''}"
                                         for k, x in points) + " |",
                  "|---|" + "---|" * len(points)]
        pooled = {p: [] for p in points}
        for log in list(LOGS) + ["All logs"]:
            cells = []
            for p in points:
                if log == "All logs":
                    diffs = pooled[p]
                else:
                    diffs = []
                    for (lg, v, sd), (changes, end) in runs.items():
                        if lg != log or v != base or (lg, new, sd) not in runs:
                            continue
                        c2, e2 = runs[(lg, new, sd)]
                        a, b = value(changes, end, *p), value(c2, e2, *p)
                        if a is not None and b is not None:
                            diffs.append(b - a)
                    pooled[p] += diffs
                if diffs:
                    pv = V.wilcoxon_p(diffs)
                    cells.append(f"{statistics.mean(diffs):+.2f} [{statistics.median(diffs):+.2f}] "
                                 f"{sum(d > 0.05 for d in diffs)}/{sum(d < -0.05 for d in diffs)}"
                                 f"{' p ' + format(pv, '.3f') if log == 'All logs' or len(diffs) >= 6 else ''}")
                    rows.append({"version": new, "against": base, "log": log, "point": f"{p[0]} {p[1]}",
                                 "pairs": len(diffs),
                                 "mean": round(statistics.mean(diffs), 4), "median": round(statistics.median(diffs), 4),
                                 "wins": sum(d > 0.05 for d in diffs), "losses": sum(d < -0.05 for d in diffs),
                                 "p": round(pv, 4)})
                else:
                    cells.append("-")
            lines.append(f"| {log} | " + " | ".join(cells) + " |")
        lines.append("")
    lines += [f"## Full-log drops (best tree so far fell by more than {DROP} points on the full log during the run)",
              "", "| Version | Runs | Runs with a drop | Largest drop | Where |", "|---|---|---|---|---|"]
    for v in versions:
        drops = []
        n = 0
        for (lg, vv, sd), (changes, _) in runs.items():
            if vv != v:
                continue
            n += 1
            full = [c[2] for c in changes]
            drop = max(full) - full[-1]
            if drop > DROP:
                drops.append((drop, lg, sd))
        where = ", ".join(f"{lg} seed {sd} ({d:.1f})" for d, lg, sd in sorted(drops, reverse=True)[:6])
        lines.append(f"| {v} | {n} | {len(drops)} | {max([d for d, _, _ in drops], default=0):.1f} | {where} |")
    stem = os.path.join(args.out_dir, "convergence_paired")
    if rows:
        with open(stem + ".csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    with open(stem + ".md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"wrote {stem}.md")


DROP = 1.0


def stagnation_figures(args):
    """Per version: the curves of every seed and where GTM's stagnation stop (limit 50, +0.05; as in the benchmark)
    would have ended each run (plot_stagnation.py), with seconds on a log and on a linear axis."""
    import plot_stagnation
    for v in VERSIONS:
        for linear in (False, True):
            plot_stagnation.draw(args.out_dir, v, limit=args.stagnation_figure_limit, linear=linear, verbose=False)
    print("wrote stagnation_<version>.png/.pdf and stagnation_<version>_linear.png/.pdf")


# ------------------------------------------------------------------------------------------------ main
VERSIONS = {}


def main():
    ap = argparse.ArgumentParser(description="Convergence of each version on the benchmark (or validation) logs.")
    ap.add_argument("--versions", nargs="+", default=V.DEFAULT_VERSIONS,
                    help="NAME=FOLDER of each version (as in run_validation.py)")
    ap.add_argument("--log-set", choices=["benchmark", "validation"], default="benchmark",
                    help="the 10 benchmark logs (default) or the validation logs (choosing GNN settings)")
    ap.add_argument("--logs-dir", default=None, help="folder of the logs (default: test/ or bo_candidates/)")
    ap.add_argument("--out-dir", default=os.path.join(HERE, "results_convergence"))
    ap.add_argument("--logs", nargs="+", default=None, help="only these benchmark logs")
    ap.add_argument("--pairs", nargs="*", default=[],
                    help="more paired comparisons A:B (B against A) besides every version against the first")
    ap.add_argument("--seeds", type=int, default=11)
    ap.add_argument("--seed-start", type=int, default=0,
                    help="first seed (default 0): the runs use seeds seed-start ... seed-start + seeds - 1")
    ap.add_argument("--time-limit", type=float, default=60, help="seconds per run (default 60)")
    ap.add_argument("--stagnation-limit", type=int, default=None,
                    help="stop a run after this many generations without improvement (default: never)")
    ap.add_argument("--workers", type=int, default=0, help="most runs at the same time (default: all cores)")
    V.add_memory_options(ap)
    ap.add_argument("--stagnation-figure-limit", type=int, default=50,
                    help="the stagnation limit whose stops the stagnation figures show (default 50, as in GTM)")
    ap.add_argument("--plot-only", action="store_true")
    args = ap.parse_args()
    LOGS.clear()
    LOGS.update(V.LOG_SETS[args.log_set][0])
    args.logs_dir = args.logs_dir or os.path.join(ROOT, "GNN", "GNN_training", "event_logs", V.LOG_SETS[args.log_set][1])
    args.logs = args.logs or list(LOGS)
    args.out_dir = os.path.abspath(args.out_dir)
    os.makedirs(args.out_dir, exist_ok=True)

    settings = {}
    for i, spec in enumerate(args.versions):
        v, folder = spec.split("=", 1)
        folder = V.study_folder(v, folder)
        path = os.path.join(folder, "best_parameters_bo.csv")
        if not os.path.exists(path):
            sys.exit(f"missing {path} (version {v})")
        settings[v] = V.load_settings(path, v)
        VERSIONS[v] = folder
        V.COLOR[v] = V.PALETTE[i % len(V.PALETTE)]
    if args.plot_only:
        build_outputs(args)
        return

    V.LOGS.clear()
    V.LOGS.update(LOGS)
    for lg in args.logs:
        if not os.path.exists(os.path.join(args.logs_dir, V.FILES[lg])):
            sys.exit(f"missing log {lg}: {os.path.join(args.logs_dir, V.FILES[lg])}")
    done = {(r["log"], r["version"], int(r["seed"])) for r in C.read_csv(os.path.join(args.out_dir, "convergence_points.csv"))
            if r["kind"] == "end" and r["status"] == "ok"}
    tasks = [dict(log=lg, version=v, seed=seed, logs_dir=args.logs_dir, settings=settings[v],
                  time_limit=args.time_limit, stagnation_limit=args.stagnation_limit)
             for seed in range(args.seed_start, args.seed_start + args.seeds) for lg in args.logs for v in VERSIONS if (lg, v, seed) not in done]
    V.start_memory(args, [])  # the convergence runs record no memory: start from --memory-from (a benchmark's runs)
    cores, _ = C.physical_cores()
    workers = args.workers or cores
    budget = (args.memory_gb or V.memory_limit_gb()) * args.memory_share
    print(f"{len(tasks)} runs to do, at most {workers} at a time, within {budget:.0f} GB of estimated memory")
    if tasks:
        pending, running, i = list(tasks), {}, 0
        with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context("spawn"), max_tasks_per_child=1) as pool:
            while pending or running:
                j = 0
                while j < len(pending) and len(running) < workers:
                    need = V.estimate_gb(pending[j], args)
                    if not running or sum(running.values()) + need <= budget:
                        running[pool.submit(run, pending[j])] = need
                        pending.pop(j)
                    else:
                        j += 1
                done_now, _ = wait(list(running), return_when=FIRST_COMPLETED)
                for fut in done_now:
                    running.pop(fut)
                    i += 1
                    rows = fut.result()
                    gnn = rows[-1].pop("gnn", None)
                    C.append_rows(os.path.join(args.out_dir, "convergence_points.csv"), POINT_FIELDS, rows)
                    if gnn:
                        kinds = gnn.pop("kinds", {})
                        stat = dict({k: rows[-1][k] for k in ("log", "version", "seed")},
                                    **{k: (round(v, 4) if isinstance(v, float) else v) for k, v in gnn.items()},
                                    **{f"kind_{k}": n for k, n in kinds.items()})
                        C.append_rows(os.path.join(args.out_dir, "gnn_stats.csv"), list(stat), [stat])
                    end = rows[-1]
                    print(f"[{time.strftime('%H:%M:%S')}] {i}/{len(tasks)} {end['log']} {end['version']} seed "
                          f"{end['seed']}: {end['status']} {end.get('generation', '?')} gens, full objective "
                          f"{end.get('full_objective', '-')} {end.get('error', '')}", flush=True)
    build_outputs(args)


if __name__ == "__main__":
    main()
