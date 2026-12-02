"""Statistics of every event log the thesis uses (benchmark, tuning and validation logs): a table and figures.

Each .xes file is read the way GTM reads it (src/EventLog.load_xes: every event's concept:name, no lifecycle
filtering), but streamed, so the large logs (2017, 2019) fit in little memory.

Per log:
    cases, events, activities          number of traces, events and different activities
    variants                           different traces (sequences of activities)
    variants_per_case                  variants / cases (1 = every case is its own variant)
    events_per_case_mean/median/max    trace length
    variant_length_mean                mean length of the different variants
    singleton_variants                 share of the variants that occur in exactly one case
    top_variant_cases                  share of the cases that follow the most frequent variant
    top10_variants_cases               share of the cases that follow one of the 10 most frequent variants
    variants_for_80                    how many of the most frequent variants cover 80 % of the cases
    df_relations                       different directly-follows pairs (a, b)
    cases_with_repeats                 share of the cases in which some activity occurs more than once (loops)
    first_date, last_date              the period the log covers

Outputs (--out-dir, default tests/log_stats):
    log_stats.csv            one row per log (also the cache: logs already in it are not read again)
    log_stats.md / .tex      the table (the .tex needs booktabs)
    log_overview.png / .pdf  cases against variants, and per log trace length, variants per case and activities

Usage (from the repository root):
    python tests/log_stats/log_stats.py
    python tests/log_stats/log_stats.py --plot-only
"""
import argparse
import csv
import os
import statistics
import sys
import time
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))

# name -> (folder under the event-logs folder, file, role)
LOGS = {
    "2020-rfp": ("test", "RequestForPayment.xes", "benchmark"),
    "2020-dd": ("test", "DomesticDeclarations.xes", "benchmark"),
    "2013-op": ("test", "BPI_Challenge_2013_open_problems.xes", "benchmark"),
    "2020-ptc": ("test", "PrepaidTravelCost.xes", "benchmark"),
    "RTF": ("test", "Road_Traffic_Fine_Management_Process.xes", "benchmark"),
    "2020-id": ("test", "InternationalDeclarations.xes", "benchmark"),
    "2020-pl": ("test", "PermitLog.xes", "benchmark"),
    "2013-i": ("test", "BPI_Challenge_2013_incidents.xes", "benchmark"),
    "2019": ("test", "BPI_Challenge_2019.xes", "benchmark"),
    "2017": ("test", "BPI Challenge 2017.xes", "benchmark"),
    "2013-cp": ("test", "BPI_Challenge_2013_closed_problems.xes", "tuning"),
    "2012": ("test", "BPI_Challenge_2012.xes", "tuning"),
    "Sepsis": ("test", "Sepsis Cases - Event Log.xes", "tuning"),
    "BPIC14_f": ("bo_candidates", "BPIC14_f.xes", "tuning"),
    "BPIC15_3f": ("bo_candidates", "BPIC15_3f.xes", "tuning"),
    "BPIC15_1f": ("bo_candidates", "BPIC15_1f.xes", "validation"),
    "BPIC15_2f": ("bo_candidates", "BPIC15_2f.xes", "validation"),
    "BPIC15_4f": ("bo_candidates", "BPIC15_4f.xes", "validation"),
    "BPIC15_5f": ("bo_candidates", "BPIC15_5f.xes", "validation"),
    "Receipt": ("bo_candidates", "Receipt phase of an environmental permit application process (‘WABO’), "
                                 "CoSeLoG project.xes", "validation"),
    "HospBilling": ("bo_candidates", "Hospital Billing - Event Log.xes", "validation"),
}
PAPER_TUNING = {"2013-cp", "2012", "Sepsis"}  # the logs the GTM paper tuned on
ROLES = ["benchmark", "tuning", "validation"]
COLORS = {"benchmark": "#0072B2", "tuning": "#D55E00", "validation": "#009E73"}  # Okabe-Ito (colour-blind safe)
MARKERS = {"benchmark": "o", "tuning": "s", "validation": "^"}
# labels in the scatter plot: offsets (points) and alignment where neighbours would overlap
LABEL_OFFSETS = {"2013-i": (-6, 5, "right"), "2020-pl": (6, -5, "left"), "Sepsis": (-6, 0, "right"),
                 "2013-cp": (6, -5, "left"), "2020-ptc": (6, 4, "left"), "2013-op": (-6, 0, "right"),
                 "2020-rfp": (-6, 0, "right"), "2017": (-6, 0, "right"), "BPIC15_1f": (6, 6, "left")}
