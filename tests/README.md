# Tests

GTM itself (`GTM.py`, `src/`) does not need anything in this folder. All scripts are run from the repository root
and read the event logs from `GNN/GNN_training/event_logs/` (or `--logs-dir`); see the docstring at the top of each
script for its options.

## Scripts that run with the current code

| Script | What it does |
|---|---|
| `smac/tune.py` | **The tuning of the hyperparameters** (SMAC3: `pip install smac==2.4.1`) for one search space (`--space full`, `restricted` or `custom`: `smac/spaces/<space>.json`): a trial is one setting with one seed on the 5 tuning logs (2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f); each log's zero point and unit come from a start phase of 100 settings spread over the space (the better half of its runs); costs capped at ±3; racing up to 6 seeds; 1000 trials; then the shortlist (5 best with at least 3 seeds, plus the incumbent) checked with 11 new seeds; warns when the chosen value is at the edge of its range; resumable. `smac/smac_common.py` holds its shared parts. (The studies of 1 Dec 2026 ran as `tune_lv.py` with that day's first population) |
| `validation/run_validation.py` | Runs one or more studies' chosen settings on the validation logs (`--log-set validation`) or the 10 benchmark logs (`--log-set benchmark`): tables with median, mean and consistency (share of runs with F1 ≥ 0.85 / 0.90 / 0.95) and GTM's objective on the full log (comparable between versions) and on each version's filtered log (only within a version), paired Wilcoxon tests against the first version, the first population's repeated trees, and figures of what the variant filtering keeps |
| `convergence/run_convergence.py` | Convergence test: each version on the benchmark logs, the full 60 s; the full-log objective of the best tree over time and generations, the seconds to the first generation, and the time to 95 % / 99 % of each run's improvement |
| `log_stats/log_stats.py` | Statistics of every event log (benchmark, tuning, validation): cases, events, activities, variants, trace length, how concentrated the variants are, directly-follows pairs, loops, period; table as .md/.tex/.csv and the figure `log_overview.png/.pdf` |
| `bayesian_optimization/bo_common.py` | Shared code of the scripts above: one GTM run scored on the full log (and the pm4py metrics), core count, CSV helpers |
| `bayesian_optimization/plot_bo.py` | Figures of the old Optuna studies: history, parallel coordinates, parameter importance |
| `bayesian_optimization/bench_cores.py` | How many GTM runs a machine can run at the same time without slowing each other down |
| `add_consistency.py` | Adds consistency columns to saved result tables |
| `test_process_tree.py` | Unit tests of the process tree (`python -m pytest tests`) |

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
| `smac/results_smac_*`, `final/results_*_smac_b`, `convergence/results_convergence_smac_b` | Version B (one try per tournament, counts as hyperparameters) tuned with SMAC against A_ext's setting as reference, for four first populations: from L_f with repeats replaced (`dedup`) or kept (`duplicates`), from the cases of L (`log_cases`) or the variants of L (`log_variants`); L's variants were chosen |
