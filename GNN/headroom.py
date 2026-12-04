"""Step 0 of GNN v2: how much room is there for a better mutation chooser? Measured on the populations' best trees of
GTM runs on the validation logs, where GNN v1 (fast) chooses the mutations (the trees a GNN-guided run reaches; seeds
from 2000 on, never the benchmark's or the recordings').

For each such tree, three questions, all on GTM's objective on L_f (the gain of a child = its objective - the tree's;
it improves the tree when the gain is above 0.05, as in the training data):

    today     every allowed action (src/gnn/actions.allowed_actions) applied --repeats times with today's random
              details (the order after a swap, where a moved leaf or the removed activities go, the new subtree's
              shape, a loop's body or redo side). Reported as in the training data (an action improves when its mean
              gain over the tries does) and as "some try improves".
    full      the same mutations with every detail chosen instead of random (full_candidates): a swap with each
              order of the children (all orders up to 4 children, else 24 of them), a move to every operator node
              and position, a removal whose activities come back as the removed subtree itself or as one SEQ / XOR /
              AND of them, at every operator node and position, and a loop with the activity as body or as redo.
              A large tree has tens of thousands of these: they are tried in random order for --full-seconds, so the
              share found is a lower bound (the share tried is reported).
    two-step  only for the trees no single mutation (today's tries or full) improves: the children of the first try
              of every action, the best --first-steps of them, each with every allowed action once more (today's
              details), for --two-seconds: does a path of two mutations improve the tree?

Writes GNN/results/headroom/ (--out-dir): trees.csv (one row per tree), runs.csv and summary.md. Resumable: a run
(log, seed) whose rows are in trees.csv is not run again.

Usage (from the repository root; UCloud 48 vCPUs):
    python GNN/headroom.py --memory-gb 280
"""
import argparse
import csv
import itertools
import os
import random
import statistics
import sys
import time
from collections import defaultdict
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
import multiprocessing as mp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "tests", "bayesian_optimization"))
sys.path.insert(0, os.path.join(ROOT, "tests", "validation"))

import record as R  # noqa: E402  (the validation logs, the logs folder, GAIN)

GAIN = R.GAIN
SEED_START = 2000
KINDS = ("swap", "move", "removal", "loop")
TREE_FIELDS = ["log", "seed", "generation", "which", "nodes", "objective", "today_actions", "today_mean_best",
               "today_try_best", "full_candidates", "full_tried", "full_best", "full_best_kind",
               "full_best_swap", "full_best_move", "full_best_removal", "full_best_loop", "local_optimum",
               "two_first", "two_tried", "two_best", "seconds"]
RUN_FIELDS = ["log", "seed", "status", "generations", "run_seconds", "trees", "seconds_total", "error"]


# ------------------------------------------------------------------------------------------------ full actions
def full_candidates(tree, rng):
    """Every fully specified mutation of a tree, as tuples over its pre-order node indexes:
        ("swap", node, operator, order)         order: a permutation of the node's children (after a loop's taus go)
        ("move", leaf, target, position)        the leaf inserted at that position among the target's children
        ("removal", node, shape, target, position)   shape: subtree (the removed subtree itself), seq, xor, and
                                                     (one operator over its activities) or leaf (a single activity)
        ("loop", leaf, side)                    side 0: loop(activity, tau); side 1: loop(tau, activity)
    The moves and removals leave out putting a node back where it was."""
    from src.ProcessTree import Operator
    from src.gnn.actions import _removable, is_tau, swap_targets
    nodes = tree.get_all_nodes()
    index = {id(n): i for i, n in enumerate(nodes)}
    ops = [i for i, n in enumerate(nodes) if n.operator is not None]
    out = []
    for i in ops:                                                       # swaps
        node = nodes[i]
        k = len([c for c in node.children if not is_tau(c)]) if node.operator == Operator.LOOP else len(node.children)
        if k <= 4:
            orders = list(itertools.permutations(range(k)))
        else:
            base = tuple(range(k))
            orders = {base, base[::-1]}
            while len(orders) < 24:
                p = list(base)
                rng.shuffle(p)
                orders.add(tuple(p))
            orders = sorted(orders)
        out += [("swap", i, op.value, order) for op in swap_targets(node) for order in orders]

    def subtree_of(i):
        return set(range(i, i + len(nodes[i].get_all_nodes())))
    for i, leaf in enumerate(nodes):                                    # moves and loops
        if leaf.operator is not None or leaf.label is None:
            continue
        out += [("loop", i, 0), ("loop", i, 1)]
        if not _removable(leaf):
            continue
        parent = index[id(leaf.parent)]
        here = leaf.parent.children.index(leaf)
        for j in ops:
            k = len(nodes[j].children) - (1 if j == parent else 0)
            out += [("move", i, j, p) for p in range(k + 1) if not (j == parent and p == here)]
    for i in ops:                                                       # removals
        node = nodes[i]
        if node.parent is None or not _removable(node):
            continue
        inside = subtree_of(i)
        acts = [n.label for n in node.get_all_nodes() if n.operator is None and n.label is not None]
        shapes = ["subtree"] + (["seq", "xor", "and"] if len(acts) >= 2 else ["leaf"] if len(acts) == 1 else [])
        parent = index[id(node.parent)]
        here = node.parent.children.index(node)
        for j in ops:
            if j in inside:
                continue
            k = len(nodes[j].children) - (1 if j == parent else 0)
            for p in range(k + 1):
                for shape in shapes:
                    if shape == "subtree" and j == parent and p == here:
                        continue
                    out.append(("removal", i, shape, j, p))
    return out


