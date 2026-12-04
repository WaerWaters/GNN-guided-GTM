# Tests

GTM itself (`GTM.py`, `src/`) does not need anything in this folder. All scripts are run from the repository root
and read the event logs from `GNN/GNN_training/event_logs/` (or `--logs-dir`); see the docstring at the top of each
script for its options.

## Scripts

| Script | What it does |
|---|---|
| `smac/tune.py` | **The tuning of the hyperparameters** (SMAC3: `pip install smac==2.4.1`) for one search space (`smac/spaces/<space>.json`; `restricted` is the study behind `best_parameters.csv`): a trial is one setting with one seed on the 5 tuning logs (2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f); each log's zero point and unit come from a start phase of 100 settings spread over the space (the better half of its runs); costs capped at ±3; racing up to 6 seeds; 1000 trials; then the shortlist (5 best with at least 3 seeds, plus the incumbent) checked with 11 new seeds; warns when the chosen value is at the edge of its range; resumable. A space file may also search the GNN chooser's temperature `gnn_tau` and exploration share `gnn_eps` and set its other columns under `fixed`; runs.csv also records the final tree's size and depth and the chooser's seconds. `smac/smac_common.py` holds its shared parts |
| `validation/run_validation.py` | Runs one or more versions on the validation logs (`--log-set validation`) or the 10 benchmark logs (`--log-set benchmark`): tables with median, mean and consistency (share of runs with F1 ≥ 0.85 / 0.90 / 0.95) and GTM's objective on the full log (comparable between versions) and on each version's filtered log (only within a version), paired Wilcoxon tests against the first version and per log (F1 and full-log objective), `--pairs A:B` for tests of B against A, the first population's repeated trees, the final tree's size and depth, and figures of what the variant filtering keeps (`--skip-rules` to leave them out); a version with the GNN chooser also writes its time per run (`gnn_stats.csv`, `gnn_summary.md`) |
| `convergence/run_convergence.py` | Convergence test: each version on the benchmark logs (`--log-set validation` for the validation logs), the full 60 s; the full-log objective of the best tree over time and generations, the seconds to the first generation, the time to 95 % / 99 % of each run's improvement, the objective at fixed generations and seconds (`convergence_checkpoints.md`), every version against the first (and the pairs of `--pairs A:B`) per log with Wilcoxon tests and the runs whose full-log objective fell (`convergence_paired.md`), the GNN chooser's time (`gnn_summary.md`), and per version where the benchmark's stagnation stop (limit 50) would have ended each run (`convergence/plot_stagnation.py`, also on its own for any result folder) |
| `original_gtm/` | **The GTM paper's published code** (https://github.com/jaxels20/genetic-tree-miner, commit 7ded0ea) as the package `gtm_original` (only the imports changed; checked to give the same runs as the repository) and `original.py`, which runs it for the two test scripts: a version with `algorithm = original` in its `best_parameters_bo.csv` (`GNN/versions/original`, `original_gnn`) runs the original's algorithm, and its tree is scored like every version's; with chooser columns the GNN chooses its mutations. See its README |
| `final/run_final_original.py` | **The paper's GTM against ours, each with and without GNN v1**: original, original_gnn, ours (the baseline) and ours_gnn on the benchmark and the convergence test, 22 seeds (→ `GNN/results/original_vs_ours_benchmark`, `original_vs_ours_convergence`); resumable; `--dry-run` |
| `final/run_final_fast.py` | **GNN v1 with the compiled GNN code** (`src/gnn/fast.py`, needs Numba) against GNN v1's runs from the 4-way comparison (NumPy code): copies those runs into new result folders, then runs only gnn_v1_fast; benchmark and convergence test, 22 seeds, paired by log and seed (→ `GNN/results/fast_benchmark`, `fast_convergence`); resumable; `--dry-run` |
| `log_stats/log_stats.py` | Statistics of every event log (benchmark, tuning, validation): cases, events, activities, variants, trace length, how concentrated the variants are, directly-follows pairs, loops, period; table as .md/.tex/.csv and the figure `log_overview.png/.pdf` |
| `bayesian_optimization/bo_common.py` | Shared code of the scripts above: one GTM run scored on the full log (and the pm4py metrics), core count, CSV helpers. Scoring a final tree after the run uses GTM's big stack like the run itself, so a very deep tree does not end a run's record in a RecursionError. A results file that exists keeps its columns when a script adds new ones |
| `bayesian_optimization/bench_cores.py` | How many GTM runs a machine can run at the same time without slowing each other down |
| `test_process_tree.py`, `test_gnn.py` | Unit tests of the process tree, of the GNN-guided mutation's parts in `src/gnn` (allowed actions give valid trees, tree serialization, the chooser, the NumPy model, the compiled code, GNN v2's detail candidates and detail model) and of the paper's GTM adapter (`python -m pytest tests`) |

A version in `run_validation.py` and `run_convergence.py` is a folder with `best_parameters_bo.csv` (and optionally
`settings.json`, whose `label` names the version in the tables) and runs with the repository's `src/`. To compare a
new version with the baseline, run both in the same job (results depend on the machine), e.g.

```bash
python tests/validation/run_validation.py --log-set benchmark --skip-rules --seeds 22 \
    --versions baseline=tests/smac/results_lv_restricted gnn_v1=GNN/versions/gnn_tree_t01 new=<its folder>
python tests/convergence/run_convergence.py --seeds 22 \
    --versions baseline=tests/smac/results_lv_restricted gnn_v1=GNN/versions/gnn_tree_t01 new=<its folder>
```

## Results

The baseline (`best_parameters.csv`, the code in `src/`) rests on two results of 1–2 Dec 2026:

- `smac/results_lv_restricted` is the SMAC study that chose the hyperparameters (it ran with that day's first
  population: samples of the variants of the whole log L, repeats replaced by mutations).
- `final/results_benchmark_first_population` and `convergence/results_convergence_first_population` compare four
  first populations with that setting: samples of L or of L_f, repeats replaced or kept. L_f with repeats kept
  (`Lf_dup`) is the current version.

`log_stats/` holds the statistics of the event logs. The results of GNN v1 and GNN v2 are in `GNN/results` (see
[GNN/README.md](../GNN/README.md)).

The experiments that led to this version (the validity fixes against the original GTM, crossover and retries,
canonical storage, variant filtering and its floor, the Optuna and SMAC studies, the other search spaces, the
deduplicated first population) and the failed tunings with the GNN are in the git history: the commit before the
tag `gnn-v1` has every script and result folder as it was run. The frozen code of the versions before 1 Dec 2026 is
in `backup_before_cleanup_2026-12-01.zip` and the PopulationSize 25 test (never committed) in
`backup_before_cleanup_2026-12-03.zip` (both git-ignored, on the PC).
