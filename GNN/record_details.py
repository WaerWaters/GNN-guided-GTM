"""GNN v2b's training data: for moves and removals that GNN v1 chose in real GTM runs, how good is every detail
(src/gnn/details.py: where the block goes, at which position, in which shape)?

GNN v2b keeps GNN v1's choice of the action, so the data comes from GTM runs with GNN v1 choosing (GNN v1 fast's
settings: tau 0.1, eps 0.1; best_parameters.csv, 60 s, stagnation 50). With --detail-model the runs also choose
details (and --detail-share), so the trees are those a GNN v2b run reaches (v2b2's second recording). Of every run's moves and removals, --items are
kept (uniformly over the run: reservoir sampling; the tree, its reference objective, crossover child or not, the
source node). After the run each kept mutation gets its labels: every detail candidate (at most --max-candidates,
drawn at random when there are more) applied and evaluated on L_f, and --today tries with today's random details
(the comparison). The gain of a child = its objective - the reference: the tree's own objective, or for a crossover
child its tournament's best parent's (as in GNN v1's labels: improving a damaged crossover child is not progress).
Up to --label-seconds per run.

Per run one file GNN/data/<dataset>/details/<log>__s<seed>.jsonl.gz: a header (the log, the seed, the activities,
L_f's variants as activity indexes, so GNN/dataset_details.py can rebuild the log context) and one row per labelled
mutation. Also runs.csv and summary.md: how often the best detail, a uniformly random detail and today's random
details improve the tree (the room GNN v2b has on the mutations GTM actually makes).

Logs as GNN/record.py (--set training: the tuning and real logs with --seeds-real seeds, --pdc-per-year Process
Discovery Contest logs per year, --synthetic synthetic logs; --set validation: the 6 validation logs with
--seeds-validation seeds); seeds from --seed-start (4000: no overlap with the earlier recordings or the benchmark).
Resumable: runs whose file exists are skipped. --summary-only rebuilds runs.csv and summary.md.
As in record.py, a dataset folder from git (runs.csv and summary.md, no run files) keeps them as *_earlier first.

A run that is still busy --grace-seconds after its budget (run + labels) is stopped: one evaluation can take much
longer than the others, and the deadline is only checked between evaluations. Its file keeps the mutations labelled
so far (they are written as they are done), and the mutation and candidate it was evaluating go to timeouts.jsonl.
While runs are busy, the ones taking longest are printed every --heartbeat seconds.

Usage (from the repository root; UCloud 48 vCPUs):
    python GNN/record_details.py --dataset v2b --memory-gb 280
    python GNN/record_details.py --set validation --dataset v2b_val --items 150 --label-seconds 900 --memory-gb 280
"""
import argparse
import gzip
import json
import os
import random
import statistics
import sys
import time
from collections import defaultdict
import multiprocessing as mp
import queue as queue_module

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "tests", "bayesian_optimization"))
sys.path.insert(0, os.path.join(ROOT, "tests", "validation"))

import record as R  # noqa: E402  (the logs, the groups, GAIN)

GAIN = R.GAIN
SEED_START = 4000
KIND_NAME = {"subtree_removal": "removal", "leaf_addition": "move"}
MUTATION = {"removal": "subtree_removal", "move": "leaf_addition"}
RUN_FIELDS = ["log", "group", "seed", "status", "activities", "lf_variants", "generations", "run_seconds",
              "best_obj", "seen", "items", "labelled", "candidates", "seconds_total", "error"]


def run_file(out_dir, log, seed):
    return os.path.join(out_dir, "details", f"{log.replace('/', '__')}__s{seed}.jsonl.gz")