def apply_full(tree, cand):
    """The child of a fully specified mutation (a new tree; the tree is not changed)."""
    from src.Mutator import deep_copy_tree
    from src.ProcessTree import Operator, ProcessTree
    from src.gnn.actions import is_tau
    copy = deep_copy_tree(tree)
    nodes = copy.get_all_nodes()
    kind = cand[0]
    if kind == "swap":
        _, i, op, order = cand
        node = nodes[i]
        if node.operator == Operator.LOOP:          # as GTM's swap: a loop's taus go
            node.children = [c for c in node.children if not is_tau(c)]
        node.operator = Operator(op)
        node.children = [node.children[p] for p in order]
    elif kind == "move":
        _, i, j, p = cand
        leaf, target = nodes[i], nodes[j]
        leaf.parent.children.remove(leaf)
        target.children.insert(p, leaf)
        leaf.parent = target
    elif kind == "removal":
        _, i, shape, j, p = cand
        node, target = nodes[i], nodes[j]
        node.parent.children.remove(node)
        if shape == "subtree":
            new = node
        else:
            acts = [n.label for n in node.get_all_nodes() if n.operator is None and n.label is not None]
            if shape == "leaf":
                new = ProcessTree(label=acts[0])
            else:
                new = ProcessTree(operator={"seq": Operator.SEQUENCE, "xor": Operator.XOR,
                                            "and": Operator.PARALLEL}[shape])
                for a in acts:
                    new.add_child(ProcessTree(label=a))
        target.children.insert(p, new)
        new.parent = target
    elif kind == "loop":
        _, i, side = cand
        leaf = nodes[i]
        activity = leaf.label
        leaf.label = None
        leaf.operator = Operator.LOOP
        body, redo = ProcessTree(label=activity, parent=leaf), ProcessTree(parent=leaf)
        leaf.children = [body, redo] if side == 0 else [redo, body]
    else:
        raise ValueError(kind)
    return copy


