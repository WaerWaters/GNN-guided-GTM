"""What the SMAC tuning (tune.py) needs: the tuning logs, the full search space, one GTM run in a fresh process,
a pool that runs as many at a time as the cores and the memory allow, and saving SMAC's state safely (so a stop with
Ctrl-C does not break it). Needs SMAC3 (pip install smac==2.4.1; no compiler needed)."""
import json
import multiprocessing as mp
import os
import shutil
import signal
import sys
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
BO = os.path.join(ROOT, "tests", "bayesian_optimization")
sys.path.insert(0, BO)
sys.path.insert(0, ROOT)
import bo_common as C  # noqa: E402

# tuning logs: name -> (folder under the event-logs folder, file)
TUNING_LOGS = {
    "2013-cp": ("test", "BPI_Challenge_2013_closed_problems.xes"),
    "2012": ("test", "BPI_Challenge_2012.xes"),
    "Sepsis": ("test", "Sepsis Cases - Event Log.xes"),
    "BPIC14_f": ("bo_candidates", "BPIC14_f.xes"),
    "BPIC15_3f": ("bo_candidates", "BPIC15_3f.xes"),
}
# the largest search space the code allows (the full space); the three shares give the counts so that EliteCount + RandomCount <= PopulationSize and
# 2 <= TournamentSize <= PopulationSize always hold (counts()):
#   EliteCount = round(elite_share * PopulationSize)
#   RandomCount = round(random_share * (PopulationSize - EliteCount))
#   TournamentSize = 2 + round(tournament_share * (PopulationSize - 2))
SPACE = {
    "population_size": (20, 60, "int"),
    "elite_share": (0.0, 1.0, "float"),
    "random_share": (0.0, 1.0, "float"),
    "tournament_share": (0.0, 1.0, "float"),
    "tournament_mutation_rate": (0.01, 1.0, "float"),  # MutationProbability
    "crossover_probability": (0.0, 1.0, "float"),
    "log_filtering": (0.0, 0.10, "float"),             # InitialSamplingRate
    "coverage": (0.0, 1.0, "float"),
    "min_support": (0.0, 0.010, "float"),
    "activity_floor": (0.0, 0.20, "float"),
}
PARAM_COLS = ["population_size", "elite_count", "random_count", "tournament_size", "tournament_mutation_rate",
              "crossover_probability", "log_filtering", "coverage", "min_support", "activity_floor"]
# the GNN chooser's sampling (src/gnn/chooser.GNNChooser), searchable when a space file names them:
#   gnn_tau   temperature of the softmax over the GNN's scores
#   gnn_eps   exploration share: the part of each draw that is uniform over the tree's allowed actions
CHOOSER_SPACE = {
    "gnn_tau": (0.001, 10.0, "float"),
    "gnn_eps": (0.0, 1.0, "float"),
}
# the chooser columns of a settings row (src/utils.CHOOSER_KEYS); a space file's "fixed" part may set them
CHOOSER_COLS = ["chooser", "gnn_model", "gnn_tau", "gnn_eps", "gnn_scope"]
FULL_SPACE = dict(SPACE, **CHOOSER_SPACE)
# ------------------------------------------------------------------------------------------------ runs
def _ignore_interrupt():
    """Workers ignore Ctrl-C: only the main process stops (and saves SMAC's state first)."""
    signal.signal(signal.SIGINT, signal.SIG_IGN)


def run_task(task):
    """One GTM run in a fresh process (bo_common.run_one with this log's folder)."""
    C.limit_threads()
    C.ALL_LOGS[task["log"]] = task["file"]
    return C.run_one(task)


def counts(p, fixed=None):
    """The hyperparameters of the code (counts) from search-space parameters, with the chooser's columns (searched
    ones from p, the others from fixed; none: GTM's random choice)."""
    ps = int(p["population_size"])
    elite = round(p["elite_share"] * ps)
    rand = round(p["random_share"] * (ps - elite))
    out = dict(population_size=ps, elite_count=elite, random_count=rand,
               tournament_size=2 + round(p["tournament_share"] * (ps - 2)),
               tournament_mutation_rate=p["tournament_mutation_rate"],
               crossover_probability=p["crossover_probability"], log_filtering=p["log_filtering"],
               coverage=p["coverage"], min_support=p["min_support"], activity_floor=p["activity_floor"])
    out.update({k: v for k, v in (fixed or {}).items() if k in CHOOSER_COLS})
    out.update({k: p[k] for k in CHOOSER_SPACE if k in p})
    return out


