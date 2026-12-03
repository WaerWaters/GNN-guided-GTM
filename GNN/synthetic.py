"""Synthetic training logs for the GNN: random process trees played out into logs, with skewed variant frequencies and
noise, so the GNN sees many more process shapes than the six base models of the Process Discovery Contest logs.

Per log (all random, from --seed):
    the tree     pm4py's PTAndLogGenerator; 5 to 40 activities; random weights for sequence, choice, parallel and
                 loop; some silent steps; no OR and no duplicate labels (GTM's trees have neither)
    the traces   --traces traces drawn from k distinct traces of a play-out of the tree (k log-uniform from 10 to
                 500: from structured logs to logs where almost every case is its own variant), each with weight
                 rank^-s (s from 0 to 1.5: from even frequencies to a few dominant variants, as in real logs)
    the noise    each trace with probability p (0 to 0.3) gets one random event removed, moved or copied
Written as slim XES (case name + activity names) to GNN/GNN_training/event_logs/training/synthetic, with
training/synthetic/logs.csv listing every log and how it was made (the tree in pm4py's notation).

Usage (from the repository root):
    python GNN/synthetic.py --logs 300
"""
import argparse
import csv
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from prepare_logs import TRAINING, LOGS, write_slim  # noqa: E402

OUT = os.path.join(TRAINING, "synthetic")


def make_log(rng, n_traces):
    from pm4py.algo.simulation.tree_generator import algorithm as tree_gen
    from pm4py.algo.simulation.playout.process_tree import algorithm as playout
    size = rng.randint(5, 40)
    weights = [rng.random() for _ in range(4)]
    total = sum(weights)
    params = {"mode": size, "min": max(3, size - 5), "max": size + 5, "sequence": weights[0] / total,
              "choice": weights[1] / total, "parallel": weights[2] / total, "loop": weights[3] / total, "or": 0.0,
              "silent": rng.uniform(0, 0.2), "duplicate": 0.0}
    random.seed(rng.random())  # pm4py draws from the random module
    tree = tree_gen.apply(variant=tree_gen.Variants.PTANDLOGGENERATOR, parameters=params)
    played = playout.apply(tree, variant=playout.Variants.BASIC_PLAYOUT, parameters={"num_traces": 4 * n_traces})
    variants = {}
    for trace in played:
        variants.setdefault(tuple(e["concept:name"] for e in trace), 0)
    order = list(variants)
    rng.shuffle(order)
    pool = round(10 * 50 ** rng.random())  # 10 to 500
    order = order[:pool]
    skew = rng.uniform(0, 1.5)
    weights = [(rank + 1) ** -skew for rank in range(len(order))]
    traces = [list(v) for v in rng.choices(order, weights=weights, k=n_traces)]
    noise = rng.uniform(0, 0.3)
    for trace in traces:
        if trace and rng.random() < noise:
            kind, i = rng.random(), rng.randrange(len(trace))
            if kind < 0.4 and len(trace) > 1:
                del trace[i]
            elif kind < 0.6:
                trace.insert(rng.randrange(len(trace)), trace.pop(i))
            else:
                trace.insert(rng.randrange(len(trace) + 1), trace[i])
    info = {"activities": len({a for t in traces for a in t}), "variants": len({tuple(t) for t in traces}),
            "pool": len(order), "skew": round(skew, 3),
            "noise": round(noise, 3), "tree": str(tree)}
    return traces, info


def main():
    ap = argparse.ArgumentParser(description="Synthetic training logs from random process trees.")
    ap.add_argument("--logs", type=int, default=300, help="number of logs (default 300)")
    ap.add_argument("--traces", type=int, default=1000, help="traces per log (default 1000)")
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for i in range(args.logs):
        rng = random.Random(args.seed * 100_003 + i)
        name = f"syn_{args.seed:02d}_{i:04d}"
        path = os.path.join(OUT, f"{name}.xes")
        traces, info = make_log(rng, args.traces)
        write_slim(((f"case {k}", t) for k, t in enumerate(traces)), path)
        rows.append({"log": f"synthetic/{name}", "kind": "synthetic", "source": "pm4py PTAndLogGenerator",
                     "path": os.path.relpath(path, LOGS), **info})
        print(f"{name}: {info['activities']} activities, {info['variants']} variants (pool {info['pool']}), "
              f"skew {info['skew']}, noise {info['noise']}", flush=True)
    with open(os.path.join(OUT, "logs.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} logs in {OUT}")


if __name__ == "__main__":
    main()
