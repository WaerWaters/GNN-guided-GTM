from src.Objective import Objective
from src.RandomTreeGenerator import InductiveNoiseInjectionGenerator
from src.ProcessTree import ProcessTree
from src.EventLog import EventLog
from src.Mutator import TournamentMutator
from src.Population import Population
from src.Monitor import Monitor
from src.Filtering import Filtering
import itertools
import sys
import threading
import time
from typing import Optional

# Process trees can grow very deep (no size limit; e.g. depth ~400 after ~500 generations on RTF), and the tree
# functions call themselves once per level (validity check, canonical form, conversions). So a run is done in a
# thread with a large stack and a high recursion limit: deep trees then do not stop the run with a RecursionError,
# and the run makes exactly the same choices as otherwise.
RUN_STACK_BYTES = 512 * 1024 * 1024
RUN_RECURSION_LIMIT = 200_000

# The final choice on the full log (idea A). GTM selects on the filtered log L_f, and a tree that is better on L_f can
# be worse on the full log L (L_f keeps each variant once and only the frequent ones). So the run's champions (every
# tree that became the best on L_f, oldest first) are judged on L at the end, and the best one there is returned.
# Judged: the champions at these positions counted back from the last one, and the first one (about ten of the 40-50
# champions of a 60 s run; on the validation runs this gave ~90 % of what judging all of them gives).
#
# final_selection "full" (since 5 Dec 2026): a fixed time budget, FINAL_BUDGET_SHARE of the time limit (1.5 s of 60 s).
# The search stops that much before the time limit; nothing is judged or estimated during the run. At the end the full
# log is set up for the judging and the candidates are judged in the order of final_candidates (the newest first) while
# the budget lasts (a judgement that has started is finished); if the setup alone took more than FINAL_SETUP_SHARE of
# the budget (the largest logs, where one judgement takes seconds), nothing is judged and the run returns the best tree
# on L_f, as GTM. On the benchmark logs the first version (below) took 7 s after the first generation and kept 12 s
# free on 2017 and 2019, where it gained nothing; elsewhere its check took 0.01-1.3 s.
FINAL_POSITIONS = (0, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89)
FINAL_BUDGET_SHARE = 0.025
FINAL_SETUP_SHARE = 0.5


def final_candidates(n):
    """The champions (indexes 0 .. n-1, oldest first) judged at the end of a run with n champions, in the order they
    are judged: the newest, then further back (FINAL_POSITIONS), then the first."""
    out = [n - 1 - p for p in FINAL_POSITIONS if p < n]
    if n and 0 not in out:
        out.append(0)
    return out


def judged_within(order, setup_seconds, seconds, budget):
    """The candidates the budgeted final check (final_selection "full") judges, given the setup's seconds and each
    candidate's judgement seconds (seconds[i]): the rule of GeneticAlgorithm._final_choice_budget, for the convergence
    test's points. budget None: all."""
    if budget is not None and setup_seconds > FINAL_SETUP_SHARE * budget:
        return []
    out, elapsed = [], setup_seconds
    for k, i in enumerate(order):
        if k > 0 and budget is not None and elapsed >= budget:
            break
        out.append(i)
        elapsed += seconds[i]
    return out


def call_with_big_stack(fn, *args, **kwargs):
    """fn(*args, **kwargs) in a thread with a stack of RUN_STACK_BYTES and a recursion limit of at least
    RUN_RECURSION_LIMIT; returns its result or raises its exception. Calls from inside such a thread run directly."""
    if threading.current_thread().name == "GTM big stack":
        return fn(*args, **kwargs)
    out = {}

    def target():
        try:
            out["result"] = fn(*args, **kwargs)
        except BaseException as e:  # re-raised in the calling thread
            out["error"] = e

    old_limit = sys.getrecursionlimit()
    old_stack = threading.stack_size()
    try:
        sys.setrecursionlimit(max(old_limit, RUN_RECURSION_LIMIT))
        threading.stack_size(RUN_STACK_BYTES)
        worker = threading.Thread(target=target, name="GTM big stack", daemon=True)  # ends with the program
        worker.start()
    finally:
        threading.stack_size(old_stack)
    worker.join()
    sys.setrecursionlimit(old_limit)
    if "error" in out:
        raise out["error"]
    return out["result"]


