from src.RandomTreeGenerator import InductiveNoiseInjectionGenerator
from src.Mutator import TournamentMutator
from src.Objective import Objective
import csv
import os

# Weights of the objective function (fitness, precision, simplicity and refined simplicity, as in the GTM paper).
OBJECTIVE_WEIGHTS = {
    "simplicity": 10,
    "refined_simplicity": 10,
    "ftr_fitness": 50,
    "ftr_precision": 30,
}


def build_hyperparameters(population_size: int, elite_count: int, random_count: int, tournament_size: int,
                          tournament_mutation_rate: float, crossover_probability: float, log_filtering: float,
                          coverage: float, min_support: float, activity_floor: float, chooser=None) -> dict:
    """
    The keyword arguments of Discovery.genetic_algorithm for one setting of the hyperparameters.

    Each generation starts with elite_count elite trees and random_count random trees (together at most
    population_size; a larger sum is cut back, random trees first), and the tournaments fill the rest of the
    population. tournament_size is the number of trees in a tournament (2 to population_size). log_filtering is
    the initial sampling rate: the share of the log each tree of the first population is discovered from.
    coverage, min_support and activity_floor are the variant filter (Filtering.filter_eventlog_rates).
    chooser picks each mutation (src/gnn/chooser.py; None: GTM's random choice).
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
            chooser=chooser,
        ),
        "objective": Objective(dict(OBJECTIVE_WEIGHTS)),
        "coverage": coverage,
        "min_support": min_support,
        "activity_floor": activity_floor,
    }


# optional columns of a hyperparameter row that choose the mutation chooser (no columns: GTM's random choice)
CHOOSER_KEYS = ["chooser", "gnn_model", "gnn_tau", "gnn_eps", "gnn_scope", "gnn_detail_model", "gnn_detail_tau",
                "gnn_detail_eps", "gnn_detail_share"]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def chooser_from_row(row: dict):
    """The mutation chooser of a hyperparameter row: chooser = gnn with gnn_model (a weights.npz from GNN/export.py,
    relative to the repository or absolute), gnn_tau, gnn_eps and gnn_scope (all or best_parent), and for GNN v2b
    gnn_detail_model (a detail model's weights.npz, or 'uniform' for the control; empty: today's random details),
    gnn_detail_tau, gnn_detail_eps and gnn_detail_share (src/gnn/chooser.py); control_type or control_uniform (the GNN chooser's sampling without the GNN,
    src/gnn/chooser.ControlChooser); None (GTM's random choice) when there is no chooser column or it is empty or
    'random'."""
    kind = (row.get("chooser") or "random").strip().lower()
    if kind == "random":
        return None
    if kind in ("control_type", "control_uniform"):   # the GNN chooser's sampling without the GNN (a control)
        from src.gnn.chooser import ControlChooser
        return ControlChooser(weighting=kind.split("_", 1)[1])
    if kind != "gnn":
        raise ValueError(f"unknown chooser {kind!r} (random, gnn, control_type or control_uniform)")
    from src.gnn.chooser import GNNChooser
    path = row.get("gnn_model") or ""
    if not path:
        raise ValueError("chooser gnn needs gnn_model (a weights.npz)")
    if not os.path.isabs(path):
        path = os.path.join(ROOT, path)
    def number(key, default):   # an empty column gives the default; 0 stays 0 (eps 0 = no uniform share)
        v = row.get(key)
        return default if v is None or (isinstance(v, str) and not v.strip()) else float(v)
    detail = (row.get("gnn_detail_model") or "").strip() or None
    if detail is not None and detail != "uniform" and not os.path.isabs(detail):
        detail = os.path.join(ROOT, detail)
    return GNNChooser(path, tau=number("gnn_tau", 0.1), eps=number("gnn_eps", 0.1),
                      scope=(row.get("gnn_scope") or "all").strip(), detail_model=detail,
                      detail_tau=number("gnn_detail_tau", 0.1), detail_eps=number("gnn_detail_eps", 0.1),
                      detail_share=number("gnn_detail_share", 0.0))


def hyperparameters_from_row(row: dict) -> dict:
    """The arguments of build_hyperparameters from a row of a CSV file such as best_parameters.csv (other columns
    are ignored; the chooser columns CHOOSER_KEYS are optional)."""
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
                min_support=float(row['min_support']), activity_floor=float(row['activity_floor']),
                chooser=chooser_from_row(row))


def load_hyperparameters_from_csv(path: str) -> dict:
    """Reads the hyperparameters (one row) from a CSV file such as best_parameters.csv; other columns are ignored."""
    with open(path, 'r') as file:
        row = next(csv.DictReader(file))
    return build_hyperparameters(**hyperparameters_from_row(row))
