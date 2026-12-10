"""Shared code of the test scripts (tests/smac, tests/validation, tests/convergence). (The folder's name is from the
first tuning studies, which used Optuna; their scripts and results are in the git history before the tag gnn-v1.)

One GTM run (run_one) = our version of GTM (src/) with one setting of the hyperparameters (counts, as in
best_parameters.csv) on one event log. Its score is GTM's objective (0-100) of the returned tree on the FULL event
log, computed with the C++ replay, as in the GTM paper's hyperparameter search; optionally also the pm4py metrics.
Also: the number of physical cores, one thread per worker, CSV helpers.
"""
import csv
import os
import random
import signal
import subprocess
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

# tuning logs: the three of the GTM paper's hyperparameter search, plus BPIC14_f (BPI Challenge 2014 incident
# activity log as filtered by Augusto et al. 2019; 41,353 cases with a long tail of 14,948 variants). None of them is
# a benchmark log. tests/smac adds BPIC15_3f (smac_common.TUNING_LOGS); a study's logs are in its settings.json.
ALL_LOGS = {
    "2013-cp": "BPI_Challenge_2013_closed_problems.xes",
    "2012": "BPI_Challenge_2012.xes",
    "Sepsis": "Sepsis Cases - Event Log.xes",
    "BPIC14_f": "BPIC14_f.xes",
}
PAPER_LOGS = ("2013-cp", "2012", "Sepsis")


def logs_of(out_dir, default=None):
    """The logs of the study in out_dir (from its settings.json), or `default` (all logs) if there is none yet."""
    import json
    path = os.path.join(out_dir, "settings.json")
    if os.path.exists(path):
        with open(path) as fh:
            logs = json.load(fh).get("logs")
        if logs:
            return list(logs)
    return list(default) if default else list(ALL_LOGS)


OBJECTIVE = {"simplicity": 10, "refined_simplicity": 10, "ftr_fitness": 50, "ftr_precision": 30}  # = src/utils.py


def limit_threads():
    """One thread per GTM process (set before numpy/scipy are imported in a worker)."""
    for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        os.environ[var] = "1"


def _cgroup_cpu_limit():
    """CPU limit of this container (e.g. 24 on a 24-vCPU UCloud job), or None if there is none. A container can see
    all CPUs of the machine it runs on, while it is only given the time of a few of them."""
    try:  # cgroup v2: "max 100000" or "<quota> <period>"
        with open("/sys/fs/cgroup/cpu.max") as fh:
            quota, period = fh.read().split()[:2]
        if quota != "max":
            return max(1, int(int(quota) / int(period)))
    except (OSError, ValueError):
        pass
    try:  # cgroup v1
        with open("/sys/fs/cgroup/cpu/cpu.cfs_quota_us") as fh:
            quota = int(fh.read())
        with open("/sys/fs/cgroup/cpu/cpu.cfs_period_us") as fh:
            period = int(fh.read())
        if quota > 0:
            return max(1, int(quota / period))
    except (OSError, ValueError):
        pass
    return None


def _threads_per_core():
    try:
        out = subprocess.run(["lscpu", "-p=CPU,CORE,SOCKET"], capture_output=True, text=True, timeout=10).stdout
        cpus, cores = 0, set()
        for line in out.splitlines():
            if line.startswith("#") or not line.strip():
                continue
            cpu, core, sock = line.split(",")[:3]
            cpus += 1
            cores.add((core, sock))
        return max(1, round(cpus / len(cores))) if cores else 2
    except Exception:
        return 2