LABEL_TEXT = {"BPIC15_1f": "BPIC15_1f, 2f, 4f, 5f"}
LABEL_SKIP = {"BPIC15_2f", "BPIC15_4f", "BPIC15_5f"}  # labelled together with BPIC15_1f
FIELDS = ["log", "role", "paper_tuning", "file", "cases", "events", "activities", "variants", "variants_per_case",
          "events_per_case_mean", "events_per_case_median", "events_per_case_max", "variant_length_mean",
          "singleton_variants", "top_variant_cases", "top10_variants_cases", "variants_for_80", "df_relations",
          "cases_with_repeats", "first_date", "last_date", "seconds_to_read"]


def local(tag):
    return tag.rsplit("}", 1)[-1]


def read_traces(path):
    """Yields (activities, dates) per trace, streaming the file."""
    try:
        from lxml import etree as ET
        it = ET.iterparse(path, events=("end",), huge_tree=True)
    except ImportError:
        import xml.etree.ElementTree as ET
        it = ET.iterparse(path, events=("end",))
    for _, elem in it:
        if local(elem.tag) != "trace":
            continue
        acts, dates = [], []
        for ev in elem:
            if local(ev.tag) != "event":
                continue
            act = ""
            for attr in ev:
                key = attr.get("key")
                if key == "concept:name":
                    act = attr.get("value")
                elif key == "time:timestamp":
                    dates.append(attr.get("value", "")[:10])
            acts.append(act)
        yield tuple(acts), dates
        elem.clear()
        parent = elem.getparent() if hasattr(elem, "getparent") else None
        if parent is not None:
            while elem.getprevious() is not None:
                del parent[0]


def stats(name, path):
    t0 = time.time()
    variants = Counter()
    lengths = []
    first, last = None, None
    for acts, dates in read_traces(path):
        variants[acts] += 1
        lengths.append(len(acts))
        dates = [d for d in dates if d]
        if dates:
            lo, hi = min(dates), max(dates)
            first = lo if first is None or lo < first else first
            last = hi if last is None or hi > last else last
    cases = len(lengths)
    activities, df = set(), set()
    repeats = 0
    for v, n in variants.items():
        activities.update(v)
        df.update(zip(v, v[1:]))
        if len(set(v)) < len(v):
            repeats += n
    ranked = [n for _, n in variants.most_common()]
    covered, k80 = 0, 0
    for n in ranked:
        covered += n
        k80 += 1
        if covered >= 0.8 * cases:
            break
    role = LOGS[name][2]
    return {"log": name, "role": role, "paper_tuning": "yes" if name in PAPER_TUNING else "",
            "file": os.path.basename(path), "cases": cases, "events": sum(lengths), "activities": len(activities),
            "variants": len(variants), "variants_per_case": round(len(variants) / cases, 4),
            "events_per_case_mean": round(statistics.mean(lengths), 2),
            "events_per_case_median": statistics.median(lengths), "events_per_case_max": max(lengths),
            "variant_length_mean": round(statistics.mean(len(v) for v in variants), 2),
            "singleton_variants": round(sum(1 for n in ranked if n == 1) / len(variants), 4),
            "top_variant_cases": round(ranked[0] / cases, 4), "top10_variants_cases": round(sum(ranked[:10]) / cases, 4),
            "variants_for_80": k80, "df_relations": len(df), "cases_with_repeats": round(repeats / cases, 4),
            "first_date": first or "", "last_date": last or "", "seconds_to_read": round(time.time() - t0, 1)}


# ------------------------------------------------------------------------------------------------ outputs
def fmt_int(x):
    return f"{int(x):,}"


def pct(x):
    return f"{100 * float(x):.1f}"


