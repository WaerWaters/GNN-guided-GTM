from src.RandomTreeGenerator import InductiveNoiseInjectionGenerator
from src.Mutator import TournamentMutator
from src.Objective import Objective
import csv

# Weights of the objective function (fitness, precision, simplicity and refined simplicity, as in the GTM paper).
OBJECTIVE_WEIGHTS = {
    "simplicity": 10,
    "refined_simplicity": 10,
    "ftr_fitness": 50,
    "ftr_precision": 30,
}


def build_hyperparameters(population_size: int, elite_count: int, random_count: int, tournament_size: int,
                          tournament_mutation_rate: float, crossover_probability: float, log_filtering: float,
                          coverage: float, min_support: float, activity_floor: float) -> dict:
    """
    The keyword arguments of Discovery.genetic_algorithm for one setting of the hyperparameters.

    Each generation starts with elite_count elite trees and random_count random trees (together at most
    population_size; a larger sum is cut back, random trees first), and the tournaments fill the rest of the
    population. tournament_size is the number of trees in a tournament (2 to population_size). log_filtering is
    the initial sampling rate: the share of the log each tree of the first population is discovered from.
    coverage, min_support and activity_floor are the variant filter (Filtering.filter_eventlog_rates).
    """
    population_size = int(population_size)
    elite_count = max(0, min(int(elite_count), population_size))
    random_count = max(0, min(int(random_count), population_size - elite_count))
    tournament_size = max(2, min(int(tournament_size), population_size))
    return {
        "population_size": population_size,
        "generator": InductiveNoiseInjectionGenerator(log_filtering),
        "mutator": TournamentMutator(
            elite_count=elite_count,
            random_count=random_count,
            tournament_size=tournament_size,
            tournament_mutation_rate=tournament_mutation_rate,
            crossover_probability=crossover_probability,
        ),
        "objective": Objective(dict(OBJECTIVE_WEIGHTS)),
        "coverage": coverage,
        "min_support": min_support,
        "activity_floor": activity_floor,
    }


def hyperparameters_from_row(row: dict) -> dict:
    """The arguments of build_hyperparameters from a row of a CSV file such as best_parameters.csv (other columns
    are ignored)."""
    missing = [k for k in ("population_size", "elite_count", "random_count", "tournament_size",
                           "tournament_mutation_rate", "crossover_probability", "log_filtering", "coverage",
                           "min_support", "activity_floor") if row.get(k) in (None, "")]
    if missing:
        raise ValueError(f"the hyperparameters miss {missing} (files of the versions before 24 Nov 2026 have rates "
                         f"instead of counts and are no longer read)")
    return dict(population_size=int(float(row['population_size'])), elite_count=int(float(row['elite_count'])),
                random_count=int(float(row['random_count'])), tournament_size=int(float(row['tournament_size'])),
                tournament_mutation_rate=float(row['tournament_mutation_rate']),
                crossover_probability=float(row['crossover_probability']),
                log_filtering=float(row['log_filtering']), coverage=float(row['coverage']),
                min_support=float(row['min_support']), activity_floor=float(row['activity_floor']))


def load_hyperparameters_from_csv(path: str) -> dict:
    """Reads the hyperparameters (one row) from a CSV file such as best_parameters.csv; other columns are ignored."""
    with open(path, 'r') as file:
        row = next(csv.DictReader(file))
    return build_hyperparameters(**hyperparameters_from_row(row))
