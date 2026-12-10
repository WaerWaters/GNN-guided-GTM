# The GTM paper's published code

`gtm_original/` is the `src/` folder of the GTM paper's repository (J. B. Axelsen, F. H. Kowalski, R. Nygård,
J. Srba: *GTM: An Enhanced Genetic Algorithm for Process Discovery*; https://github.com/jaxels20/genetic-tree-miner,
commit 7ded0ea of 11 Jun 2025, "bug fix"; MIT license, `LICENSE`), so it runs next to our version. Its hyperparameters
are the repository's `best_parameters.csv` (`best_parameters_paper.csv` here).

Only the imports were changed:
- `from src.X` → `from gtm_original.X` (a package name of its own, so it and our `src` can be loaded in one process);
- `import src.FastTokenBasedReplay as FastTokenBasedReplay` → `import FastTokenBasedReplay`: the installed package
  built from `src/FastTokenBasedReplay` (the same C++ code; the original builds it inside its source tree). The C++
  sources themselves are not copied.

Everything else is unchanged, including the two validity problems our version fixed (F1: `is_valid` counts operator
children as taus; F2: `is_valid` rejects every subtree with more than 20 nodes), so this is the algorithm the paper
evaluated. Checked on 3 Dec 2026: with the same seeds the copy and the original repository (run as published) give the
same final trees, objectives and generation counts (2013-op and 2013-cp, seeds 0 and 1).

`original.py` runs it for the test scripts (`tests/validation/run_validation.py`, `tests/convergence/run_convergence.py`):
a version whose `best_parameters_bo.csv` has `algorithm = original` (e.g. `GNN/versions/original`) runs the original's
`GeneticAlgorithm.run` (its filter, first population, generations, stopping rule and objective) on the same event log,
and its final tree is converted to ours and scored like every other version (our objective on the full log, pm4py
metrics). With our chooser columns (as in `GNN/versions/original_gnn_v3`), `GNNTournamentMutator` lets the GNN choose each
mutation: per generation the original's tournaments and crossovers, then one GNN call for the children to be mutated
(each with the original's probability), then the original's mutation code applied to the chosen node. The run is done
in a thread with a big stack (as ours), which changes nothing else.

GNN v3's parts run the same way (`GNN/versions/original_gnn_v3`): a move or a removal comes with the details its detail
model chose (`original.apply_detail`, the same trees as our `src/gnn/actions.apply_detail` whenever the original's
validity rule lets the node leave its parent; otherwise the tree stays as it was, as in the original's move and
removal), a mutated child gets two mutations in a row (`mutation_count`), and the second is chosen by the second-step
models (`gnn_step_model`, `gnn_step_detail_model`), each step one GNN call for all children. The final choice on the
full log is part of our GTM, not of the GNN, so the original still returns its best tree on its filtered log.

The comparison of both versions with and without the GNN: `tests/final/run_final_original_v3.py` (GNN v3, against
`baseline_full_fast` and `gnn_v3_fast`; the earlier comparison with GNN v1, `tests/final/run_final_original.py`, is in
the git history, its results in `GNN/results/original_vs_ours_*`).