def table(rows, out_dir):
    cols = [("Log", lambda r: r["log"] + (" *" if r["paper_tuning"] else "")),
            ("Cases", lambda r: fmt_int(r["cases"])), ("Events", lambda r: fmt_int(r["events"])),
            ("Activities", lambda r: r["activities"]), ("Variants", lambda r: fmt_int(r["variants"])),
            ("Variants / cases (%)", lambda r: pct(r["variants_per_case"])),
            ("Events / case (mean, max)", lambda r: f"{float(r['events_per_case_mean']):.1f}, {r['events_per_case_max']}"),
            ("Top-10 variants' cases (%)", lambda r: pct(r["top10_variants_cases"])),
            ("Variants for 80 % of cases", lambda r: fmt_int(r["variants_for_80"])),
            ("Singleton variants (%)", lambda r: pct(r["singleton_variants"])),
            ("DF relations", lambda r: fmt_int(r["df_relations"])),
            ("Cases with repeats (%)", lambda r: pct(r["cases_with_repeats"])),
            ("Period", lambda r: f"{r['first_date'][:7]} – {r['last_date'][:7]}" if r["first_date"] else "–")]
    md = ["# Event logs", "",
          "Read as GTM reads them (every event's activity name). * = one of the GTM paper's 3 tuning logs. "
          "Variants / cases: 100 % = every case is its own variant. DF relations: different directly-follows pairs. "
          "Cases with repeats: some activity occurs more than once in the case (a loop).", ""]
    tex = ["% needs \\usepackage{booktabs}", "\\begin{table}[ht]", "\\centering", "\\scriptsize",
           "\\setlength{\\tabcolsep}{3pt}",
           "\\caption{The event logs. $^{*}$ one of the three logs the GTM paper tuned on. Variants/cases: 100\\,\\% "
           "means every case is its own variant. DF: different directly-follows pairs. Repeats: cases in which an "
           "activity occurs more than once.}", "\\label{tab:event-logs}",
           "\\begin{tabular}{l" + "r" * 11 + "}", "\\toprule",
           "Log & Cases & Events & Act. & Variants & \\shortstack{Var./\\\\cases\\,\\%} & \\shortstack{Events/\\\\case} & "
           "\\shortstack{Max\\\\length} & \\shortstack{Top-10\\\\var.\\,\\%} & \\shortstack{Var. for\\\\80\\,\\%} & "
           "DF & \\shortstack{Repeats\\\\\\%} \\\\", "\\midrule"]
    for role in ROLES:
        mine = [r for r in rows if r["role"] == role]
        if not mine:
            continue
        md += [f"## {role.capitalize()} logs", "", "| " + " | ".join(c for c, _ in cols) + " |",
               "|" + "---|" * len(cols)]
        md += ["| " + " | ".join(str(f(r)) for _, f in cols) + " |" for r in mine]
        md.append("")
        tex.append(f"\\multicolumn{{12}}{{l}}{{\\textit{{{role.capitalize()} logs}}}} \\\\")
        for r in mine:
            name = r["log"].replace("_", "\\_") + ("$^{*}$" if r["paper_tuning"] else "")
            tex.append(" & ".join([name, fmt_int(r["cases"]).replace(",", "{,}"), fmt_int(r["events"]).replace(",", "{,}"),
                                   str(r["activities"]), fmt_int(r["variants"]).replace(",", "{,}"),
                                   pct(r["variants_per_case"]), f"{float(r['events_per_case_mean']):.1f}",
                                   str(r["events_per_case_max"]), pct(r["top10_variants_cases"]),
                                   fmt_int(r["variants_for_80"]).replace(",", "{,}"),
                                   fmt_int(r["df_relations"]).replace(",", "{,}"), pct(r["cases_with_repeats"])])
                       + " \\\\")
        tex.append("\\midrule" if role != ROLES[-1] else "\\bottomrule")
    if tex[-1] == "\\midrule":
        tex[-1] = "\\bottomrule"
    tex += ["\\end{tabular}", "\\end{table}"]
    with open(os.path.join(out_dir, "log_stats.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(md) + "\n")
    with open(os.path.join(out_dir, "log_stats.tex"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(tex) + "\n")


def figures(rows, out_dir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": "#888888", "axes.labelcolor": "#333333", "xtick.color": "#555555",
                         "ytick.color": "#555555"})
    order = [r for role in ROLES for r in rows if r["role"] == role]
    fig = plt.figure(figsize=(11, 7.2))
    outer = fig.add_gridspec(1, 2, width_ratios=[2.1, 3], wspace=0.2)
    gs = outer[0, 1].subgridspec(1, 3, wspace=0.12)

    # cases against variants (log-log), with the line variants = cases
    ax = fig.add_subplot(outer[0, 0])
    xs = [int(r["cases"]) for r in rows]
    ys = [int(r["variants"]) for r in rows]
    lo, hi = min(xs) / 2, max(xs) * 2
    ax.plot([lo, hi], [lo, hi], color="#bbbbbb", linewidth=1, linestyle="--", zorder=1)
    ax.text(max(ys) * 2.4 / 1.15, max(ys) * 2.4, "variants = cases", color="#888888", fontsize=7.5, ha="right", va="bottom")
    for r in rows:
        ax.scatter(int(r["cases"]), int(r["variants"]), s=46, color=COLORS[r["role"]], marker=MARKERS[r["role"]],
                   edgecolor="white", linewidth=1.2, zorder=3)
        if r["log"] in LABEL_SKIP:
            continue
        dx, dy, ha = LABEL_OFFSETS.get(r["log"], (6, 0, "left"))
        text = LABEL_TEXT.get(r["log"], r["log"]) + ("*" if r["paper_tuning"] else "")
        ax.annotate(text, (int(r["cases"]), int(r["variants"])), textcoords="offset points", xytext=(dx, dy),
                    fontsize=7.5, color="#333333", ha=ha, va="center")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(lo, hi)
    ax.set_ylim(min(ys) / 1.6, max(ys) * 3)
    ax.set_xlabel("Cases")
    ax.set_ylabel("Variants (different traces)")
    ax.set_title("Size and variability", fontsize=10, loc="left")
    ax.grid(True, which="major", color="#eeeeee", linewidth=0.8)
    ax.set_axisbelow(True)

    # per log: three measures as horizontal bars, grouped by role
    names = [r["log"] + ("*" if r["paper_tuning"] else "") for r in order]
    ypos, y, prev = [], 0, None
    for r in order:
        if prev is not None and r["role"] != prev:
            y += 0.8
        ypos.append(y)
        y += 1
        prev = r["role"]
    panels = [("events_per_case_mean", "Events per case (mean)", lambda v: f"{v:.1f}", False),
              ("variants_per_case", "Variants / cases (%)", lambda v: f"{100 * v:.1f}" if v < 0.1 else f"{100 * v:.0f}", True),
              ("activities", "Activities", lambda v: f"{v:.0f}", False)]
    for i, (field, title, label, is_share) in enumerate(panels):
        ax = fig.add_subplot(gs[0, i])
        vals = [float(r[field]) for r in order]
        ax.barh(ypos, [100 * v if is_share else v for v in vals], height=0.72,
                color=[COLORS[r["role"]] for r in order], edgecolor="white", linewidth=1)
        top = max(100 * v if is_share else v for v in vals)
        for yy, v in zip(ypos, vals):
            ax.text((100 * v if is_share else v) + top * 0.02, yy, label(v), va="center", fontsize=7, color="#333333")
        ax.set_xlim(0, top * 1.25)
        ax.set_yticks(ypos)
        ax.set_yticklabels(names if i == 0 else [], fontsize=7.5)
        ax.invert_yaxis()
        ax.set_title(title, fontsize=9, loc="left")
        ax.tick_params(axis="y", length=0)
        ax.grid(True, axis="x", color="#eeeeee", linewidth=0.8)
        ax.set_axisbelow(True)
        if i == 0:
            ax.yaxis.set_tick_params(pad=2)
    handles = [Line2D([], [], marker=MARKERS[r], color=COLORS[r], linestyle="", markersize=7,
                      label=f"{r.capitalize()} logs ({sum(1 for x in rows if x['role'] == r)})") for r in ROLES]
    fig.legend(handles=handles, loc="upper center", ncol=3, frameon=False, fontsize=9, bbox_to_anchor=(0.5, 1.0))
    fig.text(0.01, 0.005, "* one of the GTM paper's 3 tuning logs", fontsize=7.5, color="#666666")
    fig.subplots_adjust(left=0.06, right=0.99, top=0.9, bottom=0.08)
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(out_dir, f"log_overview.{ext}"), dpi=200)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description="Statistics of the event logs: table and figures.")
    ap.add_argument("--event-logs-dir", default=os.path.join(ROOT, "GNN", "GNN_training", "event_logs"))
    ap.add_argument("--out-dir", default=HERE)
    ap.add_argument("--logs", nargs="+", default=list(LOGS), help="only these logs")
    ap.add_argument("--plot-only", action="store_true", help="only the table and figures from log_stats.csv")
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    path = os.path.join(args.out_dir, "log_stats.csv")
    have = {}
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as fh:
            have = {r["log"]: r for r in csv.DictReader(fh)}
    if not args.plot_only:
        for name in args.logs:
            if name in have:
                continue
            folder, file, _ = LOGS[name]
            f = os.path.join(args.event_logs_dir, folder, file)
            if not os.path.exists(f):
                print(f"missing {name}: {f}", file=sys.stderr)
                continue
            print(f"reading {name} ...", flush=True)
            have[name] = stats(name, f)
            new = not os.path.exists(path)
            with open(path, "a", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=FIELDS)
                if new:
                    w.writeheader()
                w.writerow(have[name])
            r = have[name]
            print(f"  {name}: {r['cases']} cases, {r['events']} events, {r['activities']} activities, "
                  f"{r['variants']} variants ({r['seconds_to_read']} s)", flush=True)
    rows = [have[n] for n in LOGS if n in have]
    if rows:
        table(rows, args.out_dir)
        figures(rows, args.out_dir)
        print(f"wrote log_stats.csv/.md/.tex and log_overview.png/.pdf in {args.out_dir}")


if __name__ == "__main__":
    main()
