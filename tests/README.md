# Tests

GTM itself (`GTM.py`, `src/`) does not need anything in this folder. All scripts are run from the repository root
and read the event logs from `GNN/GNN_training/event_logs/` (or `--logs-dir`); see the docstring at the top of each
script for its options.

## Scripts that run with the current code

| Script | What it does |
|---|---|
| `smac/tune.py` | **The tuning of the hyperparameters** (SMAC3: `pip install smac==2.4.1`) for one search space (`--space full`, `restricted`, `custom`, `random` or `gnn`: `smac/spaces/<space>.json`): a trial is one setting with one seed on the 5 tuning logs (2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f); each log's zero point and unit come from a start phase of 100 settings spread over the space (the better half of its runs); costs capped at ±3; racing up to 6 seeds; 1000 trials; then the shortlist (5 best with at least 3 seeds, plus the incumbent) checked with 11 new seeds; warns when the chosen value is at the edge of its range; resumable. `--space gnn` tunes GTM with the GNN choosing the mutations: the final tuning's ranges (`random`: restricted with population 20–50, tournament share 0.2–1, mutation 0.6–1, crossover 0–0.5) plus the GNN chooser's temperature `gnn_tau` and exploration share `gnn_eps` (a space file may search these two and set the chooser's other columns under `fixed`); runs.csv also records the final tree's size and depth and the chooser's seconds. `smac/smac_common.py` holds its shared parts. (The studies of 1 Dec 2026 ran as `tune_lv.py` with that day's first population) |
| `validation/run_validation.py` | Runs one or more studies' chosen settings on the validation logs (`--log-set validation`) or the 10 benchmark logs (`--log-set benchmark`): tables with median, mean and consistency (share of runs with F1 ≥ 0.85 / 0.90 / 0.95) and GTM's objective on the full log (comparable between versions) and on each version's filtered log (only within a version), paired Wilcoxon tests against the first version, the first population's repeated trees, and figures of what the variant filtering keeps; paired tests per log (F1 and full-log objective); `--pairs A:B` adds tests of B against A; the final tree's size and depth (`tree_nodes`, `tree_depth`); a version with the GNN chooser (`GNN/versions/`) also writes its time per run (`gnn_stats.csv`, `gnn_summary.md`) |
| `convergence/run_convergence.py` | Convergence test: each version on the benchmark logs, the full 60 s; the full-log objective of the best tree over time and generations, the seconds to the first generation, and the time to 95 % / 99 % of each run's improvement, and per version where the benchmark's stagnation stop (limit 50) would have ended each run (`convergence/plot_stagnation.py`, also on its own for any result folder); `--log-set validation` for the validation logs; the objective at fixed generations and seconds (`convergence_checkpoints.md`), every version against the first (and the pairs of `--pairs A:B`) per log with Wilcoxon tests and the runs whose full-log objective fell (`convergence_paired.md`), and the GNN chooser's time (`gnn_summary.md`) |
| `smac/tune_halving.py` | **Tuning by successive halving over seeds** (3 Dec 2026), after the SMAC tunings with the GNN failed (one seed per trial is as noisy as the differences between settings, and SMAC's racing keeps an incumbent with one lucky seed): rounds of settings (100 spread over the space, then 81 per round, two thirds proposed by a random forest), each run with 1 seed, the best third with 3, the best third of those with 9 (the same seeds for all); shortlist = best by the mean over 9 seeds plus the forest's best; check with 11 new seeds; the three best as candidate versions (`candidates/c1..c3`); about 4,940 runs; resumable |
| `final/run_final_halving.py` | **The second final tuning with the GNN** (temperature and exploration share fixed at 0.1, `smac/spaces/gnn_fixed.json`): `tune_halving.py` (→ `smac/results_halving_gnn_fixed`), the choice among the three candidates on the validation logs that are not tuning logs (11 seeds, with gnn_old; → `GNN/results/bo2_validation`, `choice.md`), then gnn_bo, gnn_old and the baseline (without the GNN) on the benchmark and the convergence test, 22 seeds (→ `GNN/results/bo2_benchmark`, `bo2_convergence`); resumable; `--dry-run` |
| `original_gtm/` | **The GTM paper's published code** (https://github.com/jaxels20/genetic-tree-miner, commit 7ded0ea) as the package `gtm_original` (only the imports changed; checked to give the same runs as the repository) and `original.py`, which runs it for the two test scripts: a version with `algorithm = original` in its `best_parameters_bo.csv` (`GNN/versions/original`, `original_gnn`) runs the original's algorithm and its tree is scored like every version's; with chooser columns the GNN chooses its mutations. See its README |
| `final/run_final_original.py` | **The paper's GTM against ours, each with and without the GNN** (3 Dec 2026): original, original_gnn, ours (the baseline) and ours_gnn (gnn_old) on the benchmark and the convergence test, 22 seeds (→ `GNN/results/original_vs_ours_benchmark`, `original_vs_ours_convergence`); resumable; `--dry-run` |
| `final/run_final_gnn.py` | **The final tuning with the GNN and the comparison with the old hyperparameters** (3 Dec 2026): `tune.py --space gnn` (→ `smac/results_tune_gnn`) and, unless `--gnn-only`, the same tuning of GTM's random choice with the current code (`--space random` → `smac/results_tune_random`); then gnn_old (the old hyperparameters with the GNN, `GNN/versions/gnn_tree_t01`), gnn_bo, baseline and random_bo on the validation logs, the benchmark and the convergence test, 22 seeds (→ `GNN/results/final_validation`, `final_benchmark`, `final_convergence`); every step resumable; `--dry-run` prints the commands |
| `log_stats/log_stats.py` | Statistics of every event log (benchmark, tuning, validation): cases, events, activities, variants, trace length, how concentrated the variants are, directly-follows pairs, loops, period; table as .md/.tex/.csv and the figure `log_overview.png/.pdf` |
| `bayesian_optimization/bo_common.py` | Shared code of the scripts above: one GTM run scored on the full log (and the pm4py metrics), core count, CSV helpers. Scoring a final tree after the run (full-log objective, conversion for pm4py) uses GTM's big stack like the run itself, so a very deep tree no longer ends a run's record in a RecursionError (3 Dec 2026; before, e.g. one baseline convergence run on 2020-rfp). A results file that exists keeps its columns when a script adds new ones |
| `bayesian_optimization/plot_bo.py` | Figures of the old Optuna studies: history, parallel coordinates, parameter importance |
| `bayesian_optimization/bench_cores.py` | How many GTM runs a machine can run at the same time without slowing each other down |
| `add_consistency.py` | Adds consistency columns to saved result tables |
| `test_process_tree.py`, `test_gnn.py` | Unit tests of the process tree and of the GNN-guided mutation's parts in `src/gnn` (allowed actions give valid trees, tree serialization) (`python -m pytest tests`) |

A version in `run_validation.py` and `run_convergence.py` is a study folder with `best_parameters_bo.csv` and runs
with the repository's `src/`. To compare a new version with the baseline, run both in the same job (results depend on
the machine), e.g. `python tests/validation/run_validation.py --log-set benchmark --versions
baseline=tests/smac/results_lv_restricted new=<its study folder> --seeds 22`. Earlier versions of the code are in the
git history (the previous baseline, A_ext: commit b7ef616).

## Results

The baseline (`best_parameters.csv`, the code in `src/`) comes from two experiments of 1–2 Dec 2026:

- `smac/results_lv_restricted` is the study that chose the hyperparameters; `smac/results_lv_full` and
  `smac/results_lv_custom` are the other two search spaces, and `final/results_validation_lv`,
  `final/results_benchmark_lv` and `convergence/results_convergence_lv` compare the three (restricted was best).
  These ran with that day's first population (samples of the variants of the whole log L, repeats replaced by
  mutations; scripts `tune_lv.py` and `run_final_lv.py`).