def physical_cores():
    """(cores to use, vCPUs available). With a container CPU limit (cgroup), every vCPU of the limit is used.
    Without one (a normal computer), two vCPUs that are threads of the same physical core count as one core,
    because two GTM runs sharing a core each get less than a full core and look worse under the time limit."""
    try:
        usable = len(os.sched_getaffinity(0))
    except AttributeError:
        usable = os.cpu_count() or 1
    limit = _cgroup_cpu_limit()
    if limit is not None:
        # A container limit (e.g. a UCloud job) is a share of CPU time that the system spreads over the machine's
        # many cores, not a set of pinned threads: measured (bench_cores.py, in the git history) on a
        # 24-vCPU UCloud job, 24 processes each ran at 97 % of the speed of one process alone. So every vCPU of the limit counts as a core.
        usable = min(usable, limit)
        return usable, usable
    cores = max(1, usable // _threads_per_core())
    return cores, usable


# ----------------------------------------------------------------------------------------------- worker side
_LOG_CACHE = {}
_FULL_OBJECTIVE = {}


def _load(logs_dir, name):
    if name not in _LOG_CACHE:
        from src.FileLoader import FileLoader
        _LOG_CACHE[name] = FileLoader.load_eventlog(os.path.join(logs_dir, ALL_LOGS[name]))
    return _LOG_CACHE[name]


def _full_objective(logs_dir, name):
    """GTM's objective on the full log (built once per worker and log)."""
    if name not in _FULL_OBJECTIVE:
        from src.Objective import Objective
        ob = Objective(dict(OBJECTIVE))
        ob.set_event_log(_load(logs_dir, name))
        _FULL_OBJECTIVE[name] = ob
    return _FULL_OBJECTIVE[name]


class _Timeout(Exception):
    pass


class _MemoryLimit(_Timeout):
    """The process grew by more than the step's memory limit (a kind of timeout: status eval_timeout)."""


def _rss_gb():
    """This process's resident memory in GB (Linux; 0 where /proc is missing)."""
    try:
        with open("/proc/self/statm") as fh:
            return int(fh.read().split()[1]) * os.sysconf("SC_PAGE_SIZE") / 1024 ** 3
    except (OSError, ValueError, AttributeError):
        return 0.0


def _with_timeout(fn, seconds, memory_gb=None):
    """fn(), stopped after `seconds` (SIGALRM) and, with memory_gb, once this process has grown by more than memory_gb
    GB since the call began (a watchdog thread looks every 0.2 s and interrupts with SIGUSR1): either raises _Timeout
    (_MemoryLimit for the memory) in the calling thread, which must be the main thread. Without the memory limit a
    big tree's pm4py replay could take a run's process, and with many at once the job, past the machine's memory."""
    use_time = bool(seconds) and seconds > 0 and hasattr(signal, "SIGALRM")
    use_memory = (bool(memory_gb) and memory_gb > 0 and hasattr(signal, "SIGUSR1")
                  and threading.current_thread() is threading.main_thread())
    if not use_time and not use_memory:
        return fn()
    stop = threading.Event()

    def on_alarm(signum, frame):
        raise _Timeout()

    def on_memory(signum, frame):
        if not stop.is_set():
            raise _MemoryLimit(f"more than {memory_gb:g} GB")

    old_alarm = signal.signal(signal.SIGALRM, on_alarm) if use_time else None
    old_usr1 = signal.signal(signal.SIGUSR1, on_memory) if use_memory else None
    watcher = None
    if use_memory:
        start, pid = _rss_gb(), os.getpid()

        def watch():
            while not stop.wait(0.2):
                if _rss_gb() - start > memory_gb:
                    os.kill(pid, signal.SIGUSR1)
                    return
        watcher = threading.Thread(target=watch, daemon=True)
        watcher.start()
    if use_time:
        signal.alarm(max(1, int(seconds)))
    try:
        return fn()
    finally:
        stop.set()
        if use_time:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, old_alarm)
        if watcher is not None:
            watcher.join()   # no signal after the old handler is back (SIGUSR1's default ends the process)
            signal.signal(signal.SIGUSR1, old_usr1)


