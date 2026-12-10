"""Where the stagnation stop would end each run, drawn on the convergence curves of one version.

The convergence test runs every run for the full time limit without the stagnation stop, so its saved curves
(convergence_points.csv) show what a run would have done after the stop. Stopping does not change anything a run does
before the stop, so the stop can be placed on the curve exactly: GeneticAlgorithm's rule is applied to the recorded
best filtered-log objective per generation (the counter resets when the best rises by more than --epsilon; the run
stops after --limit generations without a reset). The time of the stop is interpolated between recorded generations.

One panel per log: every seed's best full-log objective over time (thin), their mean (thick, from the time every seed
has its first generation), and each seed's stop (dot on its curve). The text in a panel: the median time of the stop
and how much the full-log objective still rose from the stop to the end of the run (mean over the seeds).

Since 7 Dec 2026 the convergence test's runs stop by stagnation themselves (no time limit; <folder>_no_limit, and the
same runs cut at 60 s in <folder>): the end row of each run says why it ended (stop = stagnation or time). A run that
stopped by stagnation gets its dot where it ended; one cut at the time limit gets none. Each seed's curve ends where the
run ended, the mean carries a stopped run's final value, and the time axis goes to the time limit or, without one, to
the last run's end. The text in a panel: how many seeds stopped and the median time of the stop (and, for runs without
the stop, the gain after it).

Usage (from the repository root):
    python tests/convergence/plot_stagnation.py tests/convergence/results_convergence_first_population --version Lf_dup
    (--linear: seconds on a linear axis; --limit / --epsilon: another stagnation rule)
"""
import argparse
import bisect
import csv
import os
import statistics
from collections import defaultdict

LOG_ORDER = ["2020-rfp", "2020-dd", "2013-op", "2020-ptc", "RTF", "2020-id", "2020-pl", "2013-i", "2019", "2017"]


