"""Prepares the GNN's training logs in GNN/GNN_training/event_logs/training: converts what GTM's loader cannot read
(CSV, gzipped XES) into slim XES files (case name + each event's activity name: all GTM reads), and writes
training/logs.csv, the list of training logs with their source.

Downloaded on 2 Dec 2026 from 4TU.ResearchData (none is a version of a benchmark, validation or tuning log):
    pdc2020 ... pdc2025   Process Discovery Contest training logs (synthetic; per year one base model in 96
                          configurations, each with several noise settings; 1000 traces per log)
    helpdesk/finale.csv   help desk of an Italian software company (real; 4,580 cases, 14 activities)
    bpic2011              BPI Challenge 2011, a Dutch academic hospital (real)
    bpic2018              BPI Challenge 2018, EU direct payments to German farmers (real; large)
The tuning logs (2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f) are training logs too; they are listed from where they
already are.

Usage (from the repository root; standard library only):
    python GNN/prepare_logs.py
"""
import csv
import gzip
import os
import xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr

HERE = os.path.dirname(os.path.abspath(__file__))
LOGS = os.path.join(HERE, "GNN_training", "event_logs")
TRAINING = os.path.join(LOGS, "training")
TUNING = {"2013-cp": "test/BPI_Challenge_2013_closed_problems.xes", "2012": "test/BPI_Challenge_2012.xes",
          "Sepsis": "test/Sepsis Cases - Event Log.xes", "BPIC14_f": "bo_candidates/BPIC14_f.xes",
          "BPIC15_3f": "bo_candidates/BPIC15_3f.xes"}


def write_slim(traces, path):
    """traces: iterable of (case name, [activity, ...]) -> a minimal XES file."""
    tmp = path + ".part"
    n = 0
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8" ?>\n<log xes.version="1.0" '
                 'xmlns="http://www.xes-standard.org/">\n')
        for case, activities in traces:
            fh.write(f'<trace><string key="concept:name" value={quoteattr(str(case))}/>')
            for a in activities:
                fh.write(f'<event><string key="concept:name" value={quoteattr(a)}/></event>')
            fh.write("</trace>\n")
            n += 1
        fh.write("</log>\n")
    os.replace(tmp, path)
    return n


def xes_traces(path):
    """(case name, activities) per trace of a (gzipped) XES file, streamed."""
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rb") as fh:
        case, acts, in_event, depth = "", [], False, 0
        for event, elem in ET.iterparse(fh, events=("start", "end")):
            tag = elem.tag.rsplit("}", 1)[-1]
            if event == "start":
                if tag == "trace":
                    case, acts, depth = "", [], 0
                elif tag == "event":
                    in_event, name = True, ""
                continue
            if tag == "string" and elem.get("key") == "concept:name":
                if in_event:
                    name = elem.get("value", "")
                elif elem.get("value") is not None:
                    case = case or elem.get("value")
            elif tag == "event":
                acts.append(name)
                in_event = False
                elem.clear()
            elif tag == "trace":
                yield case, acts
                elem.clear()


def csv_traces(path, case_col, activity_col, time_col):
    """(case name, activities ordered by time) per case of a CSV event log."""
    cases = {}
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            cases.setdefault(row[case_col], []).append((row[time_col], len(cases.get(row[case_col], [])),
                                                        row[activity_col]))
    for case, events in cases.items():
        yield case, [a for _, _, a in sorted(events)]


def main():
    rows = []
    for year in range(2020, 2026):
        folder = os.path.join(TRAINING, f"pdc{year}", "logs")
        if not os.path.isdir(folder):
            continue
        for root, _, files in os.walk(folder):
            for f in sorted(files):
                if f.endswith(".xes"):
                    rows.append({"log": f"pdc{year}/{os.path.splitext(f)[0]}", "kind": "synthetic",
                                 "source": f"Process Discovery Contest {year}",
                                 "path": os.path.relpath(os.path.join(root, f), LOGS)})
    conversions = [
        ("helpdesk", os.path.join(TRAINING, "helpdesk", "finale.csv"), "Help desk of an Italian software company",
         lambda p: csv_traces(p, "Case ID", "Activity", "Complete Timestamp")),
        ("bpic2011", os.path.join(TRAINING, "bpic2011", "Hospital_log.xes.gz"), "BPI Challenge 2011 (hospital)",
         xes_traces),
        ("bpic2018", os.path.join(TRAINING, "bpic2018", "BPI_Challenge_2018.xes.gz"), "BPI Challenge 2018",
         xes_traces),
    ]
    for name, source, title, read in conversions:
        if not os.path.exists(source):
            print(f"missing {source}; skipped")
            continue
        target = os.path.join(os.path.dirname(source), f"{name}.xes")
        if not os.path.exists(target):
            n = write_slim(read(source), target)
            print(f"{name}: {n} traces -> {os.path.relpath(target, LOGS)}", flush=True)
        rows.append({"log": name, "kind": "real", "source": title, "path": os.path.relpath(target, LOGS)})
    for name, rel in TUNING.items():
        rows.append({"log": name, "kind": "real (tuning log)", "source": "tuning log", "path": rel})
    with open(os.path.join(TRAINING, "logs.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["log", "kind", "source", "path"])
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} training logs listed in {os.path.relpath(os.path.join(TRAINING, 'logs.csv'), HERE)}")


if __name__ == "__main__":
    main()