def run_one(task):
    """One GTM run. task = dict(log, params, seed, logs_dir, time_limit, stagnation_limit, pm4py_metrics,
    eval_timeout). Returns a dict with the score (objective on the full log, 0-100) and run information."""
    import numpy as np
    from src.utils import build_hyperparameters, hyperparameters_from_row
    from src.GeneticAlgorithm import GeneticAlgorithm, call_with_big_stack
    from src.SupressPrints import SuppressPrints

    log, p, seed = task["log"], task["params"], task["seed"]
    out = {"log": log, "seed": seed, "status": "ok", "error": ""}
    try:
        el = _load(task["logs_dir"], log)
        random.seed(seed)
        np.random.seed(seed)
        hp = build_hyperparameters(**hyperparameters_from_row(p))
        ga = GeneticAlgorithm()
        t0 = time.time()
        with SuppressPrints():
            tree = ga.run(eventlog=el, stagnation_limit=task["stagnation_limit"], time_limit=task["time_limit"], **hp)
        out["time_s"] = round(time.time() - t0, 2)
        out["generations"] = len(ga.monitor.generations)
        stats = getattr(hp["mutator"], "ours_stats", {})
        out["first_inductive"] = stats.get("first_inductive", "")  # different trees of the inductive miner in P1
        out["first_repeats"] = stats.get("first_repeats", "")      # repeated trees among its runs
        out["stopped_by"] = "time" if out["time_s"] >= task["time_limit"] - 0.5 else "stagnation"
        out["tree_nodes"], out["tree_depth"] = tree_size(tree)
        chooser = hp["mutator"].chooser
        if hasattr(chooser, "summary"):   # the GNN chooser: its share of the run's time
            s = chooser.summary()
            out["chooser_seconds"] = round(s["seconds"] + s["setup_seconds"], 3)
        # None if the time limit came before the first population was scored (e.g. a filter that keeps thousands of
        # variants): the run still gets its score on the full log below, so the BO learns that the setting is bad
        # instead of losing the trial
        fitness = tree.get_fitness()
        out["filtered_objective"] = round(fitness, 4) if fitness is not None else ""
        with SuppressPrints():   # with GTM's big stack: a very deep final tree must not end in a RecursionError
            out["score"] = round(call_with_big_stack(_full_objective(task["logs_dir"], log).fitness, tree), 4)
        if task.get("pm4py_metrics"):
            out.update(_pm4py_metrics(el, tree, task.get("eval_timeout", 1800)))
    except Exception as e:  # the trial records what went wrong
        out["status"] = "error"
        out["error"] = f"{type(e).__name__}: {e}"[:300]
    return out


def _pm4py_metrics(el, tree, timeout, workers=1, memory_gb=None, worker_memory_gb=None):
    """The benchmark metrics on the full log with pm4py (as in the results tables: pm4py's token-replay fitness,
    ETConformance precision, token-based generalization, arc-degree simplicity, as src/Evaluator.SingleEvaluator), on
    pm4py_net's net, so the same tree always gets the same numbers. Fitness and generalization come from one token
    replay (replay_metrics; with workers > 1 its variants are replayed in that many processes), each step within
    timeout seconds and memory_gb GB more memory for this process (worker_memory_gb for each replay process). On a
    timeout or past the memory the metrics computed so far are kept, status says eval_timeout and error says which."""
    from pm4py.algo.evaluation.precision.variants.etconformance_token import apply as precision
    from pm4py.algo.evaluation.simplicity.variants.arc_degree import apply as simplicity
    from src.SupressPrints import SuppressPrints
    res = {}
    try:
        with SuppressPrints():
            # the conversion follows the tree's depth (GTM's big stack); the metrics work on the flat Petri net and
            # stay in this thread, where the timeout's alarm signal arrives
            net, im, fm = pm4py_net(tree)
            log = el.to_pm4py()
            record = tree_record(tree) if workers > 1 else None
            res["fitness"], generalization = _with_timeout(
                lambda: replay_metrics(log, net, im, fm, record, workers, worker_memory_gb), timeout, memory_gb)
            res["precision"] = _with_timeout(lambda: precision(log, net, im, fm), timeout, memory_gb)
            p, f = res["precision"], res["fitness"]
            res["f1"] = 2 * p * f / (p + f) if p + f else 0.0   # as SingleEvaluator.get_f1_score
            res["simplicity"] = _with_timeout(lambda: simplicity(net), timeout, memory_gb)
            res["generalization"] = generalization
    except _MemoryLimit as e:
        res["status"], res["error"] = "eval_timeout", f"pm4py's metrics past the memory limit ({e})"
    except _Timeout:
        res["status"], res["error"] = "eval_timeout", f"pm4py's metrics past the time limit ({timeout:g} s)"
    return res


