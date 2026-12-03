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
    stagnation_limit: Optional[int] = 50,
    parameters_path: str = DEFAULT_PARAMETERS,
    gnn: Optional[str] = None,
    gnn_tau: float = 0.1,
    gnn_eps: float = 0.1,
    gnn_scope: str = "all",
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
        hyperparameters['stagnation_limit'] = stagnation_limit
        if gnn:   # the GNN chooses the mutations (src/gnn/chooser.py); its model is loaded inside the run's time
            from src.gnn.chooser import GNNChooser
            hyperparameters['mutator'].chooser = GNNChooser(gnn, tau=gnn_tau, eps=gnn_eps, scope=gnn_scope)
            print(f"Mutations chosen by the GNN {gnn} (tau {gnn_tau}, eps {gnn_eps}, scope {gnn_scope})")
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
    parser.add_argument("--stagnation_limit", type=int, default=50,
                        help="Stop after this many generations without improvement (default 50)")
    parser.add_argument("--parameters", default=DEFAULT_PARAMETERS,
                        help="CSV file with the hyperparameters (default: best_parameters.csv)")
    parser.add_argument("--gnn", default=None,
                        help="a GNN's weights (GNN/models/<name>/weights.npz) to choose the mutations (default: off, "
                             "GTM's random choice)")
    parser.add_argument("--gnn_tau", type=float, default=0.1, help="the GNN chooser's temperature (default 0.1)")
    parser.add_argument("--gnn_eps", type=float, default=0.1, help="its share of uniform choices (default 0.1)")
    parser.add_argument("--gnn_scope", choices=["all", "best_parent"], default="all",
                        help="all mutations, or only those of a tournament's best parent (default all)")

    args = parser.parse_args()

    main(
        args.log_path,
        args.output_path,
        args.time_limit,
        args.stagnation_limit,
        args.parameters,
        args.gnn,
        args.gnn_tau,
        args.gnn_eps,
        args.gnn_scope,
    )
