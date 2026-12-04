# GNN versions for the test scripts

Each folder is a version for `tests/validation/run_validation.py` and `tests/convergence/run_convergence.py`
(`--versions NAME=GNN/versions/NAME`): GTM's hyperparameters of `best_parameters.csv` plus the mutation chooser
(`src/utils.CHOOSER_KEYS`): `chooser` gnn, `gnn_model` (a `weights.npz` from `GNN/export.py`), the sampling
temperature `gnn_tau`, the uniform share `gnn_eps`, and `gnn_scope` (all mutations, or only those of a tournament's
best parent: `best_parent`); since GNN v2 also `gnn_detail_model` (a detail model's `weights.npz`, or `uniform`),
`gnn_detail_tau`, `gnn_detail_eps` and `gnn_detail_share` (src/gnn/chooser.py). `settings.json` holds the label the
result tables show.

| Version | What it is | Model | tau | eps | Scope |
|---|---|---|---|---|---|
| gnn_tree_t01 | **GNN v1** | v1_tree | 0.1 | 0.1 | all |
| gnn_v1_fast | GNN v1 with the compiled GNN code (`src/gnn/fast.py`; the same settings, the run script checks for Numba); the reference of GNN v2's tests | v1_tree | 0.1 | 0.1 | all |
| gnn_v2b2 | **GNN v2** (GNN v2b2): the action model v1d_tree (trained on labels with v2b2's details) and v2b2's details for moves and removals (detail tau 0.1, eps 0.1), no share (`gnn_v2b2_head` in `GNN/results/v2b2_*`) | v1d_tree + v2b2 | 0.1 | 0.1 | all |
| gnn_v2b | GNN v2b: GNN v1's mutations, the details of moves and removals by the detail model v2b (detail tau 0.1, eps 0.1; `GNN/run_v2b.py`) | v1_tree + v2b | 0.1 | 0.1 | all |
| gnn_v2b_uniform | control for v2b: GNN v1's mutations, details uniformly random from the same candidates | v1_tree | 0.1 | 0.1 | all |
| gnn_v2b_share30 | GNN v2b with 30 % of the draws made moves or removals (`gnn_detail_share` 0.3) | v1_tree + v2b | 0.1 | 0.1 | all |
| gnn_v2b2_s30 / s50 / s70 | GNN v1's actions, the improved detail model v2b2, 30 / 50 / 70 % moves and removals (`GNN/run_v2b2.py`) | v1_tree + v2b2 | 0.1 | 0.1 | all |
| gnn_v2b2_head_s30 | GNN v2 with 30 % moves and removals | v1d_tree + v2b2 | 0.1 | 0.1 | all |
| control_type | phase 6 control: the GNN chooser's sampling, GTM's type prior, no GNN | - | - | - | - |
| control_uniform | phase 6 control: the GNN chooser's sampling, every action equally likely, no GNN | - | - | - | - |
| original | the GTM paper's published GTM with its own hyperparameters | - | - | - | - |
| original_gnn | the same with GNN v1 choosing its mutations | v1_tree | 0.1 | 0.1 | all |

`gnn_v2b` to `gnn_v2b2_head_s30` are the steps and alternatives of GNN v2's tests (`GNN/run_v2b.py`, `run_v2b2.py`;
results in `GNN/results/v2b_*` and `v2b2_*`). The phase 4 candidates (temperature 0.3 and 1, the `best_parent` scope,
the full model `v1`) are in the git history before the tag `gnn-v1`; the rejected GNN v2 candidates (`gnn_v2a`,
`gnn_v2b2c`, `gnn_v2b2c_action`, `gnn_v2b2c_detail`) in the commit before the tag `gnn-v2` (`gnn-v2~1`).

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

A new GNN (e.g. v3) gets its own folder here: copy `gnn_v2b2`, point `gnn_model` / `gnn_detail_model` at the new
`weights.npz` files and give `settings.json` a new label; then run it next to `gnn_v2b2` (and `gnn_v1_fast`) in the
same job, on the validation logs until the final choice.