# ------------------------------------------------------------------------------------------------ one tree
def measure_tree(tree, objective, activities, task, rng):
    """The three measurements for one tree (see the module text)."""
    from src.Mutator import deep_copy_tree
    from src.gnn import actions
    t0 = time.time()
    cache = {}

    def obj(t):
        key = str(t)
        if key not in cache:
            try:
                cache[key] = objective.fitness(t)
            except Exception:  # a tree the replay cannot handle
                cache[key] = None
        return cache[key]
    base = tree.get_fitness()
    if base is None:
        base = obj(tree)
    activities = list(activities)

    # today: every allowed action, --repeats tries with today's random details
    today_mean, today_try, first = float("-inf"), float("-inf"), []
    allowed = actions.allowed_actions(tree)
    for a in allowed:
        gains = []
        for r in range(task["repeats"]):
            copy = deep_copy_tree(tree)
            try:
                child = actions.apply(copy, a.kind, copy.get_all_nodes()[a.node], a.operator, activities)
            except Exception:
                continue
            o = obj(child)
            if o is None:
                continue
            gains.append(o - base)
            if r == 0:
                first.append((o - base, child))
        if gains:
            today_mean = max(today_mean, statistics.mean(gains))
            today_try = max(today_try, max(gains))

    # full: every detail chosen, tried in random order within the time budget
    cands = full_candidates(tree, rng)
    rng.shuffle(cands)
    best_kind = {k: float("-inf") for k in KINDS}
    deadline = time.time() + task["full_seconds"]
    tried = 0
    for cand in cands:
        if time.time() > deadline:
            break
        tried += 1
        try:
            o = obj(apply_full(tree, cand))
        except Exception:
            o = None
        if o is not None:
            best_kind[cand[0]] = max(best_kind[cand[0]], o - base)
    full_best = max(best_kind.values())
    full_kind = max(best_kind, key=best_kind.get) if full_best > float("-inf") else ""
    local = today_try <= GAIN and full_best <= GAIN

    # two steps, for the trees no single mutation improves
    two_best, two_tried, n_first = float("-inf"), 0, 0
    if local and first:
        seen, starts = set(), []
        for g, child in sorted(first, key=lambda x: -x[0]):
            key = str(child)
            if key not in seen:
                seen.add(key)
                starts.append(child)
        starts = starts[:task["first_steps"]]
        n_first = len(starts)
        deadline = time.time() + task["two_seconds"]
        for child in starts:
            for a in actions.allowed_actions(child):
                if time.time() > deadline:
                    break
                copy = deep_copy_tree(child)
                try:
                    second = actions.apply(copy, a.kind, copy.get_all_nodes()[a.node], a.operator, activities)
                except Exception:
                    continue
                two_tried += 1
                o = obj(second)
                if o is not None:
                    two_best = max(two_best, o - base)
            if time.time() > deadline:
                break

    def num(x):
        return round(x, 4) if x > float("-inf") else ""
    return {"nodes": len(tree.get_all_nodes()), "objective": round(base, 4), "today_actions": len(allowed),
            "today_mean_best": num(today_mean), "today_try_best": num(today_try), "full_candidates": len(cands),
            "full_tried": tried, "full_best": num(full_best), "full_best_kind": full_kind,
            **{f"full_best_{k}": num(best_kind[k]) for k in KINDS}, "local_optimum": int(local),
            "two_first": n_first, "two_tried": two_tried, "two_best": num(two_best),
            "seconds": round(time.time() - t0, 1)}


# ------------------------------------------------------------------------------------------------ one run
def run_task(task):
    """One GTM run with GNN v1 fast, then the measurements on its best trees at the chosen generations."""
    import numpy as np
    import bo_common as C
    C.limit_threads()
    from src.FileLoader import FileLoader
    from src.GeneticAlgorithm import GeneticAlgorithm, call_with_big_stack
    from src.Mutator import canonical
    from src.SupressPrints import SuppressPrints
    from src.gnn.chooser import GNNChooser
    from src.utils import load_hyperparameters_from_csv
    t0 = time.time()
    random.seed(task["seed"])
    np.random.seed(task["seed"])
    with SuppressPrints():
        el = FileLoader.load_eventlog(task["file"])
    hp = load_hyperparameters_from_csv(os.path.join(ROOT, "best_parameters.csv"))
    hp["mutator"].chooser = GNNChooser(task["model"], tau=task["tau"], eps=task["eps"])
    ga = GeneticAlgorithm()
    with SuppressPrints():
        ga.run(eventlog=el, population_size=hp["population_size"], mutator=hp["mutator"], generator=hp["generator"],
               objective=hp["objective"], coverage=hp["coverage"], min_support=hp["min_support"],
               activity_floor=hp["activity_floor"], stagnation_limit=task["stagnation_limit"],
               time_limit=task["time_limit"])
    run_seconds = time.time() - t0
    objective = hp["objective"]   # set to L_f by the run
    activities = sorted(ga.filtered_eventlog.unique_activities())
    pops = ga.monitor.populations
    last = len(pops) - 1
    picks, seen = [], set()
    for at in task["at"]:
        g = last if at < 0 else min(at, last)
        trees = [t for t in pops[g].get_population() if t.get_fitness() is not None]
        if not trees:
            continue
        best = max(trees, key=lambda t: t.get_fitness())
        key = canonical(best)
        if key in seen:
            continue
        seen.add(key)
        picks.append((g, "last" if g == last else f"gen {at}", best))
    rng = random.Random(task["seed"] + 13)
    rows = []
    for g, which, tree in picks:
        random.seed(task["seed"] * 1000 + g)          # today's random details
        row = call_with_big_stack(measure_tree, tree, objective, activities, task, rng)
        rows.append({"log": task["log"], "seed": task["seed"], "generation": g, "which": which, **row})
    run = {"log": task["log"], "seed": task["seed"], "status": "ok", "generations": len(pops),
           "run_seconds": round(run_seconds, 1), "trees": len(rows), "seconds_total": round(time.time() - t0, 1)}
    return run, rows