# ------------------------------------------------------------------------------------------------ one run
def record_run(task):
    """One GTM run with GNN v1 choosing, its moves and removals sampled, then labelled; writes the run's file."""
    import numpy as np
    import bo_common as C
    C.limit_threads()
    from src.FileLoader import FileLoader
    from src.GeneticAlgorithm import GeneticAlgorithm, call_with_big_stack
    from src.SupressPrints import SuppressPrints
    from src.gnn.chooser import DETAIL_KINDS, GNNChooser
    from src.gnn.serialize import tree_to_value
    from src.utils import load_hyperparameters_from_csv

    t0 = time.time()
    path = task["out"]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    _write_json(path + ".current", {"phase": "GTM run"})
    random.seed(task["seed"])
    np.random.seed(task["seed"])
    with SuppressPrints():
        el = FileLoader.load_eventlog(task["file"])
    hp = load_hyperparameters_from_csv(os.path.join(ROOT, "best_parameters.csv"))
    chooser = GNNChooser(task["model"], tau=task["tau"], eps=task["eps"], detail_model=task.get("detail_model"),
                         detail_tau=task.get("detail_tau", 0.1), detail_eps=task.get("detail_eps", 0.1),
                         detail_share=task.get("detail_share", 0.0))
    hp["mutator"].chooser = chooser

    # the moves and removals of the run, --items of them kept uniformly (reservoir; its own random generator, so
    # GTM's random draws are not touched)
    rng = random.Random(task["seed"] + 11)
    kept, seen = [], [0]
    original = chooser.choose_batch

    def spy(trees, objectives, crossover):
        out = original(trees, objectives, crossover)
        for tree, obj, cx, choice in zip(trees, objectives, crossover, out):
            kind, node = choice[0], choice[1]
            if kind not in DETAIL_KINDS or obj is None:
                continue
            seen[0] += 1
            j = len(kept) if len(kept) < task["items"] else rng.randrange(seen[0])
            if j < task["items"]:
                item = {"g": chooser.stats.get("generations", 0), "tree": tree_to_value(tree, chooser.index),
                        "obj": float(obj), "cx": bool(cx), "kind": KIND_NAME[kind], "source": int(node)}
                if j == len(kept):
                    kept.append(item)
                else:
                    kept[j] = item
        return out
    chooser.choose_batch = spy

    ga = GeneticAlgorithm()
    with SuppressPrints():
        best = ga.run(eventlog=el, population_size=hp["population_size"], mutator=hp["mutator"],
                      generator=hp["generator"], objective=hp["objective"], coverage=hp["coverage"],
                      min_support=hp["min_support"], activity_floor=hp["activity_floor"],
                      stagnation_limit=task["stagnation_limit"], time_limit=task["time_limit"])
    run_seconds = time.time() - t0
    objective = hp["objective"]  # set to L_f by the run
    names = [None] * len(chooser.index)
    for a, i in chooser.index.items():
        names[i] = a
    lf = [[chooser.index[e.activity] for e in trace.events] for trace in ga.filtered_eventlog.traces]
    lf_activities = sorted(ga.filtered_eventlog.unique_activities())   # what today's removal re-inserts from
    header = {"header": True, "version": 1, "data": "details", "log": task["log"], "group": task["group"],
              "seed": task["seed"], "chooser": {"model": os.path.relpath(task["model"], ROOT), "tau": task["tau"],
                                                "eps": task["eps"],
                                                "detail_model": (os.path.relpath(task["detail_model"], ROOT)
                                                                 if task.get("detail_model") else None),
                                                "detail_share": task.get("detail_share", 0.0)},
              "activities": names, "lf_variants": lf, "generations": len(ga.monitor.generations),
              "run_seconds": round(run_seconds, 2), "best_obj": best.get_fitness(), "seen": seen[0],
              "items": len(kept), "labelled": None,
              "settings": {k: task[k] for k in ("time_limit", "stagnation_limit", "items", "label_seconds",
                                                "max_candidates", "today")}}
    with open(path + ".partial", "w", encoding="utf-8") as fh:   # the labels as they are done (if stopped)
        fh.write(json.dumps(header) + "\n")
    labelled = call_with_big_stack(_label, kept, chooser.ctx, objective, names, lf_activities, task, path)
    header["labelled"] = len(labelled)
    _write_run(path, header, labelled)
    return {"log": task["log"], "group": task["group"], "seed": task["seed"], "status": "ok",
            "activities": len(names), "lf_variants": len(lf), "generations": header["generations"],
            "run_seconds": header["run_seconds"], "best_obj": round(best.get_fitness() or 0, 4), "seen": seen[0],
            "items": len(kept), "labelled": len(labelled),
            "candidates": sum(len(r["gain"]) for r in labelled), "seconds_total": round(time.time() - t0, 1)}


def _write_json(path, value):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(value, fh, separators=(",", ":"))
    os.replace(tmp, path)