- `final/results_benchmark_first_population` and `convergence/results_convergence_first_population` compare four
  first populations with that setting: samples of L or of L_f, repeats replaced or kept (script
  `run_first_population.py`). L_f with repeats kept (`Lf_dup`) is the current version.

`run_final_lv.py` and `run_first_population.py` were removed with the options they compared (`tune_lv.py` is now
`tune.py`); they are in `backup_before_cleanup_2026-12-02.zip` (git-ignored). `log_stats/` holds the statistics of the event logs.

The other result folders are the experiments that led to this version. Their scripts ran on earlier versions of the
code and were removed with the options they tested (the scripts and frozen code of the versions before 1 Dec 2026 are
in `backup_before_cleanup_2026-12-01.zip`, not in git), so only their results are kept:

| Folder | Experiment |
|---|---|
| `validity_bug_fix/` | The two fixes in `ProcessTree.py` (tau children, no 20-node limit) against the original GTM |
| `no_crossover/` | Children without crossover, and retrying mutations that give a tree that already exists |
| `canonical_storage/` | Storing trees in canonical form against storing them as they are |
| `variant_filtering/` | The GTM paper's variant filter against coverage-based filters |
| `variant_rates/` | The rate rule of the variant filtering (coverage and min support) |
| `floor_modes/` | Kinds of floor of the variant filtering (A–E), each with its own BO, on the benchmark |
| `bayesian_optimization/results_bo_*` | The BO studies: `60s` and `60s_with_rates` before the floor, `floor_A`–`floor_D` on the paper's three logs, `*_extended` with BPIC14_f added, `floor_A_final` with 500 trials, `sets_cap` with the current code and retry attempts searched (1–100; min support 0.025–0.2 %): its setting lost to A_ext on the large benchmark logs, so A_ext's hyperparameters were kept |
| `validation/` | Validation runs: floor A on the paper's logs against on four logs, and floor A against no floor (E) |
| `final/results_benchmark_A_final`, `final/results_benchmark_AFG` | A with 500 trials against A_ext; floor only (F) and coverage as a dial (G) against A_ext (A_ext: the baseline before this one, `results_bo_floor_A_extended`, commit b7ef616) |
| `final/results_benchmark_dedup*`, `convergence/results_convergence_dedup*` | A_ext against A_dedup (its hyperparameters, first population without duplicates, children thrown out after 100 attempts): equivalent |
| `final/results_benchmark_population_25`, `convergence/results_convergence_population_25` | The baseline against PopulationSize 25 / TournamentSize 21 (everything else the same; 2 Dec 2026): worse (benchmark F1 −0.014, p 0.16; full-log objective −0.74, p < 0.001; convergence 92.56 vs 92.84), so not kept |
| `smac/results_smac_*`, `final/results_*_smac_b`, `convergence/results_convergence_smac_b` | Version B (one try per tournament, counts as hyperparameters) tuned with SMAC against A_ext's setting as reference, for four first populations: from L_f with repeats replaced (`dedup`) or kept (`duplicates`), from the cases of L (`log_cases`) or the variants of L (`log_variants`); L's variants were chosen |
