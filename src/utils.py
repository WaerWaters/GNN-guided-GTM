from src.RandomTreeGenerator import InductiveNoiseInjectionGenerator
from src.Mutator import TournamentMutator
from src.MutationCount import MutationCount
from src.Objective import Objective
import csv
import os
from typing import Optional

# Weights of the objective function (fitness, precision, simplicity and refined simplicity, as in the GTM paper).
OBJECTIVE_WEIGHTS = {
    "simplicity": 10,
    "refined_simplicity": 10,
    "ftr_fitness": 50,
    "ftr_precision": 30,
}


def build_hyperparameters(population_size: int, elite_count: int, random_count: int, tournament_size: int,
                          tournament_mutation_rate: float, crossover_probability: float, log_filtering: float,
                          coverage: float, min_support: float, activity_floor: float, chooser=None,
                          final_selection: Optional[str] = None, mutation_count=None, step_chooser=None,
                          evaluation: Optional[str] = None) -> dict:
    """
    The keyword arguments of Discovery.genetic_algorithm for one setting of the hyperparameters.

    Each generation starts with elite_count elite trees and random_count random trees (together at most
    population_size; a larger sum is cut back, random trees first), and the tournaments fill the rest of the
    population. tournament_size is the number of trees in a tournament (2 to population_size). log_filtering is
    the initial sampling rate: the share of the log each tree of the first population is discovered from.
    coverage, min_support and activity_floor are the variant filter (Filtering.filter_eventlog_rates).
    chooser picks each mutation (src/gnn/chooser.py; None: GTM's random choice).
    final_selection "full": the run returns the champion that is best on the full log instead of the best tree on the
    filtered log, judged within a fixed budget of 2.5 % of the time limit (src/GeneticAlgorithm.FINAL_BUDGET_SHARE);
    None or "filtered": GTM as it was.
    mutation_count (GNN v3: 2): the mutations of a mutated child, 2, 3, ... in a row (src/MutationCount.py); None,
    empty or 1: one, GTM as it was.
    step_chooser (GNN v3): a second GNN chooser for the second and later mutations of a child (needs a mutation count
    and a GNN chooser); None: the chooser chooses them.
    evaluation "direct": each tree's replay net and simplicity terms built straight from the tree (src/TreeNet.py)
    instead of through pm4py: the same net, faster; "fast": that net replayed by our own replay (src/FastReplay: the
    same scores, 10-30x faster replay); None or "pm4py": GTM as it was.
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
            mutation_count=MutationCount.from_setting(mutation_count),
            step_chooser=step_chooser,
        ),
        "objective": Objective(dict(OBJECTIVE_WEIGHTS), direct=evaluation in ("direct", "fast"),
                               fast=evaluation == "fast"),
        "coverage": coverage,
        "min_support": min_support,
        "activity_floor": activity_floor,
        "final_selection": final_selection if final_selection == "full" else None,
    }


# optional columns of a hyperparameter row that choose the mutation chooser (no columns: GTM's random choice)
CHOOSER_KEYS = ["chooser", "gnn_model", "gnn_tau", "gnn_eps", "gnn_detail_model", "gnn_detail_tau", "gnn_detail_eps",
                "gnn_detail_share"]
# optional column: how the run's final tree is chosen ("filtered": the best on L_f, as GTM was; "full": see
# build_hyperparameters)
FINAL_KEYS = ["final_selection"]
# optional columns (GNN v3): the models of the second and later mutations of a child (a second GNN chooser with the
# chooser's tau, eps, detail tau and eps); empty gnn_step_model: the chooser chooses them; empty gnn_step_detail_model:
# the chooser's detail model
STEP_KEYS = ["gnn_step_model", "gnn_step_detail_model"]
# optional column (GNN v3: 2): the mutations of a mutated child (empty or 1: one, as GTM was; 2, 3: fixed)
MUTATION_KEYS = ["mutation_count"]
# optional column: how a tree is evaluated (empty or pm4py: through pm4py's Petri net, as GTM was; direct: the net
# built straight from the tree, src/TreeNet.py; fast: that net and our replay, src/FastReplay)
EVALUATION_KEYS = ["evaluation"]
# columns of options tried and dropped (their code was removed in the cleanup of 10 Dec 2026; their results stay):
# a row may still carry them with their default value (e.g. the tuned versions' gnn_scope "all"), but not another one
REMOVED_SETTINGS = {"gnn_scope": ("", "all"), "gnn_detail_joint": ("", "0", "0.0", "false", "no"),
                    "local_search": ("", "off"), "mutations": ("", "paper"), "type_choice": ("", "uniform"),
                    "gnn_stuck_after": ("",), "gnn_stuck_model": ("",), "gnn_stuck_detail_model": ("",),
                    "gnn_stuck_count": ("",)}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def check_removed(row: dict):
    """Raises ValueError if the row asks for an option that was removed (REMOVED_SETTINGS)."""
    for key, allowed in REMOVED_SETTINGS.items():
        v = str(row.get(key) or "").strip().lower()
        if v not in allowed:
            raise ValueError(f"{key} = {row.get(key)!r}: this option was removed from the code (10 Dec 2026); its "
                             f"results stay in the result folders")


def chooser_from_row(row: dict):
    """The mutation chooser of a hyperparameter row: chooser = gnn with gnn_model (a weights.npz from GNN/export.py,
    relative to the repository or absolute), gnn_tau and gnn_eps, and for GNN v2b and later gnn_detail_model (a
    detail model's weights.npz, or 'uniform' for the control; empty: today's random details), gnn_detail_tau,
    gnn_detail_eps and gnn_detail_share (src/gnn/chooser.py); control_type or control_uniform (the GNN chooser's
    sampling without the GNN, src/gnn/chooser.ControlChooser); None (GTM's random choice) when there is no chooser
    column or it is empty or 'random'."""
    check_removed(row)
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
    return GNNChooser(path, tau=number("gnn_tau", 0.1), eps=number("gnn_eps", 0.1), detail_model=detail,
                      detail_tau=number("gnn_detail_tau", 0.1), detail_eps=number("gnn_detail_eps", 0.1),
                      detail_share=number("gnn_detail_share", 0.0))


def step_chooser_from_row(row: dict):
    """GNN v3: the chooser of a child's second and later mutations (columns STEP_KEYS), with the row's gnn_tau,
    gnn_eps, gnn_detail_tau and gnn_detail_eps; None when gnn_step_model is empty."""
    path = (row.get("gnn_step_model") or "").strip()
    if not path:
        return None
    if (row.get("chooser") or "").strip().lower() != "gnn":
        raise ValueError("gnn_step_model needs chooser gnn")
    from src.gnn.chooser import GNNChooser

    def resolve(p):
        return p if os.path.isabs(p) or p == "uniform" else os.path.join(ROOT, p)

    def number(key, default):
        v = row.get(key)
        return default if v is None or (isinstance(v, str) and not v.strip()) else float(v)
    detail = (row.get("gnn_step_detail_model") or "").strip() or (row.get("gnn_detail_model") or "").strip() or None
    return GNNChooser(resolve(path), tau=number("gnn_tau", 0.1), eps=number("gnn_eps", 0.1),
                      detail_model=resolve(detail) if detail else None, detail_tau=number("gnn_detail_tau", 0.1),
                      detail_eps=number("gnn_detail_eps", 0.1))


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
                chooser=chooser_from_row(row), final_selection=final_selection_from_row(row),
                mutation_count=(row.get("mutation_count") or "").strip() or None,
                step_chooser=step_chooser_from_row(row), evaluation=evaluation_from_row(row))


def evaluation_from_row(row: dict) -> Optional[str]:
    """The evaluation column: "direct" (src/TreeNet.py), "fast" (that net and src/FastReplay) or None for "pm4py" /
    empty (GTM as it was)."""
    v = (row.get("evaluation") or "").strip().lower()
    if v not in ("", "pm4py", "direct", "fast"):
        raise ValueError(f"evaluation must be pm4py, direct or fast, not {v!r}")
    return v if v in ("direct", "fast") else None


def final_selection_from_row(row: dict) -> Optional[str]:
    """The final_selection column: "full" (the budgeted final choice) or None for "filtered" / empty (GTM as it
    was)."""
    v = (row.get("final_selection") or "").strip().lower()
    if v not in ("", "filtered", "full"):
        raise ValueError(f"final_selection must be filtered or full, not {v!r}")
    return v if v == "full" else None


def load_hyperparameters_from_csv(path: str) -> dict:
    """Reads the hyperparameters (one row) from a CSV file such as best_parameters.csv; other columns are ignored."""
    with open(path, 'r') as file:
        row = next(csv.DictReader(file))
    return build_hyperparameters(**hyperparameters_from_row(row))
