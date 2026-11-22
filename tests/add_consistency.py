"""Add "Consistency" columns to the results tables of any of our GTM tests.

Consistency (F1 >= t) = the share of a version's runs on a log that found a good model, i.e. reached F1 >= t on the
full log; one column per threshold t in --threshold (default 0.85, 0.90 and 0.95). It shows how often a run
fails, which the mean or median F1 alone hides: a log where 3 of 5 runs reach 0.95 and 2 get stuck at 0.55 has
consistency 60 %.

Works on the results folder of every test that writes table_runs_<n>.csv and table_summary_{mean,median}_<n>.csv
(validity_bug_fix, no_crossover, crossover_grid, variant_filtering, ...). No runs are needed: it reads the saved
per-run results. For each table_summary_<agg>_<n>.csv in the folder it writes, next to it:

    table_summary_<agg>_<n>_consistency.csv / .md / .tex    the same table with the Consistency columns added

The runs counted for a row are exactly those of the table: same logs, same seeds (0 to n-1), status "ok". The
"Average over all event logs" row is the mean of the per-log consistencies (each log counts equally, as for the
other columns). Each row of the table is matched to its version by log, number of runs and the values in its metric columns, so
the script needs no list of version names. If a folder holds several table_runs files (e.g. a downloaded
"table_runs_11 (1).csv" with rerun seeds), all are read, oldest first, and a later row replaces an earlier one.

Usage (from the repository root):
    python tests/add_consistency.py tests/variant_filtering/results_filtering_mix
    python tests/add_consistency.py tests/no_crossover/results_retry --threshold 0.90          (one column only)
    python tests/add_consistency.py tests/*/results_*          # every results folder at once
    python tests/add_consistency.py tests/variant_filtering/results_filtering_mix --drop "Weighted variants" "Mix + weighted"
        # only some versions: writes table_summary_<agg>_<n>_consistency_selected.*
"""
import argparse
import csv
import glob
import os
import re
import statistics

AVG = "Average over all event logs"
AGGS = {"mean": statistics.mean, "median": statistics.median}


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def pct(x):
    return f"{100 * x:.0f} %"


def runs_files(folder):
    """All per-run table result files in the folder (e.g. table_runs_11.csv and a downloaded "table_runs_11 (1).csv"),
    oldest first, so that a later row for the same (log, version, seed) replaces an earlier one."""
    return sorted(glob.glob(os.path.join(folder, "table_runs*.csv")), key=os.path.getmtime)


def per_version(runs, n_seeds):
    """(log, variant) -> the ok runs with seed < n_seeds (a later row replaces an earlier one)."""
    last = {}
    for r in runs:
        if int(r["seed"]) < n_seeds:
            last[(r["log"], r["variant"], int(r["seed"]))] = r
    out = {}
    for (log, variant, _), r in last.items():
        if r["status"] == "ok" and r.get("f1") not in (None, ""):
            out.setdefault((log, variant), []).append(r)
    return out


# table column -> field in table_runs (all that the row is matched on)
COLUMNS = {"F1-score": "f1", "Fitness": "fitness", "Precision": "precision", "Generalization": "generalization",
           "Simplicity": "simplicity", "Objective Fitness": "objective", "Time (s)": "time_s"}


def match(row, runs_by_version, agg, threshold):
    """Consistency for one table row: find the version of that log whose runs give the same number of runs and the
    same values in every metric column (as rounded in the table), then count its runs with F1 >= threshold."""
    log, n = row["Log Name"], int(row["Runs"])
    cols = [(c, f) for c, f in COLUMNS.items() if row.get(c) not in (None, "")]
    cands = []
    for (lg, v), rs in runs_by_version.items():
        if lg != log or len(rs) != n:
            continue
        if all(abs(round(agg([float(r[f]) for r in rs]), 4) - float(row[c])) < 1e-9 for c, f in cols):
            cands.append(v)
    values = {sum(float(r["f1"]) >= threshold for r in runs_by_version[(log, v)]) / n for v in cands}
    if len(values) != 1:  # no version found, or two versions with the same values but different consistency
        return None
    return values.pop()