# ----------------------------------------------------------------------------------------------- pm4py's replay
# pm4py's token-replay fitness and generalization (as src/Evaluator.SingleEvaluator reports them) from one replay whose
# variants can be spread over processes. Each variant is replayed by pm4py's own code (its token replay on a log of
# those variants, with the parameters pm4py's fitness uses), and pm4py's own evaluate() and get_generalization() then
# get the traces in the log's order, so the numbers are pm4py's to the last bit (tests/test_parallel_replay.py). This
# holds because a variant's replay does not depend on the other variants (pm4py's caches are off; what it shares
# between traces is only written), on how often it occurs (only place-level fitness, off, uses that), nor on
# consider_remaining_in_fitness (only the trace's fitness value does), which pm4py's generalization leaves off.
_REPLAY = {}   # in a replay worker: the Petri net of the tree


def _stable_classes():
    """pm4py's place, transition and arc with a hash that is their number in the net (pm4py: the object's address),
    so sets of them iterate in the same order in every evaluation and process (pm4py_net). Made once per process
    (pm4py is imported only when needed)."""
    if "classes" in _REPLAY:
        return _REPLAY["classes"]
    from pm4py.objects.petri_net.obj import PetriNet as Pm4pyNet

    class _StablePlace(Pm4pyNet.Place):
        def __init__(self, name, number):
            super().__init__(name)
            self.number = number

        def __hash__(self):
            return self.number

        __eq__ = Pm4pyNet.Place.__eq__

    class _StableTransition(Pm4pyNet.Transition):
        def __init__(self, name, label, number):
            super().__init__(name, label)
            self.number = number

        def __hash__(self):
            return self.number

        __eq__ = Pm4pyNet.Transition.__eq__

    class _StableArc(Pm4pyNet.Arc):
        def __init__(self, source, target, weight, number):
            super().__init__(source, target, weight)
            self.number = number

        def __hash__(self):
            return self.number

        __eq__ = Pm4pyNet.Arc.__eq__
    _REPLAY["classes"] = _StablePlace, _StableTransition, _StableArc
    return _REPLAY["classes"]


def pm4py_net(tree):
    """(net, initial marking, final marking) for pm4py's metrics of a tree: pm4py's conversion, made the same every
    time. pm4py's token replay depends on the order in which it meets the net's places, transitions and arcs in sets
    (their hash is the object's address) and on the silent transitions' names (pm4py's conversion gives random ones,
    SingleEvaluator's tau_0, tau_1, ... in set order); so the same tree could get a different fitness from one
    evaluation to the next (up to 0.06 on Receipt). Here every name comes from the net's structure and every object
    hashes to its place in the sorted names: the same tree gives the same numbers, in any process."""
    from pm4py.objects.petri_net.obj import Marking
    from pm4py.objects.petri_net.obj import PetriNet as Pm4pyNet
    from src.GeneticAlgorithm import call_with_big_stack
    _StablePlace, _StableTransition, _StableArc = _stable_classes()
    net0, im0, fm0 = call_with_big_stack(tree.to_pm4py_pn)
    place_name = {p: p.name for p in net0.places}   # p_0, p_1, ... in the order pm4py's conversion makes them
    if len(set(place_name.values())) != len(place_name):
        raise ValueError("the Petri net's place names are not unique")

    def side(arcs, end):
        return ",".join(sorted(place_name[getattr(a, end)] for a in arcs))
    keyed = []
    for t in net0.transitions:   # a visible transition by its label, a silent one by the places around it
        name = t.label if t.label is not None else f"tau({side(t.in_arcs, 'source')}>{side(t.out_arcs, 'target')})"
        keyed.append((name, t))
    keyed.sort(key=lambda x: x[0])
    trans_name, seen = {}, {}
    for name, t in keyed:   # the same places around two silent transitions: they are interchangeable
        seen[name] = seen.get(name, 0) + 1
        trans_name[t] = name if seen[name] == 1 else f"{name}#{seen[name]}"
    if len(set(trans_name.values())) != len(trans_name):
        raise ValueError("the Petri net's transition names are not unique")
    net = Pm4pyNet(net0.name)
    made = {}
    for i, p in enumerate(sorted(net0.places, key=lambda p: place_name[p])):
        made[p] = _StablePlace(place_name[p], i)
        net.places.add(made[p])
    for i, t in enumerate(sorted(net0.transitions, key=lambda t: trans_name[t])):
        made[t] = _StableTransition(trans_name[t], t.label, i)
        net.transitions.add(made[t])
    names = {**place_name, **trans_name}
    for i, a in enumerate(sorted(net0.arcs, key=lambda a: (names[a.source], names[a.target]))):
        arc = _StableArc(made[a.source], made[a.target], a.weight, i)
        net.arcs.add(arc)
        arc.source.out_arcs.add(arc)
        arc.target.in_arcs.add(arc)

    def marking(m):
        return Marking({made[p]: m[p] for p in sorted(m, key=lambda p: place_name[p])})
    return net, marking(im0), marking(fm0)


