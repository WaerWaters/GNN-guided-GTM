# GTM.py

import argparse
import os
from typing import Optional

from src.FileLoader import FileLoader
from src.Discovery import Discovery
from src.utils import load_hyperparameters_from_csv

# best_parameters.csv next to this file (so GTM.py can be run from any folder)
DEFAULT_PARAMETERS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "best_parameters.csv")


def main(
    log_path: str,
    output_path: str,
    time_limit: Optional[float] = 60,
    stagnation_limit: Optional[int] = None,
    parameters_path: str = DEFAULT_PARAMETERS,
    gnn: Optional[str] = None,
    gnn_tau: float = 0.1,
    gnn_eps: float = 0.1,
    gnn_details: Optional[str] = None,
    gnn_detail_tau: float = 0.1,
    gnn_detail_eps: float = 0.1,
    final_selection: str = "filtered",
    mutation_count: str = "1",
    gnn_step: Optional[str] = None,
    gnn_step_details: Optional[str] = None,
    evaluation: Optional[str] = None,
):
    print(f"Loading log from: {log_path}")
    # Load the event log
    try:
        el = FileLoader.load_eventlog(log_path)
        print("Event log loaded successfully.")
    except Exception as e:
        raise RuntimeError(f"Failed to load event log: {e}")

    # Load hyperparameters
    try:
        hyperparameters = load_hyperparameters_from_csv(parameters_path)
        hyperparameters['time_limit'] = time_limit
        if stagnation_limit is None:   # a tuned parameters file has its own (tests/smac/tune_budget.py)
            import csv
            with open(parameters_path, newline="") as fh:
                column = (next(csv.DictReader(fh)).get("stagnation_limit") or "").strip()
            stagnation_limit = int(float(column)) if column else 50
        hyperparameters['stagnation_limit'] = stagnation_limit
        if evaluation:   # how a tree is evaluated: pm4py (as GTM was), direct (src/TreeNet.py; the same net, faster)
            from src.Objective import Objective   # or fast (that net and our own replay, src/FastReplay)
            from src.utils import OBJECTIVE_WEIGHTS
            hyperparameters['objective'] = Objective(dict(OBJECTIVE_WEIGHTS), direct=evaluation in ("direct", "fast"),
                                                     fast=evaluation == "fast")
            print(f"Evaluation: {evaluation}")
        if final_selection == "full":   # return the champion best on the full log (GeneticAlgorithm)
            hyperparameters['final_selection'] = final_selection
            print("The final tree: the run's champion that is best on the full log")
        if str(mutation_count) not in ("", "1"):   # GNN v3: k mutations in a row per mutated child
            from src.MutationCount import MutationCount
            hyperparameters['mutator'].mutation_count = MutationCount.from_setting(mutation_count)
            print(f"Mutations per mutated child: {mutation_count}")
        if gnn_details and not gnn:
            raise ValueError("--gnn_details needs --gnn (the action model)")
        if gnn:   # the GNN chooses the mutations (src/gnn/chooser.py); its model is loaded inside the run's time
            from src.gnn.chooser import GNNChooser
            hyperparameters['mutator'].chooser = GNNChooser(gnn, tau=gnn_tau, eps=gnn_eps, detail_model=gnn_details,
                                                            detail_tau=gnn_detail_tau, detail_eps=gnn_detail_eps)
            print(f"Mutations chosen by the GNN {gnn} (tau {gnn_tau}, eps {gnn_eps})")
            if gnn_details:
                print(f"Details of moves and removals chosen by {gnn_details} (tau {gnn_detail_tau}, "
                      f"eps {gnn_detail_eps})")
        if gnn_step:   # GNN v3: other models choose a child's second and later mutations
            if not gnn or str(mutation_count) in ("", "1"):
                raise ValueError("--gnn_step needs --gnn and a --mutation_count above 1")
            from src.gnn.chooser import GNNChooser
            step = GNNChooser(gnn_step, tau=gnn_tau, eps=gnn_eps,
                              detail_model=gnn_step_details or gnn_details, detail_tau=gnn_detail_tau,
                              detail_eps=gnn_detail_eps)
            hyperparameters['mutator'].step_chooser = step
            print(f"Second and later mutations of a child chosen by {gnn_step}"
                  + (f" and {gnn_step_details or gnn_details}" if (gnn_step_details or gnn_details) else ""))
    except Exception as e:
        raise RuntimeError(f"Failed to load hyperparameters: {e}")

    # Run discovery algorithm
    try:
        print("Starting process discovery...")
        pn, pt = Discovery.genetic_algorithm(el, **hyperparameters)
        print("Process discovery completed successfully.")
    except Exception as e:
        raise RuntimeError(f"Failed to discover process model: {e}")

    # Save the discovered model
    try:
        print("Saving the discovered model...")
        if output_path.endswith('.pnml'):
            pn.to_pnml(output_path)
        elif output_path.endswith('.pdf'):
            pn.visualize(output_path.removesuffix('.pdf'))
        else:
            raise ValueError("Output path must end with .pnml or .pdf")
    except Exception as e:
        raise RuntimeError(f"Failed to save the model: {e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="GTM Process Discovery CLI")
    parser.add_argument("--log_path", required=True, help="Path to the input event log (.xes)")
    parser.add_argument("--output_path", required=True, help="Path to save the output either as .pnml or .pdf")
    parser.add_argument("--time_limit", type=float, default=60,
                        help="Stop after this many seconds (default 60)")
    parser.add_argument("--stagnation_limit", type=int, default=None,
                        help="Stop after this many generations without improvement (default: the parameters file's "
                             "stagnation_limit column, else 50)")
    parser.add_argument("--parameters", default=DEFAULT_PARAMETERS,
                        help="CSV file with the hyperparameters (default: best_parameters.csv)")
    parser.add_argument("--gnn", default=None,
                        help="a GNN's weights (GNN/models/<name>/weights.npz) to choose the mutations (default: off, "
                             "GTM's random choice)")
    parser.add_argument("--gnn_tau", type=float, default=0.1, help="the GNN chooser's temperature (default 0.1)")
    parser.add_argument("--gnn_eps", type=float, default=0.1, help="its share of uniform choices (default 0.1)")
    parser.add_argument("--gnn_details", default=None,
                        help="a detail model's weights (GNN/models/<name>/weights.npz) to choose where a move or a "
                             "removal lands and in which shape (default: off, GTM's random details; needs --gnn)")
    parser.add_argument("--gnn_detail_tau", type=float, default=0.1, help="the detail choice's temperature (0.1)")
    parser.add_argument("--gnn_detail_eps", type=float, default=0.1,
                        help="its share of uniform choices (default 0.1)")
    parser.add_argument("--final_selection", choices=["filtered", "full"], default="filtered",
                        help="the final tree: the best on the filtered log (default, as GTM was) or the run's champion "
                             "that is best on the full log (judged within 2.5 %% of the time limit)")
    parser.add_argument("--mutation_count", default="1",
                        help="mutations per mutated child: 1 (default, as GTM), 2 (GNN v3), 3, ...")
    parser.add_argument("--gnn_step", default=None,
                        help="an action model for a child's second and later mutations (GNN v3; needs --gnn and a "
                             "--mutation_count above 1)")
    parser.add_argument("--gnn_step_details", default=None,
                        help="its detail model (default: --gnn_details)")
    parser.add_argument("--evaluation", choices=["pm4py", "direct", "fast"], default=None,
                        help="how a tree is evaluated: pm4py (its Petri net through pm4py, as GTM was), direct (the "
                             "same net built straight from the tree, src/TreeNet.py; faster) or fast (that net replayed "
                             "by our own replay, src/FastReplay; the same scores, faster still); default: the "
                             "parameters file's evaluation column, else pm4py")

    args = parser.parse_args()
    if args.gnn_details and not args.gnn:
        parser.error("--gnn_details needs --gnn (the action model)")

    main(
        args.log_path,
        args.output_path,
        args.time_limit,
        args.stagnation_limit,
        args.parameters,
        args.gnn,
        args.gnn_tau,
        args.gnn_eps,
        args.gnn_details,
        args.gnn_detail_tau,
        args.gnn_detail_eps,
        args.final_selection,
        args.mutation_count,
        args.gnn_step,
        args.gnn_step_details,
        args.evaluation,
    )