# ------------------------------------------------------------------------------------------------ summary
def summarize(out_dir):
    path = os.path.join(out_dir, "trees.csv")
    if not os.path.exists(path):
        return
    with open(path, newline="") as fh:
        rows = list(csv.DictReader(fh))

    def f(r, k):
        return float(r[k]) if r[k] not in ("", None) else float("-inf")
    groups = defaultdict(list)
    for r in rows:
        stage = "last" if r["which"] == "last" else ("early (gen <= 10)" if int(r["generation"]) <= 10 else "middle")
        for key in (("all", "all"), (r["log"], "all"), ("all", stage)):
            groups[key].append(r)

    def share(rs, cond):
        return f"{100 * sum(1 for r in rs if cond(r)) / len(rs):.0f} %" if rs else "-"
    lines = ["# Step 0: room for a better mutation chooser", "",
             f"{len(rows)} best trees of GTM runs with GNN v1 (fast) on the validation logs. A child improves the tree "
             f"when its objective on L_f is more than {GAIN} above the tree's. Today = every allowed action with "
             "today's random details (3 tries); full = the same mutations with every detail chosen (a lower bound: "
             "only the share tried was evaluated); two steps = only for the trees that no single mutation improves.",
             "", "| Logs | Trees | Tree size (median) | Today: an action improves on average (as the training data) | "
             "Today: some try improves | Full: some fully chosen mutation improves (share tried) | Either | "
             "No single mutation improves | Of those: a two-step path improves |", "|---|---|---|---|---|---|---|---|---|"]
    order = lambda k: (k[0] != "all", k[0], k[1] != "all", k[1])  # noqa: E731
    for key in sorted(groups, key=order):
        rs = groups[key]
        loc = [r for r in rs if r["local_optimum"] == "1"]
        loc_tried = [r for r in loc if int(r["two_tried"] or 0) > 0]
        tried = statistics.mean(int(r["full_tried"]) / max(int(r["full_candidates"]), 1) for r in rs)
        label = key[0] if key[1] == "all" else f"{key[0]}: {key[1]}"
        lines.append(
            f"| {label} | {len(rs)} | {statistics.median(int(r['nodes']) for r in rs):.0f} | "
            f"{share(rs, lambda r: f(r, 'today_mean_best') > GAIN)} | {share(rs, lambda r: f(r, 'today_try_best') > GAIN)} | "
            f"{share(rs, lambda r: f(r, 'full_best') > GAIN)} ({100 * tried:.0f} %) | "
            f"{share(rs, lambda r: max(f(r, 'today_try_best'), f(r, 'full_best')) > GAIN)} | "
            f"{share(rs, lambda r: r['local_optimum'] == '1')} | "
            f"{share(loc_tried, lambda r: f(r, 'two_best') > GAIN)} of {len(loc_tried)} |")
    improving = [r for r in rows if f(r, "full_best") > GAIN]
    if improving:
        lines += ["", "Which fully chosen mutation improved the trees that today's tries did not (the best kind per "
                  "tree):", "", "| Kind | Trees |", "|---|---|"]
        new = [r for r in improving if f(r, "today_try_best") <= GAIN]
        for k in KINDS:
            lines.append(f"| {k} | {sum(1 for r in new if r['full_best_kind'] == k)} of {len(new)} |")
    with open(os.path.join(out_dir, "summary.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


# ------------------------------------------------------------------------------------------------ main
def main():
    import bo_common as C
    import run_validation as V
    ap = argparse.ArgumentParser(description="Room for a better mutation chooser (GNN v2, step 0).")
    ap.add_argument("--out-dir", default=os.path.join(ROOT, "GNN", "results", "headroom"))
    ap.add_argument("--logs", nargs="+", default=list(R.VALIDATION), help="validation logs (default: all 6)")
    ap.add_argument("--seeds", type=int, default=4, help="runs per log (seeds 2000, 2001, ...)")
    ap.add_argument("--at", type=int, nargs="+", default=[10, 25, 50, -1],
                    help="generations whose best tree is measured (-1: the last; default 10 25 50 -1)")
    ap.add_argument("--repeats", type=int, default=3, help="tries of each action with today's details (3)")
    ap.add_argument("--full-seconds", type=float, default=120, help="fully chosen mutations per tree, at most (120)")
    ap.add_argument("--first-steps", type=int, default=30, help="first steps of the two-step search (30)")
    ap.add_argument("--two-seconds", type=float, default=180, help="two-step search per tree, at most (180)")
    ap.add_argument("--model", default=os.path.join(ROOT, "GNN", "models", "v1_tree", "weights.npz"))
    ap.add_argument("--tau", type=float, default=0.1)
    ap.add_argument("--eps", type=float, default=0.1)
    ap.add_argument("--time-limit", type=float, default=60)
    ap.add_argument("--stagnation-limit", type=int, default=50)
    ap.add_argument("--logs-dir", default=os.path.join(R.LOGS_DIR, "bo_candidates"))
    ap.add_argument("--workers", type=int, default=0)
    ap.add_argument("--memory-gb", type=float, default=0, help="memory to plan with (default: 80 %% of the job's)")
    ap.add_argument("--summary-only", action="store_true")
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    if args.summary_only:
        summarize(args.out_dir)
        return
    from src.gnn import fast
    fast.warm_up()
    trees_csv = os.path.join(args.out_dir, "trees.csv")
    done = set()
    if os.path.exists(os.path.join(args.out_dir, "runs.csv")):
        with open(os.path.join(args.out_dir, "runs.csv"), newline="") as fh:
            done = {(r["log"], int(r["seed"])) for r in csv.DictReader(fh) if r["status"] == "ok"}
    tasks = []
    for log in args.logs:
        path = os.path.join(args.logs_dir, R.VALIDATION[log])
        if not os.path.exists(path):
            sys.exit(f"missing log {log}: {path}")
        for seed in range(SEED_START, SEED_START + args.seeds):
            if (log, seed) not in done:
                tasks.append({"log": log, "seed": seed, "file": path, "model": args.model, "tau": args.tau,
                              "eps": args.eps, "time_limit": args.time_limit, "stagnation_limit": args.stagnation_limit,
                              "at": args.at, "repeats": args.repeats, "full_seconds": args.full_seconds,
                              "first_steps": args.first_steps, "two_seconds": args.two_seconds})
    workers = args.workers or C.physical_cores()[0]
    budget = args.memory_gb or 0.8 * V.memory_limit_gb()
    need = {id(t): 0.4 + os.path.getsize(t["file"]) / 1024 ** 3 * 35 for t in tasks}
    tasks.sort(key=lambda t: -need[id(t)])
    print(f"{len(tasks)} runs to do, at most {workers} at a time", flush=True)
    pending, running, n = list(tasks), {}, 0
    with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context("spawn"), max_tasks_per_child=1) as pool:
        while pending or running:
            j = 0
            while j < len(pending) and len(running) < workers:
                if not running or sum(g for _, g in running.values()) + need[id(pending[j])] <= budget:
                    task = pending.pop(j)
                    running[pool.submit(run_task, task)] = (task, need[id(task)])
                else:
                    j += 1
            finished, _ = wait(list(running), return_when=FIRST_COMPLETED)
            for fut in finished:
                task, _ = running.pop(fut)
                n += 1
                try:
                    run, rows = fut.result()
                except Exception as e:  # noqa: BLE001
                    run, rows = {"log": task["log"], "seed": task["seed"], "status": "error",
                                 "error": f"{type(e).__name__}: {e}"[:300]}, []
                C.append_rows(trees_csv, TREE_FIELDS, rows)
                C.append_rows(os.path.join(args.out_dir, "runs.csv"), RUN_FIELDS, [run])
                print(f"[{time.strftime('%H:%M:%S')}] {n}/{len(tasks)} {task['log']} seed {task['seed']}: "
                      f"{run['status']} {len(rows)} trees {run.get('error', '')}", flush=True)
    summarize(args.out_dir)


if __name__ == "__main__":
    main()