def _replay_variants(net, im, fm, variants):
    """pm4py's token replay of each variant (a tuple of activities), as pm4py's fitness calls it: per variant
    (trace_is_fit, trace_fitness, missing, consumed, remaining, produced tokens, names of the activated transitions)."""
    from pm4py.algo.conformance.tokenreplay import algorithm as executor
    from pm4py.algo.conformance.tokenreplay.variants import token_replay
    from pm4py.objects.log.obj import EventLog
    from pm4py.util import constants, variants_util
    from pm4py.util.xes_constants import DEFAULT_NAME_KEY
    log = EventLog([variants_util.variant_to_trace(v, parameters={constants.PARAMETER_CONSTANT_ACTIVITY_KEY:
                                                                   DEFAULT_NAME_KEY}) for v in variants])
    parameters = {   # as pm4py.algo.evaluation.replay_fitness.variants.token_replay.apply, without a progress bar
        token_replay.Parameters.ACTIVITY_KEY: DEFAULT_NAME_KEY,
        token_replay.Parameters.CONSIDER_REMAINING_IN_FITNESS: True,
        token_replay.Parameters.CLEANING_TOKEN_FLOOD: False,
        token_replay.Parameters.SHOW_PROGRESS_BAR: False,
        token_replay.Parameters.CASE_ID_KEY: constants.CASE_CONCEPT_NAME,
    }
    out = executor.apply(log, net, im, fm, variant=executor.Variants.TOKEN_REPLAY, parameters=parameters)
    return [(r["trace_is_fit"], r["trace_fitness"], r["missing_tokens"], r["consumed_tokens"], r["remaining_tokens"],
             r["produced_tokens"], [t.name for t in r["activated_transitions"]]) for r in out]


def _replay_init(record, memory_gb=None):
    limit_threads()
    _REPLAY["net"] = pm4py_net(tree_from_record(record))
    _REPLAY["memory_gb"] = memory_gb


def _replay_chunk(variants):
    # a variant past the process's memory limit stops the whole replay (_MemoryLimit, in the calling process)
    return _with_timeout(lambda: _replay_variants(*_REPLAY["net"], variants), None, _REPLAY.get("memory_gb"))


def _replay_task(task):
    i, variant = task
    return i, _replay_chunk([variant])