class GeneticAlgorithm:
    def __init__(self):
        self.stagnation_counter = 0
        self.start_time = None
        self.best_tree = None
        self.monitor = Monitor()
        self.filtered_eventlog = None
        self.champions = []        # every tree that became the best on L_f, oldest first
        self.final_choice = None   # the final choice on the full log (final_selection "full"): what was judged
        self.final_reserve = None  # the seconds kept free for it at the end of the time limit
        self.capped = False        # the search was stopped by max_seconds (a run without a time limit; see _run)

    def _check_stopping_criteria(self, generation: int, population: Population, stagnation_limit: Optional[int],
                                 time_limit: Optional[float]) -> bool:
        # Update the best tree
        epsilon = 0.05
        best_tree_b_update = self.best_tree.get_fitness() if self.best_tree is not None else None
        self._update_best_tree(population)

        # Criterion 1: No improvement for `stagnation_limit` generations
        if best_tree_b_update is not None:
            if self.best_tree.get_fitness() > best_tree_b_update + epsilon:
                self.stagnation_counter = 0  # Reset stagnation counter
            else:
                self.stagnation_counter += 1
            if stagnation_limit is not None and self.stagnation_counter >= stagnation_limit:
                print(f"Stagnation limit reached in generation {generation}")
                return True

        # Criterion 2: Time limit reached
        if time_limit is not None:
            if time.time() - self.start_time >= time_limit:
                print(f"Time limit reached in generation {generation}")
                return True

        return False

    def _update_best_tree(self, population: Population):
        if not population.get_population():  # a generation cut off by the time limit before any tree
            return
        best_tree = population.get_best_tree()
        try:
            if self.best_tree is None or best_tree.get_fitness() > self.best_tree.get_fitness():
                self.best_tree = best_tree
                self.champions.append(best_tree)
        except Exception as e:
            print(f"Exception raised in _update_best_tree: {e}")

    def run(self,
            eventlog: EventLog,
            population_size: int,
            mutator: TournamentMutator,
            generator: InductiveNoiseInjectionGenerator,
            objective: Objective,
            coverage: float,
            min_support: float,
            activity_floor: float,
            stagnation_limit: Optional[int],
            time_limit: Optional[float],
            final_selection: Optional[str] = None,
            max_seconds: Optional[float] = None,
        ) -> ProcessTree:
        """Our version of GTM (see _run); done in a thread with a large stack (see RUN_STACK_BYTES)."""
        args = dict(eventlog=eventlog, population_size=population_size, mutator=mutator, generator=generator,
                    objective=objective, coverage=coverage, min_support=min_support, activity_floor=activity_floor,
                    stagnation_limit=stagnation_limit, time_limit=time_limit, final_selection=final_selection,
                    max_seconds=max_seconds)
        return call_with_big_stack(self._run, **args)

    def _run(self,
            eventlog: EventLog,
            population_size: int,
            mutator: TournamentMutator,
            generator: InductiveNoiseInjectionGenerator,
            objective: Objective,
            coverage: float,
            min_support: float,
            activity_floor: float,
            stagnation_limit: Optional[int],
            time_limit: Optional[float],
            final_selection: Optional[str] = None,
            max_seconds: Optional[float] = None,
        ) -> ProcessTree:
        """Our version of GTM (the thesis' pseudo code). The event log is filtered with the rate rule
        (Filtering.filter_eventlog_rates: `coverage`, `min_support`, `activity_floor`); the first population is
        made by `generator`; then each generation is evaluated on the filtered log and the next one is made by
        `mutator`, until the best tree has not improved for `stagnation_limit` generations or `time_limit` seconds
        have passed (at least one of the two should be set). Returns the best tree found on the filtered log, or
        with final_selection "full" the champion that is best on the full log (see FINAL_POSITIONS; the run stops
        that much earlier, so the choice fits in the time limit; self.final_choice says what was judged).
        The filtered log is kept in self.filtered_eventlog and every generation in self.monitor.
        max_seconds: a safety stop for a run without a time limit (the tests' whole runs): the search ends after that
        many seconds (a generation that cannot be filled ends then too) and self.capped is set; the final choice keeps
        the rule of a run without a time limit. A run that ends before it is the same as without it."""
        if final_selection not in (None, "", "filtered", "full"):
            raise ValueError(f"final_selection must be 'filtered' or 'full', not {final_selection!r}")
        full = final_selection == "full"
        # Start the timer
        self.start_time = time.time()

        # Filter the log
        filtered_eventlog = Filtering.filter_eventlog_rates(eventlog, coverage, min_support, activity_floor)
        self.filtered_eventlog = filtered_eventlog

        objective.set_event_log(filtered_eventlog)
        mutator.set_event_log(filtered_eventlog)

        # The first population: population_size inductive-miner trees from samples of the filtered log
        # (TournamentMutator.first_population; repeated trees kept, each evaluated once)
        population = mutator.first_population(generator, filtered_eventlog, population_size)

        limit = time_limit   # the time limit minus what the final choice needs
        if full and time_limit is not None:   # the budget of the final choice, kept free from the start
            self.final_reserve = FINAL_BUDGET_SHARE * time_limit
            limit = time_limit - self.final_reserve
        cap = self.start_time + max_seconds if max_seconds else None
        for generation in itertools.count():
            # Evaluate the fitness of each tree
            objective.evaluate_population(population, self.start_time, limit)

            # Observe the population
            self.monitor.observe(generation, population)

            # check stopping criteria
            if self._check_stopping_criteria(generation, population, stagnation_limit, limit):
                break
            if cap is not None and time.time() >= cap:
                self.capped = True
                break

            # Generate a new population (stopped at the time limit if it cannot be filled before)
            deadline = self.start_time + limit if limit is not None else None
            if cap is not None:
                deadline = cap if deadline is None else min(deadline, cap)
            population = mutator.generate_new_population(population, population_size, deadline)

        if full and self.champions:
            return self._final_choice_budget(objective, eventlog, time_limit)
        return self.best_tree

    # ------------------------------------------------------------------ the final choice on the full log
    @staticmethod
    def _full_log_objective(objective, eventlog, lean=False):
        """GTM's objective (the run's weights) on the full log; pm4py's log only if a weight needs it. lean: the
        replay's log built from the activity sequences only (Objective.set_event_log; the same scores, ~2x faster)."""
        weights = dict(objective.metric_weights)
        judge = Objective(weights, direct=getattr(objective, "direct", False), fast=getattr(objective, "fast", False))
        needs_pm4py = any(m not in ("simplicity", "refined_simplicity") and not m.startswith("ftr_") for m in weights)
        judge.set_event_log(eventlog, pm4py=needs_pm4py, lean=lean)
        return judge

    @staticmethod
    def _judge(judge, tree):
        try:
            return judge.fitness(tree)
        except Exception:   # a tree the replay cannot handle is not chosen
            return None

    def _final_choice_budget(self, objective, eventlog, time_limit):
        """final_selection "full": the champion that is best on the full log among the final_candidates judged within
        the budget (FINAL_BUDGET_SHARE of time_limit, the setup included; see judged_within); ties go to the newer
        champion; nothing judged (the setup took more than FINAL_SETUP_SHARE of the budget): the best tree on L_f."""
        t0 = time.time()
        budget = None if time_limit is None else FINAL_BUDGET_SHARE * time_limit
        judge = self._full_log_objective(objective, eventlog, lean=True)
        setup = time.time() - t0
        n = len(self.champions)
        order = final_candidates(n)
        judged = {}
        skipped = budget is not None and setup > FINAL_SETUP_SHARE * budget
        if not skipped:
            for k, i in enumerate(order):
                if k > 0 and budget is not None and time.time() - t0 >= budget:
                    break
                judged[i] = self._judge(judge, self.champions[i])
        scored = [i for i in order if judged.get(i) is not None]
        if not scored:
            self.final_choice = {"champions": n, "judged": 0, "position": 0, "gain": "",
                                 "seconds": round(time.time() - t0, 3), "index": n - 1, "setup": round(setup, 3),
                                 "skipped": skipped}
            return self.best_tree
        best = max(scored, key=lambda i: (judged[i], i))
        newest = judged.get(n - 1)
        self.final_choice = {"champions": n, "judged": len(scored), "position": n - 1 - best,
                             "gain": round(judged[best] - newest, 4) if newest is not None else "",
                             "seconds": round(time.time() - t0, 3), "index": best, "setup": round(setup, 3),
                             "skipped": False}
        return self.champions[best]
