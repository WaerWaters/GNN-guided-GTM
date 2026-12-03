# GNN versions for the test scripts

Each folder is a version for `tests/validation/run_validation.py` and `tests/convergence/run_convergence.py`
(`--versions NAME=GNN/versions/NAME`): GTM's hyperparameters of `best_parameters.csv` plus the mutation chooser
(`src/utils.CHOOSER_KEYS`): `chooser` gnn, `gnn_model` (a `weights.npz` from `GNN/export.py`), the sampling
temperature `gnn_tau`, the uniform share `gnn_eps`, and `gnn_scope` (all mutations, or only those of a tournament's
best parent: `best_parent`).

| Version | Model | tau | eps | Scope |
|---|---|---|---|---|
| gnn_tree_t01 | v1_tree | 0.1 | 0.1 | all |
| gnn_tree_t03 | v1_tree | 0.3 | 0.1 | all |
| gnn_tree_t1 | v1_tree | 1 | 0 | all |
| gnn_tree_t03_bp | v1_tree | 0.3 | 0.1 | best_parent |
| gnn_full_t03 | v1 | 0.3 | 0.1 | all |

Controls (phase 6): `control_type` and `control_uniform` use the GNN chooser's sampling without the GNN
(`src/gnn/chooser.ControlChooser`: the same batched rounds, no swaps of single-child nodes, no repeated action on a
tree), with fixed probabilities: GTM's random choice (a random type, then a random action of it) or every allowed
action equally likely. GNN against control = what the GNN's scores add; control against the baseline = what the
sampling machinery adds:

```bash
python tests/convergence/run_convergence.py --seeds 22 --out-dir GNN/results/phase6_control \
    --versions baseline=tests/smac/results_lv_restricted gnn_tree_t01=GNN/versions/gnn_tree_t01 \
    control_type=GNN/versions/control_type control_uniform=GNN/versions/control_uniform
```

Phase 4 compares them with the baseline on the validation logs (per generation and per second):

```bash
python tests/convergence/run_convergence.py --log-set validation --seeds 5 --out-dir GNN/results/phase4_validation \
    --versions baseline=tests/smac/results_lv_restricted gnn_tree_t01=GNN/versions/gnn_tree_t01 \
    gnn_tree_t03=GNN/versions/gnn_tree_t03 gnn_tree_t1=GNN/versions/gnn_tree_t1 \
    gnn_tree_t03_bp=GNN/versions/gnn_tree_t03_bp gnn_full_t03=GNN/versions/gnn_full_t03
```

The GTM paper's published code (tests/original_gtm): `original` runs it with its own hyperparameters
(`algorithm = original` and the columns of its best_parameters.csv), `original_gnn` the same with the GNN choosing its
mutations (v1_tree, tau 0.1, eps 0.1, scope all). Both runs with `tests/final/run_final_original.py`.
