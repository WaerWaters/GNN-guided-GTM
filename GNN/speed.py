"""Phase 4: how long the GNN takes inside GTM, against how long a generation takes (the gate: under 10 % of a
generation's time on mid-size logs).

Per log: one baseline GTM run (best_parameters.csv, 60 s, stagnation 50, seed --seed) with the mutation recorder,
which gives the time of every generation and the trees GTM mutated in it (the best parents and the crossover
children). Then, for up to --generations generations spread over the run, the GNN's work for that generation is
timed: for every distinct tree to be mutated, its input graph (src/gnn/graph.build_graph) and its allowed actions
(allowed_from_graph), then one batched forward pass (src/gnn/infer.py) for each model of --models. Building the log's
context (once per run) is timed apart. Every timing is the median of --repeats repetitions, one thread per process
(as GTM runs).

Writes GNN/models/speed_<tag>.csv (one row per log) and speed_<tag>.md.

Usage (from the repository root; the models must be exported with GNN/export.py):
    python GNN/speed.py --models v1 v1_tree --tag ucloud
"""
import argparse
import csv
import json
import os
import random
import statistics
import sys
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tests", "bayesian_optimization"))
sys.path.insert(0, os.path.join(ROOT, "tests", "validation"))
LOGS_DIR = os.path.join(HERE, "GNN_training", "event_logs")
TUNING = {"2013-cp": "test/BPI_Challenge_2013_closed_problems.xes", "2012": "test/BPI_Challenge_2012.xes",
          "Sepsis": "test/Sepsis Cases - Event Log.xes", "BPIC14_f": "bo_candidates/BPIC14_f.xes",
          "BPIC15_3f": "bo_candidates/BPIC15_3f.xes"}


def all_logs():
    import run_validation as V
    logs = dict(TUNING)
    logs.update({k: f"bo_candidates/{v}" for k, v in V.VALIDATION_LOGS.items() if k not in logs})
    logs.update({k: f"test/{v}" for k, v in V.BENCHMARK_LOGS.items()})
    return logs


def measure(task):
    import bo_common as C
    C.limit_threads()
    import numpy as np
    from src.FileLoader import FileLoader
    from src.GeneticAlgorithm import GeneticAlgorithm, call_with_big_stack
    from src.Monitor import Monitor
    from src.SupressPrints import SuppressPrints
    from src.utils import load_hyperparameters_from_csv
    from src.gnn.recorder import MutationRecorder
    from src.gnn.serialize import value_to_tree, tree_to_value
    from src.gnn.log_context import LogContext
    from src.gnn.graph import build_graph, allowed_from_graph
    from src.gnn.infer import GNNModel

    stamps = []
    original = Monitor.observe

    def observe(self, generation, population):
        stamps.append(time.perf_counter())
        return original(self, generation, population)
    Monitor.observe = observe

    random.seed(task["seed"])
    np.random.seed(task["seed"])
    with SuppressPrints():
        el = FileLoader.load_eventlog(os.path.join(LOGS_DIR, task["path"]))
    hp = load_hyperparameters_from_csv(os.path.join(ROOT, "best_parameters.csv"))
    rec = MutationRecorder(el.unique_activities(), {})
    hp["mutator"].recorder = rec
    ga = GeneticAlgorithm()
    t0 = time.perf_counter()
    with SuppressPrints():
        ga.run(eventlog=el, population_size=hp["population_size"], mutator=hp["mutator"], generator=hp["generator"],
               objective=hp["objective"], coverage=hp["coverage"], min_support=hp["min_support"],
               activity_floor=hp["activity_floor"], stagnation_limit=50, time_limit=task["time_limit"])
    run_s = time.perf_counter() - t0
    rec._finish()
    gen_ms = [1000 * (b - a) for a, b in zip(stamps, stamps[1:])]   # generation g: from observe(g-1) to observe(g)

    t = time.perf_counter()
    index = rec.index
    ctx = LogContext.from_eventlog(ga.filtered_eventlog, index)
    ctx_ms = 1000 * (time.perf_counter() - t)
    models = {m: GNNModel.load(os.path.join(HERE, "models", m, "weights.npz")) for m in task["models"]}

    per_gen = defaultdict(dict)  # generation -> distinct trees mutated in it (text -> (value, parent objective))
    seen, new_per_gen = set(), defaultdict(int)  # trees not mutated in an earlier generation (a cache would hold
    for row in rec.rows:                          # the others)
        key = json.dumps(row["before"], separators=(",", ":"))
        if key not in per_gen[row["g"]]:
            per_gen[row["g"]][key] = (row["before"], row["parent_obj"] or row["before_obj"] or 0.0, row["crossover"])
            if key not in seen:
                new_per_gen[row["g"]] += 1
        seen.add(key)
    gens = sorted(per_gen)
    if len(gens) > task["generations"]:
        step = len(gens) / task["generations"]
        gens = [gens[int(i * step)] for i in range(task["generations"])]
    timings = defaultdict(list)
    sizes, n_trees = [], []
    for g in gens:
        items = list(per_gen[g].values())
        trees = [value_to_tree(v, rec.activities) for v, _, _ in items]
        n_trees.append(len(trees))
        sizes.append(statistics.mean(len(tr.get_all_nodes()) for tr in trees))
        for _ in range(task["repeats"]):
            t = time.perf_counter()
            graphs = [build_graph(tree_to_value(tr, index), ctx, obj, cx) for tr, (_, obj, cx) in zip(trees, items)]
            t_graph = time.perf_counter() - t
            t = time.perf_counter()
            for g_ in graphs:
                allowed_from_graph(g_)
            t_allowed = time.perf_counter() - t
            timings[(g, "allowed")].append(1000 * t_allowed)
            timings[(g, "graph")].append(1000 * t_graph)
            for name, model in models.items():
                t = time.perf_counter()
                call_with_big_stack(model.score, graphs, ctx)
                timings[(g, name)].append(1000 * (time.perf_counter() - t))
    med = {k: statistics.median(v) for k, v in timings.items()}
    row = {"log": task["log"], "activities": ctx.n_activities, "lf_variants": ctx.n_variants,
           "generations": len(gen_ms), "run_s": round(run_s, 1),
           "generation_ms": round(statistics.median(gen_ms), 2) if gen_ms else float("nan"),
           "trees_per_generation": round(statistics.median(n_trees), 1) if n_trees else 0,
           "nodes_per_tree": round(statistics.median(sizes), 1) if sizes else 0,
           "new_trees_per_generation": round(statistics.median(new_per_gen[g] for g in gens), 1) if gens else 0,
           "context_ms": round(ctx_ms, 2),
           "allowed_ms": round(statistics.median(med[(g, "allowed")] for g in gens), 3) if gens else 0,
           "graph_ms": round(statistics.median(med[(g, "graph")] for g in gens), 3) if gens else 0}
    for name in task["models"]:
        fwd = statistics.median(med[(g, name)] for g in gens) if gens else 0
        total = row["allowed_ms"] + row["graph_ms"] + fwd
        row[f"{name}_forward_ms"] = round(fwd, 3)
        row[f"{name}_total_ms"] = round(total, 3)
        row[f"{name}_share"] = round(total / row["generation_ms"], 4) if gen_ms else float("nan")
        # with a cache of earlier trees' scores, only the new trees cost time (estimated in proportion)
        frac = row["new_trees_per_generation"] / max(row["trees_per_generation"], 1)
        row[f"{name}_share_cached"] = round(total * frac / row["generation_ms"], 4) if gen_ms else float("nan")
    return row