def replay_metrics(log, net, im, fm, record=None, workers=1, worker_memory_gb=None):
    """(log fitness, generalization) of pm4py's token replay of a pm4py event log on (net, im, fm), as pm4py's
    replay_fitness (token_replay) and generalization (token_based) give them. With workers > 1 and the tree's record
    (tree_record), each of that many processes builds the same net from the record (transitions matched by name) and
    replays a share of the variants, within worker_memory_gb GB more memory each."""
    import multiprocessing as mp
    from pm4py.algo.evaluation.generalization.variants.token_based import get_generalization
    from pm4py.algo.evaluation.replay_fitness.variants.token_replay import evaluate
    from pm4py.util.xes_constants import DEFAULT_NAME_KEY
    traces = [tuple(e[DEFAULT_NAME_KEY] for e in trace) for trace in log]   # as pm4py's token replay for an EventLog
    variants = list(dict.fromkeys(traces))
    by_name = {t.name: t for t in net.transitions}
    if len(by_name) != len(net.transitions):
        raise ValueError("the Petri net's transition names are not unique")
    if workers > 1 and record is not None and len(variants) > 1:
        # one variant per task, the longest first: a few variants take most of the time (a 335-node BPIC15_2f tree:
        # median 0.26 s, the slowest 22 s of 381 s), so they start first and the rest fill in around them
        order = sorted(variants, key=len, reverse=True)
        # a fresh process every 20 variants: what a long replay leaves behind does not add up past the memory limit
        pool = mp.get_context("spawn").Pool(min(workers, len(variants)), initializer=_replay_init,
                                            initargs=(record, worker_memory_gb), maxtasksperchild=20)
        try:   # in the order they finish: a variant past the memory limit stops the replay at once
            result = {}
            for i, part in pool.imap_unordered(_replay_task, enumerate(order), chunksize=1):
                result[order[i]] = part[0]
        finally:
            pool.terminate()   # also on a timeout: no process goes on replaying
            pool.join()
    else:
        result = dict(zip(variants, _replay_variants(net, im, fm, variants)))
    aligned = []
    for v in traces:
        fit, value, missing, consumed, remaining, produced, names = result[v]
        aligned.append({"trace_is_fit": fit, "trace_fitness": value, "missing_tokens": missing,
                        "consumed_tokens": consumed, "remaining_tokens": remaining, "produced_tokens": produced,
                        "activated_transitions": [by_name[x] for x in names]})
    return evaluate(aligned)["log_fitness"], get_generalization(net, aligned)


# ----------------------------------------------------------------------------------------------- files
def tree_size(tree):
    """(nodes, depth) of a process tree, without recursion (trees can be thousands of levels deep); a single
    leaf has depth 1."""
    nodes, depth, stack = 0, 0, [(tree, 1)]
    while stack:
        node, d = stack.pop()
        nodes += 1
        depth = max(depth, d)
        stack.extend((c, d + 1) for c in node.children)
    return nodes, depth


def tree_record(tree):
    """A process tree as a flat list in preorder, without recursion (for JSON): [parent index (-1: the root),
    operator (SEQ, XOR, AND, O, OR, <>) or None, label or None] per node; a leaf with neither is tau."""
    nodes, stack = [], [(tree, -1)]
    while stack:
        node, parent = stack.pop()
        nodes.append([parent, node.operator.value if node.operator is not None else None, node.label])
        here = len(nodes) - 1
        stack.extend((c, here) for c in reversed(node.children))
    return nodes


def tree_from_record(nodes):
    """The process tree of tree_record's list (src/ProcessTree.ProcessTree; children in their order)."""
    from src.ProcessTree import Operator, ProcessTree
    made = []
    for parent, operator, label in nodes:
        node = ProcessTree(operator=Operator(operator) if operator is not None else None, label=label)
        if parent >= 0:
            made[parent].add_child(node)
        made.append(node)
    return made[0]


def append_rows(path, fields, rows):
    """Appends rows to a CSV file. A file that exists keeps its columns: columns added to a script later are left
    out of an older results file instead of shifting its columns."""
    new = not os.path.exists(path) or os.path.getsize(path) == 0
    if not new:
        with open(path, newline="", encoding="utf-8") as fh:
            header = next(csv.reader(fh), None)
        if header:
            fields = header
    with open(path, "a", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        if new:
            w.writeheader()
        w.writerows(rows)


def read_csv(path):
    """Rows of a csv file. Some studies called the activity floor "activity_floor"; such a column is also given as
    "floor"."""
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        if "floor" not in r and "activity_floor" in r:
            r["floor"] = r["activity_floor"]
    return rows