def write_md_tex(stem, header, rows, note):
    md = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    tex = [r"\begin{tabular}{ll" + "r" * (len(header) - 2) + "}", r"\toprule",
           " & ".join(header).replace("%", r"\%").replace("≥", r"$\geq$") + r" \\", r"\midrule"]
    last_log = None
    for r in rows:
        first = r[0] if r[0] != last_log else ""
        if r[0] != last_log and last_log is not None:
            tex.append(r"\midrule")
        last_log = r[0]
        cells = [first] + r[1:]
        md.append("| " + " | ".join(cells) + " |")
        tex.append(" & ".join(c.replace("%", r"\%") for c in cells) + r" \\")
    tex += [r"\bottomrule", r"\end{tabular}"]
    with open(stem + ".md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(md) + "\n\n" + note + "\n")
    with open(stem + ".tex", "w", encoding="utf-8") as fh:
        fh.write("\n".join(tex) + "\n% " + note + "\n")
    return md


def process(folder, thresholds, drop=(), suffix=""):
    paths = runs_files(folder)
    if not paths:
        print(f"{folder}: no table_runs*.csv, skipped")
        return
    runs = [r for p in paths for r in read_csv(p)]
    for spath in sorted(glob.glob(os.path.join(folder, "table_summary_*.csv"))):
        m = re.search(r"table_summary_(mean|median)_(\d+)\.csv$", spath) or re.search(r"table_summary_(\d+)\.csv$", spath)
        if m is None:
            continue  # e.g. an earlier _consistency file
        agg_name, n_seeds = (m.group(1), int(m.group(2))) if m.lastindex == 2 else ("median", int(m.group(1)))
        agg = AGGS[agg_name]
        table = read_csv(spath)
        if not table:
            continue
        by_version = per_version(runs, n_seeds)
        cols = {t: f"Consistency (F1 ≥ {t:.2f})" for t in thresholds}
        per_label, unmatched, out_rows = {}, [], []
        for row in table:
            if row["Log Name"] == AVG:
                continue
            found = True
            for t, col in cols.items():
                c = match(row, by_version, agg, t)
                if c is None:
                    found = False
                else:
                    per_label.setdefault((row["Discovery Method"], t), []).append(c)
                row[col] = "" if c is None else round(c, 4)
            if not found:
                unmatched.append(f"{row['Log Name']} / {row['Discovery Method']}")
        for row in table:
            if row["Log Name"] == AVG:
                for t, col in cols.items():
                    vals = per_label.get((row["Discovery Method"], t), [])
                    row[col] = round(statistics.mean(vals), 4) if vals and not unmatched else ""
        table = [row for row in table if row["Discovery Method"] not in drop]
        if not table:
            continue
        stem = spath[:-4] + "_consistency" + suffix
        fields = list(table[0].keys())
        with open(stem + ".csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            w.writerows(table)
        header = ["Log Name", "Discovery Method"] + [f for f in fields if f not in ("Log Name", "Discovery Method", "Runs")]
        for row in table:
            cells = [row["Log Name"], row["Discovery Method"]]
            for f in header[2:]:
                v = row[f]
                if f in cols.values():
                    cells.append(pct(float(v)) if v != "" else "-")
                elif f.startswith("Time"):
                    cells.append(f"{float(v):.1f}" if v != "" else "-")
                else:
                    cells.append(f"{float(v):.2f}" if v != "" else "-")
            out_rows.append(cells)
        note = (f"Consistency (F1 >= t) = share of a version's runs on that log that reached F1 >= t on the full log "
                f"(seeds 0-{n_seeds - 1}, the same runs as the other columns; the other cells are the {agg_name} over "
                f"those runs). {AVG}: mean of the per-log values.")
        if unmatched:
            note += " Could not be matched to its runs (left empty): " + "; ".join(unmatched) + "."
        md = write_md_tex(stem, header, out_rows, note)
        print(f"\n{os.path.basename(stem)}.md\n" + "\n".join(md) + "\n\n" + note)


def main():
    ap = argparse.ArgumentParser(description="Add consistency columns (share of runs with F1 >= threshold) to results tables.")
    ap.add_argument("folders", nargs="+", help="results folders (each with table_runs_*.csv and table_summary_*.csv)")
    ap.add_argument("--threshold", type=float, nargs="+", default=[0.85, 0.90, 0.95],
                    help="F1 a run must reach to count as a good model; one column per value (default 0.85 0.90 0.95)")
    ap.add_argument("--drop", nargs="+", default=[], metavar="METHOD",
                    help='leave these versions out of the written tables, by their "Discovery Method" name '
                         '(e.g. --drop "Weighted variants" "Mix + weighted")')
    ap.add_argument("--suffix", default=None,
                    help='added to the output names (default: "" without --drop, "_selected" with --drop)')
    args = ap.parse_args()
    for folder in args.folders:
        if os.path.isdir(folder):
            suffix = args.suffix if args.suffix is not None else ("_selected" if args.drop else "")
            process(folder, args.threshold, set(args.drop), suffix)


if __name__ == "__main__":
    main()