def main():
    ap = argparse.ArgumentParser(description="The GNN's time inside GTM against a generation's time.")
    ap.add_argument("--models", nargs="+", default=["v1", "v1_tree"])
    ap.add_argument("--logs", nargs="*", default=None, help="logs (default: tuning, validation and benchmark logs)")
    ap.add_argument("--time-limit", type=float, default=60)
    ap.add_argument("--generations", type=int, default=10, help="generations timed per log")
    ap.add_argument("--repeats", type=int, default=5)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--workers", type=int, default=0, help="logs at the same time (default: all cores)")
    ap.add_argument("--tag", default="local")
    args = ap.parse_args()
    logs = all_logs()
    chosen = args.logs or list(logs)
    tasks = [{"log": lg, "path": logs[lg], "models": args.models, "time_limit": args.time_limit,
              "generations": args.generations, "repeats": args.repeats, "seed": args.seed}
             for lg in chosen if os.path.exists(os.path.join(LOGS_DIR, logs[lg]))]
    missing = [lg for lg in chosen if not os.path.exists(os.path.join(LOGS_DIR, logs[lg]))]
    if missing:
        print(f"missing logs, left out: {', '.join(missing)}")
    import bo_common as C
    workers = min(args.workers or C.physical_cores()[0], len(tasks))
    print(f"{len(tasks)} logs, {workers} at a time", flush=True)
    rows = []
    with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context("spawn"), max_tasks_per_child=1) as pool:
        for row in pool.map(measure, tasks):
            rows.append(row)
            print(json.dumps(row), flush=True)
    rows.sort(key=lambda r: r["generation_ms"])
    out = os.path.join(HERE, "models", f"speed_{args.tag}")
    with open(out + ".csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    head = ("| Log | Activities | L_f variants | Generation | Trees to score (new) | Nodes per tree | "
            "Allowed actions | Graphs | "
            + " | ".join(f"{m}: forward | {m}: total | {m}: share (cached)" for m in args.models) + " |")
    lines = [f"# The GNN's time inside GTM ({args.tag})", "",
             "Per generation (medians, milliseconds, one thread): a generation of baseline GTM; the distinct trees GTM "
             "mutated in it; the GNN's work for them: allowed actions, input graphs, one batched forward pass per "
             "model; total = allowed + graphs + forward; share = total / generation (the gate: under 10 %). "
             "New = trees not mutated in an earlier generation; (cached) = the share if earlier trees' scores are "
             "kept, estimated "
             "in proportion to the new trees. The log's context is built once per run (column Context).", "",
             head.replace(" | Allowed", " | Context | Allowed"),
             "|" + "---|" * (9 + 3 * len(args.models))]
    for r in rows:
        cells = [r["log"], r["activities"], r["lf_variants"], f"{r['generation_ms']:.1f}",
                 f"{r['trees_per_generation']} ({r['new_trees_per_generation']})",
                 r["nodes_per_tree"], f"{r['context_ms']:.1f}", f"{r['allowed_ms']:.2f}", f"{r['graph_ms']:.2f}"]
        for m in args.models:
            cells += [f"{r[f'{m}_forward_ms']:.2f}", f"{r[f'{m}_total_ms']:.2f}",
                      f"{100 * r[f'{m}_share']:.1f} % ({100 * r[f'{m}_share_cached']:.1f} %)"]
        lines.append("| " + " | ".join(str(c) for c in cells) + " |")
    with open(out + ".md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