def _write_run(path, header, rows):
    """The run's file (gzip; written under another name first), and its progress files removed."""
    tmp = path + ".part"
    with gzip.open(tmp, "wt", encoding="utf-8") as fh:
        fh.write(json.dumps(header) + "\n")
        for row in rows:
            fh.write(json.dumps(row, separators=(",", ":")) + "\n")
    os.replace(tmp, path)
    for ext in (".partial", ".current"):
        if os.path.exists(path + ext):
            os.remove(path + ext)


def finish_stopped(task, seconds, out_dir):
    """A run stopped after its budget: its file from the mutations labelled so far (none if it was stopped before
    labelling), and what it was evaluating to timeouts.jsonl. Returns its row for runs.csv."""
    path = task["out"]
    header, rows = None, []
    if os.path.exists(path + ".partial"):
        with open(path + ".partial", encoding="utf-8") as fh:
            lines = fh.read().splitlines()
        for i, line in enumerate(lines):
            try:
                value = json.loads(line)
            except ValueError:   # a line cut off by the stop
                continue
            if i == 0:
                header = value
            else:
                rows.append(value)
    current = None
    if os.path.exists(path + ".current"):
        try:
            with open(path + ".current", encoding="utf-8") as fh:
                current = json.load(fh)
        except ValueError:
            current = None
    if header is None:
        header = {"header": True, "version": 1, "data": "details", "log": task["log"], "group": task["group"],
                  "seed": task["seed"], "activities": [], "lf_variants": [], "items": 0}
    header.update({"labelled": len(rows), "stopped_after_seconds": round(seconds, 1), "stopped_at": current})
    _write_run(path, header, rows)
    with open(os.path.join(out_dir, "timeouts.jsonl"), "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"log": task["log"], "seed": task["seed"], "seconds": round(seconds, 1),
                             "labelled": len(rows), "at": current}) + "\n")
    where = "the GTM run" if not current or current.get("phase") == "GTM run" else (
        f"mutation {current.get('item')} ({current.get('kind')} on a tree of {current.get('nodes')} nodes), "
        f"{current.get('step')}")
    return {"log": task["log"], "group": task["group"], "seed": task["seed"], "status": "stopped",
            "labelled": len(rows), "candidates": sum(len(r["gain"]) for r in rows),
            "seconds_total": round(seconds, 1), "error": f"stopped after {seconds:.0f} s in {where}"[:300]}


def _label(items, ctx, objective, names, lf_activities, task, path):
    """Every kept mutation's detail candidates and today's tries, evaluated (in random order, within the budget).
    Each labelled mutation is also appended to path.partial, and path.current tells what is being evaluated."""
    from src.Mutator import canonical, deep_copy_tree
    from src.gnn import actions, details
    from src.gnn.graph import build_graph
    from src.gnn.serialize import value_to_tree
    rng = random.Random(task["seed"] + 13)
    random.seed(task["seed"] + 17)             # today's random details
    cache = {}

    def obj(tree):
        key = canonical(tree)
        if key not in cache:
            try:
                cache[key] = objective.fitness(tree)
            except Exception:  # a tree the replay cannot handle: no label
                cache[key] = None
        return cache[key]
    order = list(range(len(items)))
    rng.shuffle(order)
    deadline = time.time() + task["label_seconds"]
    out = []
    partial = open(path + ".partial", "a", encoding="utf-8")
    for k in order:
        if time.time() > deadline:
            break
        t1 = time.time()
        item = items[k]
        kind = MUTATION[item["kind"]]
        source = item["source"]
        tree = value_to_tree(item["tree"], names)
        graph = build_graph(item["tree"], ctx, item["obj"], item["cx"])
        target, position, shape = details.candidates(graph, source, item["kind"] == "removal")
        n = len(target)
        if not n:
            continue
        pick = list(range(n)) if n <= task["max_candidates"] else sorted(rng.sample(range(n), task["max_candidates"]))
        t_l, p_l, s_l, g_l = [], [], [], []
        now = {"phase": "labels", "item": k, "kind": item["kind"], "source": source, "nodes": graph.n,
               "tree": item["tree"], "cx": item["cx"]}
        for i, c in enumerate(pick):
            if i % 10 == 0 or i == len(pick) - 1:   # (every 10th: the file is rewritten, so where it stopped is known)
                _write_json(path + ".current", dict(now, step=f"candidates {i + 1}-{min(i + 10, len(pick))} of "
                                                         f"{len(pick)}", detail=[int(target[c]), int(position[c]),
                                                                                  int(shape[c])]))
            copy = deep_copy_tree(tree)
            try:
                child = actions.apply_detail(copy, kind, copy.get_all_nodes()[source],
                                             (int(target[c]), int(position[c]), int(shape[c])))
                o = obj(child)
            except Exception:
                o = None
            if o is None:
                continue
            t_l.append(int(target[c]))
            p_l.append(int(position[c]))
            s_l.append(int(shape[c]))
            g_l.append(round(o - item["obj"], 5))
            if time.time() > deadline:
                break
        today = []
        _write_json(path + ".current", dict(now, step="today's random details"))
        for _ in range(task["today"]):
            copy = deep_copy_tree(tree)
            try:
                child = actions.apply(copy, kind, copy.get_all_nodes()[source], None, lf_activities)
                o = obj(child)
            except Exception:
                o = None
            if o is not None:
                today.append(round(o - item["obj"], 5))
        if len(g_l) >= 2:
            out.append({"type": "item", **item, "n_candidates": n, "t": t_l, "p": p_l, "s": s_l, "gain": g_l,
                        "today": today, "complete": len(g_l) == len(pick), "seconds": round(time.time() - t1, 2)})
            partial.write(json.dumps(out[-1], separators=(",", ":")) + "\n")
            partial.flush()
    partial.close()
    return out