def load(folder, version):
    runs = defaultdict(list)
    with open(os.path.join(folder, "convergence_points.csv"), newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["version"] == version and r["status"] == "ok":
                runs[(r["log"], int(r["seed"]))].append(r)
    out = {}
    for key, rows in runs.items():
        ch = sorted((r for r in rows if r["kind"] == "change"), key=lambda r: int(r["generation"]))
        end = [r for r in rows if r["kind"] == "end"]
        if not ch or not end:
            continue
        out[key] = dict(gen=[int(r["generation"]) for r in ch], time=[float(r["time_s"]) for r in ch],
                        filt=[float(r["filtered_objective"]) for r in ch],
                        full=[float(r["full_objective"]) for r in ch],
                        end_gen=int(end[0]["generation"]), end_time=float(end[0]["time_s"]),
                        stop=end[0].get("stop") or "")   # why the run ended (empty: files before 7 Dec 2026)
    return out


def stop_of(run, limit, eps):
    """(time, full-log objective) where the stagnation rule stops the run, or None if it runs to the end. A run that
    did stop by stagnation (its end row says so): where it ended."""
    if run.get("stop") == "stagnation":
        return run["end_time"], run["full"][-1]
    last_reset, prev = 0, run["filt"][0]
    for g, f in zip(run["gen"][1:], run["filt"][1:]):
        if g >= last_reset + limit:
            break
        if f > prev + eps:
            last_reset = g
        prev = f
    stop = last_reset + limit
    if stop >= run["end_gen"]:
        return None
    i = bisect.bisect_right(run["gen"], stop) - 1
    gens = run["gen"] + [run["end_gen"]]
    times = run["time"] + [run["end_time"]]
    j = bisect.bisect_right(gens, stop)
    t = times[j - 1] + (times[j] - times[j - 1]) * (stop - gens[j - 1]) / max(gens[j] - gens[j - 1], 1)
    return t, run["full"][i]


def value_at(run, t):
    i = bisect.bisect_right(run["time"], t) - 1
    return run["full"][i] if i >= 0 else None


def main():
    ap = argparse.ArgumentParser(description="Stagnation stops on the convergence curves of one version.")
    ap.add_argument("folder", help="a convergence result folder (with convergence_points.csv)")
    ap.add_argument("--version", required=True)
    ap.add_argument("--limit", type=int, default=50, help="stagnation limit (default 50, as in GTM)")
    ap.add_argument("--epsilon", type=float, default=0.05, help="improvement that resets the counter (default 0.05)")
    ap.add_argument("--linear", action="store_true", help="seconds on a linear axis (default: log scale)")
    ap.add_argument("--out", default=None, help="default <folder>/stagnation_<version>[_linear].png")
    ap.add_argument("--time-limit", type=float, default=60,
                    help="the runs' time limit or where they were cut (default 60; 0: none, a <folder>_no_limit)")
    args = ap.parse_args()
    draw(args.folder, args.version, args.limit, args.epsilon, args.linear, args.out, time_limit=args.time_limit or None)


def draw(folder, version, limit=50, epsilon=0.05, linear=False, out=None, verbose=True, time_limit=60):
    """The figure for one version of a convergence result folder (also called by run_convergence.py). time_limit:
    the runs' time limit, or where they were cut (None: no time limit)."""
    import types
    args = types.SimpleNamespace(folder=folder, version=version, limit=limit, epsilon=epsilon, linear=linear, out=out)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    runs = load(args.folder, args.version)
    if not runs:
        return None
    stopping = any(r["stop"] for r in runs.values())   # runs with the stagnation stop (since 7 Dec 2026)
    right = time_limit if time_limit else max(r["end_time"] for r in runs.values())   # the time axis' end
    style = plt.rc_context({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False,
                            "axes.edgecolor": "#888888", "xtick.color": "#555555", "ytick.color": "#555555",
                            "axes.labelcolor": "#333333"})   # for this figure only (not the caller's later ones)
    style.__enter__()
    try:
        return _draw(args, runs, plt, np, matplotlib, stopping, right, time_limit, verbose)
    finally:
        style.__exit__(None, None, None)


def _draw(args, runs, plt, np, matplotlib, stopping, right, time_limit, verbose):
    logs = [lg for lg in LOG_ORDER if any(k[0] == lg for k in runs)] + sorted(
        {k[0] for k in runs} - set(LOG_ORDER))
    ncol = 5
    nrow = (len(logs) + ncol - 1) // ncol
    fig, axes = plt.subplots(nrow, ncol, figsize=(13, 3.1 * nrow), squeeze=False)
    blue, light, orange = "#0072B2", "#9cc3e0", "#D55E00"
    summary = []
    for ax, lg in zip(axes.flat, logs):
        mine = {s: r for (l, s), r in runs.items() if l == lg}
        stops = {s: stop_of(r, args.limit, args.epsilon) for s, r in mine.items()}
        for s, r in mine.items():
            xs = r["time"] + [r["end_time"]]
            ys = r["full"] + [r["full"][-1]]
            ax.step(xs, ys, where="post", color=light, linewidth=0.7, alpha=0.8, zorder=1)
        start = max(r["time"][0] for r in mine.values())
        # the mean: up to where every seed ran (runs without the stop), or with a stopped run's final value carried
        # on, up to the time limit or the last seed's end
        end = (min(time_limit or right, max(r["end_time"] for r in mine.values())) if stopping
               else min(r["end_time"] for r in mine.values()))
        end = max(end, start)
        grid = np.linspace(start, end, 600) if args.linear else np.geomspace(max(start, 0.01), end, 300)
        mean = [statistics.mean(value_at(r, t) for r in mine.values()) for t in grid]
        ax.plot(grid, mean, color=blue, linewidth=2, zorder=2)
        pts = [v for v in stops.values() if v is not None]
        if pts:
            ax.scatter([p[0] for p in pts], [p[1] for p in pts], s=22, color=orange, edgecolor="white",
                       linewidth=0.9, zorder=3)
        gains = [r["full"][-1] - stops[s][1] for s, r in mine.items() if stops[s] is not None]
        if stopping:   # the median over the seeds that stopped (a seed cut at the time limit did not)
            times = [p[0] for p in pts]
        else:
            times = [stops[s][0] if stops[s] is not None else r["end_time"] for s, r in mine.items()]
        median_stop = statistics.median(times) if times else None
        if median_stop is not None:
            ax.axvline(median_stop, color=orange, linewidth=0.9, linestyle=":", zorder=0)
        n_stop = len(pts)
        gain = statistics.mean(gains) if gains else 0.0
        if stopping:
            by = f" by {time_limit:g} s" if time_limit else ""
            text = f"stopped {n_stop}/{len(mine)}{by}" + (f", median {median_stop:.1f} s" if times else "")
        else:
            text = f"stops {n_stop}/{len(mine)}, median {median_stop:.1f} s\ngain after stop: {gain:+.2f}"
        ax.text(0.98, 0.04, text, transform=ax.transAxes, ha="right", va="bottom",
                fontsize=7, color="#333333",
                bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="none", alpha=0.85))
        summary.append((lg, n_stop, len(mine), median_stop if median_stop is not None else float("nan"), gain))
        if not stopping or time_limit == 60:   # as before: 0-60 s
            if args.linear:
                ax.set_xlim(0, 61)
                ax.set_xticks([0, 10, 20, 30, 40, 50, 60])
            else:
                ax.set_xscale("log")
                ax.set_xlim(min(r["time"][0] for r in mine.values()) * 0.8, 65)
                ax.set_xticks([0.1, 1, 10, 60])
                ax.set_xticklabels(["0.1", "1", "10", "60"])
                ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
        else:   # to this log's last seed (no time limit) or another time limit
            far = time_limit or max(r["end_time"] for r in mine.values())
            if args.linear:
                ax.set_xlim(0, far * 1.02)
            else:
                ax.set_xscale("log")
                ax.set_xlim(min(r["time"][0] for r in mine.values()) * 0.8, far * 1.1)
                ticks = [t for t in (0.1, 1, 10, 100, 1000) if ax.get_xlim()[0] <= t <= far * 1.1]
                ax.set_xticks(ticks)
                ax.set_xticklabels([f"{t:g}" for t in ticks])
                ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
        lows = [p[1] for p in pts] + mean
        top = max(max(r["full"]) for r in mine.values())
        ax.set_ylim(min(lows) - 0.25 * (top - min(lows)) - 0.3, top + 0.3)
        ax.set_title(lg, fontsize=9, loc="left")
        ax.grid(True, color="#eeeeee", linewidth=0.7)
        ax.set_axisbelow(True)
    for ax in axes.flat[len(logs):]:
        ax.axis("off")
    for ax in axes[:, 0]:
        ax.set_ylabel("Objective (full log)")
    for ax in axes[-1, :]:
        ax.set_xlabel("Seconds" if args.linear else "Seconds (log scale)")
    from matplotlib.lines import Line2D
    handles = [Line2D([], [], color=light, linewidth=1, label="one seed"),
               Line2D([], [], color=blue, linewidth=2, label="mean over the seeds"),
               Line2D([], [], marker="o", color=orange, markeredgecolor="white", linestyle="", markersize=6,
                      label=(f"where stagnation (limit {args.limit}, +{args.epsilon:g}) stopped the seed" if stopping
                             else f"where stagnation (limit {args.limit}, +{args.epsilon:g}) would stop the seed")),
               Line2D([], [], color=orange, linestyle=":", linewidth=1,
                      label="median stop (of the seeds that stopped)" if stopping else "median stop")]
    fig.legend(handles=handles, loc="upper center", ncol=4, frameon=False, fontsize=8.5, bbox_to_anchor=(0.5, 0.955))
    if stopping:
        title = (f"{args.version}: convergence of every seed until {time_limit:g} s and where the stagnation stop ended "
                 f"each run" if time_limit else f"{args.version}: convergence of every seed without a time limit and "
                 f"where the stagnation stop ended each run")
    else:
        title = f"{args.version}: convergence over the full 60 s and where the stagnation stop would end each run"
    fig.suptitle(title, fontsize=10, y=0.995)
    fig.tight_layout(rect=(0, 0, 1, 0.91))
    out = args.out or os.path.join(args.folder, f"stagnation_{args.version}" + ("_linear" if args.linear else ""))
    fig.savefig(f"{out}.png", dpi=200, bbox_inches="tight")
    plt.close(fig)
    if verbose:
        print(f"wrote {out}.png")
        for lg, n, tot, med, gain in summary:
            print(f"  {lg:9s} stops {n:2d}/{tot}  median {med:5.1f} s  gain after stop {gain:+.3f}")
    return summary


if __name__ == "__main__":
    main()
