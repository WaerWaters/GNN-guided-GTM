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
        # many cores, not a set of pinned threads: measured with bench_cores.py on a 24-vCPU UCloud job, 24
        # processes each ran at 97 % of the speed of one process alone. So every vCPU of the limit counts as a core.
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


def _with_timeout(fn, seconds):
    if not seconds or seconds <= 0 or not hasattr(signal, "SIGALRM"):
        return fn()

    def handler(signum, frame):
        raise _Timeout()

    old = signal.signal(signal.SIGALRM, handler)
    signal.alarm(int(seconds))
    try:
        return fn()
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old)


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


def _pm4py_metrics(el, tree, timeout):
    """The benchmark metrics on the full log with pm4py (as in the results tables). On a timeout the metrics
    computed so far are kept and status says eval_timeout."""
    from src.Evaluator import SingleEvaluator
    from src.GeneticAlgorithm import call_with_big_stack
    from src.PetriNet import PetriNet
    from src.SupressPrints import SuppressPrints
    res = {}
    try:
        with SuppressPrints():
            # the conversion follows the tree's depth (GTM's big stack); the metrics work on the flat Petri net and
            # stay in this thread, where the timeout's alarm signal arrives
            net, im, fm = call_with_big_stack(tree.to_pm4py_pn)
            ev = SingleEvaluator(pn=PetriNet.from_pm4py(net, im, fm), eventlog=el, pt=None)
            res["fitness"] = _with_timeout(lambda: ev.get_replay_fitness()["log_fitness"], timeout)
            res["precision"] = _with_timeout(ev.get_precision, timeout)
            res["f1"] = ev.get_f1_score(res["precision"], res["fitness"])
            res["simplicity"] = _with_timeout(ev.get_simplicity, timeout)
            res["generalization"] = _with_timeout(ev.get_generalization, timeout)
    except _Timeout:
        res["status"] = "eval_timeout"
    return res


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
