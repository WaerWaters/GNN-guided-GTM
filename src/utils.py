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


def build_hyperparameters(population_size: int, elite_rate: float, random_creation_rate: float, tournament_rate: float,
                          tournament_size: float, tournament_mutation_rate: float, crossover_probability: float,
                          log_filtering: float, coverage: float, min_support: float, activity_floor: float) -> dict:
    """
    The keyword arguments of Discovery.genetic_algorithm for one setting of the hyperparameters.

    elite_rate, random_creation_rate and tournament_rate are scaled to sum to 1 (as the Bayesian optimization
    samples them); each generation then starts with int(elite_rate * population_size) elite trees and
    int(random_creation_rate * population_size) random trees, and the tournaments fill the rest of the population.
    tournament_size is a share of population_size; log_filtering is the share of the traces each tree of the first
    population is discovered from.
    """
    total = random_creation_rate + elite_rate + tournament_rate
    if total <= 0:  # all three 0: equal shares
        random_creation_rate = elite_rate = tournament_rate = 1.0
        total = 3.0
    return {
        "population_size": population_size,
        "generator": InductiveNoiseInjectionGenerator(log_filtering),
        "mutator": TournamentMutator(
            random_creation_rate=random_creation_rate / total,
            elite_rate=elite_rate / total,
            tournament_size=tournament_size,
            tournament_mutation_rate=tournament_mutation_rate,
            crossover_probability=crossover_probability,
        ),
        "objective": Objective(dict(OBJECTIVE_WEIGHTS)),
        "coverage": coverage,
        "min_support": min_support,
        "activity_floor": activity_floor,
    }


def load_hyperparameters_from_csv(path: str) -> dict:
    """Reads the hyperparameters (one row) from a CSV file such as best_parameters.csv; other columns are ignored."""
    with open(path, 'r') as file:
        row = next(csv.DictReader(file))
    return build_hyperparameters(
        population_size=int(row['population_size']),
        elite_rate=float(row['elite_rate']),
        random_creation_rate=float(row['random_creation_rate']),
        tournament_rate=float(row['tournament_rate']),
        tournament_size=float(row['tournament_size']),
        tournament_mutation_rate=float(row['tournament_mutation_rate']),
        crossover_probability=float(row['crossover_probability']),
        log_filtering=float(row['log_filtering']),
        coverage=float(row['coverage']),
        min_support=float(row['min_support']),
        activity_floor=float(row['activity_floor']),
    )