def as_best_parameters(p, fixed=None):
    """Search-space parameters as a row of best_parameters.csv (counts; with the chooser's columns if it has any)."""
    c = counts(p, fixed)
    row = {"population_size": c["population_size"], "elite_count": c["elite_count"],
           "random_count": c["random_count"], "tournament_size": c["tournament_size"],
           "tournament_mutation_rate": round(c["tournament_mutation_rate"], 4),
           "crossover_probability": round(c["crossover_probability"], 4),
           "log_filtering": float(f"{c['log_filtering']:.4g}"), "coverage": round(c["coverage"], 4),
           "min_support": float(f"{c['min_support']:.4g}"), "activity_floor": round(c["activity_floor"], 4)}
    for k in CHOOSER_COLS:
        if k in c:
            row[k] = float(f"{c[k]:.4g}") if k in CHOOSER_SPACE else c[k]
    return row


def param_cols(fixed=None, names=()):
    """The columns of best_parameters_bo.csv: GTM's hyperparameters, then the chooser's (if a study has them)."""
    have = set(fixed or {}) | set(names)
    return PARAM_COLS + [k for k in CHOOSER_COLS if k in have]


def memory_limit_gb():
    for path in ("/sys/fs/cgroup/memory.max", "/sys/fs/cgroup/memory/memory.limit_in_bytes"):
        try:
            with open(path) as fh:
                v = fh.read().strip()
            if v != "max" and int(v) < 1 << 60:
                return int(v) / 1024 ** 3
        except (OSError, ValueError):
            pass
    with open("/proc/meminfo") as fh:
        for line in fh:
            if line.startswith("MemTotal"):
                return int(line.split()[1]) / 1024 ** 2
    return 64.0


class Pool:
    """Runs tasks in fresh processes, as many at a time as --workers and the memory budget allow."""

    def __init__(self, args):
        cores, _ = C.physical_cores()
        self.workers = args.workers or cores
        self.budget = (args.memory_gb or memory_limit_gb()) * args.memory_share
        self.mem_factor = args.mem_factor
        self.pool = ProcessPoolExecutor(max_workers=self.workers, mp_context=mp.get_context("spawn"),
                                        max_tasks_per_child=1, initializer=_ignore_interrupt)
        self.running = {}  # future -> (task, estimated GB)

    def need(self, task):
        return 0.4 + os.path.getsize(os.path.join(task["logs_dir"], task["file"])) / 1024 ** 3 * self.mem_factor

    def has_room(self, task):
        if len(self.running) >= self.workers:
            return False
        return not self.running or sum(g for _, g in self.running.values()) + self.need(task) <= self.budget

    def submit(self, task):
        self.running[self.pool.submit(run_task, task)] = (task, self.need(task))

    def wait_one(self):
        done, _ = wait(list(self.running), return_when=FIRST_COMPLETED)
        out = []
        for fut in done:
            task, _ = self.running.pop(fut)
            try:
                res = fut.result()
            except Exception as e:  # the worker process died (e.g. out of memory)
                res = {"log": task["log"], "seed": task["seed"], "status": "error",
                       "error": f"{type(e).__name__}: {e}"[:300]}
            out.append((task, res))
        return out

    def close(self):
        self.pool.shutdown(wait=True, cancel_futures=True)



# ------------------------------------------------------------------------------------------------ SMAC state
def _state_dir(args):
    return os.path.join(args.out_dir, "smac", str(args.seed))


def _state_ok(folder):
    if not os.path.isdir(folder):
        return False
    for name in ("runhistory.json", "intensifier.json", "optimization.json"):
        try:
            with open(os.path.join(folder, name)) as fh:
                json.load(fh)
        except (OSError, ValueError):
            return False
    return True


def restore_state(args):
    """If SMAC's saved state is broken (stopped while saving), put back the last good copy."""
    state, backup = _state_dir(args), _state_dir(args) + "_backup"
    if os.path.isdir(state) and not _state_ok(state) and _state_ok(backup):
        print("SMAC's saved state was broken; using the last good copy", flush=True)
        for name in os.listdir(backup):
            shutil.copyfile(os.path.join(backup, name), os.path.join(state, name))


def save_state(smac, args):
    """Save SMAC's state without Ctrl-C cutting it off, then keep a copy of it (the last good state)."""
    old = signal.signal(signal.SIGINT, signal.SIG_IGN)
    try:
        smac.optimizer.save()
        state, backup = _state_dir(args), _state_dir(args) + "_backup"
        if _state_ok(state):
            tmp = backup + "_tmp"
            shutil.rmtree(tmp, ignore_errors=True)
            shutil.copytree(state, tmp)
            shutil.rmtree(backup, ignore_errors=True)
            os.replace(tmp, backup)
    finally:
        signal.signal(signal.SIGINT, old)
