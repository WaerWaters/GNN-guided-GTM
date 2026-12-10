# GNN versions for the test scripts

Each folder is a version for `tests/validation/run_validation.py` and `tests/convergence/run_convergence.py`
(`--versions NAME=GNN/versions/NAME`): GTM's hyperparameters of `best_parameters.csv` plus the mutation chooser
(`src/utils.CHOOSER_KEYS`): `chooser` gnn, `gnn_model` (a `weights.npz` from `GNN/export.py`), the sampling
temperature `gnn_tau` and the uniform share `gnn_eps`; since GNN v2 also `gnn_detail_model` (a detail model's
`weights.npz`, or `uniform`), `gnn_detail_tau`, `gnn_detail_eps` and `gnn_detail_share` (src/gnn/chooser.py); for any
version `final_selection` (full: the run returns the champion that is best on the full log, judged within 2.5 % of the
time limit; src/GeneticAlgorithm.py), `mutation_count` (empty or 1: one mutation per mutated child, as GTM; 2, 3: that
many in a row; src/MutationCount.py) and `evaluation` (pm4py, direct or fast); since GNN v3 `gnn_step_model` and
`gnn_step_detail_model` (the models of a child's second and later mutations; empty: the chooser's). A version may still
carry `gnn_scope` = all (an option removed on 10 Dec 2026; src/utils.REMOVED_SETTINGS). `settings.json` holds the
label the result tables show.

| Version | What it is | Model | tau | eps |
|---|---|---|---|---|
| gnn_tree_t01 | **GNN v1** | v1_tree | 0.1 | 0.1 |
| gnn_v2b2 | **GNN v2** (GNN v2b2): the action model v1d_tree (trained on labels with v2b2's details) and v2b2's details for moves and removals (detail tau 0.1, eps 0.1), no share (`gnn_v2b2_head` in `GNN/results/v2b2_*`) | v1d_tree + v2b2 | 0.1 | 0.1 |
| gnn_v2_full | GNN v3a, idea A: GNN v2 with the final choice on the full log (`final_selection` full) | v1d_tree + v2b2 | 0.1 | 0.1 |
| baseline_full | the baseline (no GNN) with the final choice on the full log | - | - | - |
| gnn_v3c_k2 | GNN v2 + A with always two mutations per child (`mutation_count` 2); the step before GNN v3, and the runs `GNN/record_v3d.py` records the second-step data from | v1d_tree + v2b2 | 0.1 | 0.1 |
| gnn_v3 | **GNN v3** (chosen 5 Dec 2026; the settings of gnn_v3d_detail): GNN v2 + A, always two mutations, the second one's details by the second-step detail model v3d | v1d_tree + v2b2, then v1d_tree + v3d | 0.1 | 0.1 |
| control_type | phase 6 control: the GNN chooser's sampling, GTM's type prior, no GNN | - | - | - |
| control_uniform | phase 6 control: the GNN chooser's sampling, every action equally likely, no GNN | - | - | - |
| original | the GTM paper's published GTM with its own hyperparameters | - | - | - |
| original_gnn_v3 | the same with GNN v3's mutation choice (gnn_v3 without the final choice on the full log, which belongs to our GTM) | v1d_tree + v2b2, then v1d_tree + v3d | 0.1 | 0.1 |
| gnn_v3_h&lt;H&gt;l&lt;L&gt; | GNN v3 with its three models retrained at H wide x L layers (made by `GNN/run_size.py` on UCloud, e.g. gnn_v3_h16l2; gnn_v3_h48l4 is the retrained control) | v1d_tree_S + v2b2_S, then v1d_tree_S + v3d_S | 0.1 | 0.1 |
| baseline_full_direct, gnn_v3_direct | baseline_full and gnn_v3 with `evaluation` = direct: each tree's replay net and simplicity terms built straight from the tree (`src/TreeNet.py`), the same net as through pm4py, faster | as baseline_full / gnn_v3 | | |
| baseline_full_fast, gnn_v3_fast | baseline_full and gnn_v3 with `evaluation` = fast: the direct evaluation's net replayed by our own replay (`src/FastReplay`), the same scores to the last bit, runs 2-10x faster | as baseline_full / gnn_v3 | | |

The steps from GNN v1 to GNN v3 (each tested on the validation logs, then on the benchmark): `gnn_tree_t01` (GNN v1),
`gnn_v2b2` (GNN v2), `gnn_v2_full` (+ A, the final choice on the full log), `gnn_v3c_k2` (+ always two mutations),
`gnn_v3` (+ the second-step detail model). The other versions of those tests (GNN v2b's and v2b2's alternatives, GNN
v3a's joint choice, GNN v3b, the adaptive mutation counts of GNN v3c, GNN v3d's ablations, the first final choice
`gnn_v3_reserve`, GNN v1 with the compiled code `gnn_v1_fast`, the paper's GTM with GNN v1 `original_gnn`, the changes
to the mutations `baseline_mut_*` / `baseline_types_adaptive`, the local search `baseline_ls` / `gnn_v3_ls` and the
stuck model `gnn_v3_stuck*`) were removed in the cleanup of 10 Dec 2026; their results stay in `GNN/results` (their
settings are in each result folder's `stats.md`, "Settings used"). The phase 4 candidates are in the git history
before the tag `gnn-v1`, the rejected GNN v2 candidates in the commit before the tag `gnn-v2` (`gnn-v2~1`).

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
(`algorithm = original` and the columns of its best_parameters.csv), `original_gnn_v3` the same with GNN v3's models,
two mutations per mutated child and the second-step detail model (`tests/final/run_final_original_v3.py`, against
`baseline_full_fast` and `gnn_v3_fast`).

A new GNN gets its own folder here: copy `gnn_v3_fast`, point `gnn_model` / `gnn_detail_model` / `gnn_step_model` /
`gnn_step_detail_model` at the new `weights.npz` files and give `settings.json` a new label; then run it next to
`gnn_v3_fast` in the same job, on the validation logs until the final choice.
