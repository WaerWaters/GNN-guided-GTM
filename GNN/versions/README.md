# GNN versions for the test scripts

Each folder is a version for `tests/validation/run_validation.py` and `tests/convergence/run_convergence.py`
(`--versions NAME=GNN/versions/NAME`): GTM's hyperparameters of `best_parameters.csv` plus the mutation chooser
(`src/utils.CHOOSER_KEYS`): `chooser` gnn, `gnn_model` (a `weights.npz` from `GNN/export.py`), the sampling
temperature `gnn_tau`, the uniform share `gnn_eps`, and `gnn_scope` (all mutations, or only those of a tournament's
best parent: `best_parent`). `settings.json` holds the label the result tables show.

| Version | What it is | Model | tau | eps | Scope |
|---|---|---|---|---|---|
| gnn_tree_t01 | **GNN v1** | v1_tree | 0.1 | 0.1 | all |
| control_type | phase 6 control: the GNN chooser's sampling, GTM's type prior, no GNN | - | - | - | - |
| control_uniform | phase 6 control: the GNN chooser's sampling, every action equally likely, no GNN | - | - | - | - |
| original | the GTM paper's published GTM with its own hyperparameters | - | - | - | - |
| original_gnn | the same with GNN v1 choosing its mutations | v1_tree | 0.1 | 0.1 | all |

The phase 4 candidates (temperature 0.3 and 1, the `best_parent` scope, the full model `v1`) are in the git history
before the tag `gnn-v1`.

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

The GTM paper's published code (`tests/original_gtm`): `original` runs it with its own hyperparameters
(`algorithm = original` and the columns of its best_parameters.csv), `original_gnn` the same with the GNN choosing its
mutations. Both run with `tests/final/run_final_original.py`.

A new GNN (e.g. v2) gets its own folder here: copy `gnn_tree_t01`, point `gnn_model` at the new `weights.npz` and give
`settings.json` a new label; then run it next to `baseline` and `gnn_tree_t01` in the same job.
