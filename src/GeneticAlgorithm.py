from src.Objective import Objective
from src.RandomTreeGenerator import InductiveNoiseInjectionGenerator
from src.ProcessTree import ProcessTree
from src.EventLog import EventLog
from src.Mutator import TournamentMutator
from src.Population import Population
from src.Monitor import Monitor
from src.Filtering import Filtering
import itertools
import time
from typing import Optional


class GeneticAlgorithm:
    def __init__(self):
        self.stagnation_counter = 0
        self.start_time = None
        self.best_tree = None
        self.monitor = Monitor()
        self.filtered_eventlog = None

    def _check_stopping_criteria(self, generation: int, population: Population, stagnation_limit: Optional[int],
                                 time_limit: Optional[float]) -> bool:
        # Update the best tree
        epsilon = 0.05
        best_tree_b_update = self.best_tree.get_fitness() if self.best_tree is not None else None
        self._update_best_tree(population)

        # Criterion 1: No improvement for `stagnation_limit` generations
        if stagnation_limit is not None and best_tree_b_update is not None:
            if self.best_tree.get_fitness() > best_tree_b_update + epsilon:
                self.stagnation_counter = 0  # Reset stagnation counter
            else:
                self.stagnation_counter += 1
                if self.stagnation_counter >= stagnation_limit:
                    print(f"Stagnation limit reached in generation {generation}")
                    return True

        # Criterion 2: Time limit reached
        if time_limit is not None:
            if time.time() - self.start_time >= time_limit:
                print(f"Time limit reached in generation {generation}")
                return True

        return False

    def _update_best_tree(self, population: Population):
        best_tree = population.get_best_tree()
        try:
            if self.best_tree is None or best_tree.get_fitness() > self.best_tree.get_fitness():
                self.best_tree = best_tree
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
        ) -> ProcessTree:
        """Our version of GTM (the thesis' pseudo code). The event log is filtered with the rate rule
        (Filtering.filter_eventlog_rates: `coverage`, `min_support`, `activity_floor`); the first population is
        made by `generator`; then each generation is evaluated on the filtered log and the next one is made by
        `mutator`, until the best tree has not improved for `stagnation_limit` generations or `time_limit` seconds
        have passed (at least one of the two should be set). Returns the best tree found.
        The filtered log is kept in self.filtered_eventlog and every generation in self.monitor."""
        # Start the timer
        self.start_time = time.time()

        # Filter the log
        filtered_eventlog = Filtering.filter_eventlog_rates(eventlog, coverage, min_support, activity_floor)
        self.filtered_eventlog = filtered_eventlog

        objective.set_event_log(filtered_eventlog)
        mutator.set_event_log(filtered_eventlog)

        # Generate initial population
        population = generator.generate_population(filtered_eventlog, n=population_size)

        for generation in itertools.count():
            # Evaluate the fitness of each tree
            objective.evaluate_population(population, self.start_time, time_limit)

            # Observe the population
            self.monitor.observe(generation, population)

            # check stopping criteria
            if self._check_stopping_criteria(generation, population, stagnation_limit, time_limit):
                break

            # Generate a new population
            population = mutator.generate_new_population(population)

        return self.best_tree