# ------------------------------------------------------------------------------------------------ summary
def read_runs(out_dir):
    folder = os.path.join(out_dir, "details")
    for f in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if f.endswith(".jsonl.gz"):
            with gzip.open(os.path.join(folder, f), "rt", encoding="utf-8") as fh:
                header = json.loads(fh.readline())
                yield header, [json.loads(line) for line in fh]


def summarize(out_dir):
    """summary.md: per group of logs, kind and crossover or not, how often the best detail / a uniformly random
    detail / today's random details improve the tree by more than GAIN (each mutation counts once)."""
    rows = defaultdict(list)
    for header, items in read_runs(out_dir):
        for it in items:
            gains = it["gain"]
            today = it["today"]
            r = {"best": max(gains) > GAIN, "best_gain": max(gains),
                 "uniform": sum(g > GAIN for g in gains) / len(gains), "uniform_gain": statistics.mean(gains),
                 "today": (sum(g > GAIN for g in today) / len(today)) if today else None,
                 "today_gain": statistics.mean(today) if today else None, "n": it["n_candidates"]}
            for key in [("all", "all", "all"), (header["group"], "all", "all"), ("all", it["kind"], "all"),
                        ("all", "all", "crossover child" if it["cx"] else "best parent"),
                        ("all", it["kind"], "crossover child" if it["cx"] else "best parent")]:
                rows[key].append(r)
    lines = ["# GNN v2b data: the details of GNN v1's moves and removals", "",
             f"A detail improves the tree when the child's objective on L_f is more than {GAIN} above the reference "
             "(the tree's own, or for a crossover child its best parent's). Best = some evaluated candidate improves; "
             "uniform = the share of the candidates that improve (a uniformly random detail); today = the share of "
             "today's random tries that improve. Means over the mutations.", "",
             "| Logs | Kind | Tree | Mutations | Candidates (median) | Best detail improves | Uniform detail improves "
             "| Today's details improve | Gain: best (median) | Gain: uniform (mean) | Gain: today (mean) |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]

    def pct(x):
        return f"{100 * x:.1f} %"
    for key in sorted(rows, key=lambda k: (k[0] != "all", k)):
        rs = rows[key]
        today = [r["today"] for r in rs if r["today"] is not None]
        today_g = [r["today_gain"] for r in rs if r["today_gain"] is not None]
        today_s = pct(statistics.mean(today)) if today else "-"
        today_gs = f"{statistics.mean(today_g):+.3f}" if today_g else "-"
        lines.append(f"| {key[0]} | {key[1]} | {key[2]} | {len(rs):,} | {statistics.median(r['n'] for r in rs):.0f} "
                     f"| {pct(statistics.mean(r['best'] for r in rs))} | {pct(statistics.mean(r['uniform'] for r in rs))} "
                     f"| {today_s} | {statistics.median(r['best_gain'] for r in rs):+.3f} | "
                     f"{statistics.mean(r['uniform_gain'] for r in rs):+.3f} | {today_gs} |")
    with open(os.path.join(out_dir, "summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"wrote {os.path.join(out_dir, 'summary.md')}")


# ------------------------------------------------------------------------------------------------ the runs
def _child(task, results):
    try:
        row = record_run(task)
    except BaseException as e:  # noqa: BLE001
        row = {"log": task["log"], "group": task["group"], "seed": task["seed"], "status": "error",
               "error": f"{type(e).__name__}: {e}"[:300]}
    results.put((task["out"], row))


def run_processes(tasks, need, workers, budget, grace, heartbeat, out_dir, report, target=_child):
    """Every task in its own process, at most `workers` at a time within `budget` GB of estimated memory; a task
    still busy `grace` seconds after its budget (time_limit + label_seconds) is stopped (finish_stopped)."""
    ctx = mp.get_context("spawn")
    results = ctx.Queue()
    pending, running, finished = list(tasks), {}, {}   # running: out -> (process, task, GB, start)
    last_beat = time.time()
    while pending or running:
        j = 0
        while j < len(pending) and len(running) < workers:
            n = need[id(pending[j])]
            if not running or sum(r[2] for r in running.values()) + n <= budget:
                task = pending.pop(j)
                proc = ctx.Process(target=target, args=(task, results))
                proc.start()
                running[task["out"]] = (proc, task, n, time.time())
            else:
                j += 1
        try:
            out, row = results.get(timeout=2)
            finished[out] = row
            while True:
                out, row = results.get_nowait()
                finished[out] = row
        except queue_module.Empty:
            pass
        now = time.time()
        for out, (proc, task, _, start) in list(running.items()):
            row = None
            if out in finished:
                proc.join(timeout=30)
                row = finished.pop(out)
            elif not proc.is_alive():
                time.sleep(0.5)                  # its result may still be on its way
                try:
                    while True:
                        o, r = results.get_nowait()
                        finished[o] = r
                except queue_module.Empty:
                    pass
                row = finished.pop(out, None) or {"log": task["log"], "group": task["group"], "seed": task["seed"],
                                                  "status": "error",
                                                  "error": f"the process ended without a result (exit code "
                                                           f"{proc.exitcode}; out of memory?)"}
            elif now - start > task["time_limit"] + task["label_seconds"] + grace:
                proc.kill()
                proc.join()
                row = finish_stopped(task, now - start, out_dir)
            if row is not None:
                del running[out]
                report.done += 1
                report(row)
                last_beat = now
        if running and now - last_beat > heartbeat:
            busy = sorted(running.values(), key=lambda r: r[3])[:5]
            print(f"[{time.strftime('%H:%M:%S')}] busy: {len(running)} runs, {len(pending)} waiting; longest: " +
                  ", ".join(f"{t['log']} seed {t['seed']} {now - st:.0f} s" for _, t, _, st in busy), flush=True)
            last_beat = now


# ------------------------------------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description="GNN v2b's training data: the details of GNN v1's moves and removals.")
    ap.add_argument("--dataset", default="v2b", help="name of the dataset (GNN/data/<dataset>)")
    ap.add_argument("--set", choices=["training", "validation"], default="training")
    ap.add_argument("--seeds-validation", type=int, default=8)
    ap.add_argument("--seeds-real", type=int, default=4)
    ap.add_argument("--pdc-per-year", type=int, default=24)
    ap.add_argument("--synthetic", type=int, default=300)
    ap.add_argument("--include-bpic2011", action="store_true")
    ap.add_argument("--logs", nargs="*", default=None, help="only these logs (names as in logs.csv)")
    ap.add_argument("--seed", type=int, default=0, help="seed of the log sample (default 0, as GNN/record.py)")
    ap.add_argument("--seed-start", type=int, default=SEED_START, help=f"first seed (default {SEED_START})")
    ap.add_argument("--time-limit", type=float, default=60)
    ap.add_argument("--stagnation-limit", type=int, default=50)
    ap.add_argument("--gnn-model", default=os.path.join(HERE, "models", "v1_tree", "weights.npz"))
    ap.add_argument("--gnn-tau", type=float, default=0.1)
    ap.add_argument("--gnn-eps", type=float, default=0.1)
    ap.add_argument("--detail-model", default=None, help="the runs also choose details with this detail model")
    ap.add_argument("--detail-tau", type=float, default=0.1)
    ap.add_argument("--detail-eps", type=float, default=0.1)
    ap.add_argument("--detail-share", type=float, default=0.0, help="the runs' share of moves and removals (0)")
    ap.add_argument("--items", type=int, default=60, help="moves and removals kept per run (60)")
    ap.add_argument("--max-candidates", type=int, default=400, help="details evaluated per mutation at most (400)")
    ap.add_argument("--today", type=int, default=4, help="tries with today's random details per mutation (4)")
    ap.add_argument("--label-seconds", type=float, default=600, help="labelling per run, at most (600)")
    ap.add_argument("--workers", type=int, default=0, help="runs at the same time (default: all cores)")
    ap.add_argument("--memory-gb", type=float, default=0, help="memory to plan with (default: 80 %% of the job's)")
    ap.add_argument("--grace-seconds", type=float, default=300,
                    help="a run still busy this long after its budget (run + labels) is stopped (300)")
    ap.add_argument("--heartbeat", type=float, default=120, help="seconds between the lists of busy runs (120)")
    ap.add_argument("--summary-only", action="store_true")
    args = ap.parse_args()
    out_dir = os.path.join(HERE, "data", args.dataset)
    os.makedirs(os.path.join(out_dir, "details"), exist_ok=True)
    if args.summary_only:
        summarize(out_dir)
        return
    R.keep_earlier(out_dir, "details")
    import bo_common as C
    import run_validation as V
    if not os.path.exists(args.gnn_model):
        sys.exit(f"missing {args.gnn_model} (GNN v1: GNN/models/v1_tree/weights.npz)")
    if args.detail_model and not os.path.exists(args.detail_model):
        sys.exit(f"missing {args.detail_model}")
    from src.gnn import details, fast
    fast.warm_up()      # compile once here; the runs load the kernels from the disk cache
    details.warm_up()
    tasks = []
    for row, seed in R.select_tasks(args):
        if args.logs and row["log"] not in args.logs:
            continue
        out = run_file(out_dir, row["log"], seed)
        if os.path.exists(out):
            continue
        tasks.append({"log": row["log"], "group": R.group_of(row), "file": os.path.join(R.LOGS_DIR, row["path"]),
                      "seed": seed, "out": out, "model": os.path.abspath(args.gnn_model), "tau": args.gnn_tau,
                      "eps": args.gnn_eps, "time_limit": args.time_limit, "stagnation_limit": args.stagnation_limit,
                      "items": args.items, "max_candidates": args.max_candidates, "today": args.today,
                      "label_seconds": args.label_seconds,
                      "detail_model": os.path.abspath(args.detail_model) if args.detail_model else None,
                      "detail_tau": args.detail_tau, "detail_eps": args.detail_eps,
                      "detail_share": args.detail_share})
    workers = args.workers or C.physical_cores()[0]
    budget = args.memory_gb or 0.8 * V.memory_limit_gb()
    need = {id(t): 0.4 + os.path.getsize(t["file"]) / 1024 ** 3 * 35 for t in tasks}
    tasks.sort(key=lambda t: -need[id(t)])  # the big ones first, so they do not end last
    print(f"{len(tasks)} runs to do, at most {workers} at a time, within {budget:.0f} GB of estimated memory",
          flush=True)
    runs_csv = os.path.join(out_dir, "runs.csv")

    def report(row):
        C.append_rows(runs_csv, RUN_FIELDS, [row])
        print(f"[{time.strftime('%H:%M:%S')}] {report.done}/{len(tasks)} {row['log']} seed {row['seed']}: "
              f"{row['status']} {row.get('labelled', '')} of {row.get('items', '')} mutations labelled, "
              f"{row.get('candidates', '')} candidates, {row.get('seconds_total', '')} s {row.get('error', '')}",
              flush=True)
    report.done = 0
    run_processes(tasks, need, workers, budget, args.grace_seconds, args.heartbeat, out_dir, report)
    summarize(out_dir)


if __name__ == "__main__":
    main()
