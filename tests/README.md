# Tests

GTM itself (`GTM.py`, `src/`) does not need anything in this folder. All scripts are run from the repository root
and read the event logs from `GNN/GNN_training/event_logs/` (or `--logs-dir`); see the docstring at the top of each
script for its options.

## Scripts

| Script | What it does |
|---|---|
| `smac/tune_budget.py` | **The final tuning** (9 Dec 2026): one version (`--version`: its other columns kept) tuned within `--hours` by successive halving over seeds (1, 3, 9, 27) in rounds of 81 new settings (round 0: today's setting and Sobol points; then two thirds from a random forest on every (setting, seed) cost, one third at random), today's setting always included, on the 5 tuning logs; runs stop at the setting's stagnation limit (a space without `stagnation_limit`: the fixed `--stagnation-limit`, 50) or 60 s; the best 5 and today's checked with 11 new seeds -> `best_parameters_bo.csv` (with `stagnation_limit`), `summary.md`, `configs.csv`; resumable (runs.csv is the cache, the same settings are proposed again); `--warm-start DIR` continues an earlier study of the same parameters in a wider space (its runs, settings and cost scale as history; not used for the final tuning, whose first studies searched the stagnation limit) |
| `final/run_tuning.py` | **Our GTM and GNN v3 tuned separately** (`tune_budget.py`; the wide spaces `smac/spaces/wide_gtm.json` and `wide_gnn.json`, the latter with the GNN's temperature and exploration share of the action and the detail choice; the stagnation limit fixed at 50; 6 h each -> `smac/results_wide_gtm`, `results_wide_gnn`), then today's settings against the tuned ones on the 6 validation logs, 22 seeds, 60 s timeout and stagnation limit 50 (-> `GNN/results/tuning_validation`); resumable; `--dry-run`. The first, restricted tuning (`stagnation_gtm.json`, stagnation limit searched) is in `smac/results_budget_gtm` |
| `validation/run_validation.py` | Runs one or more versions on the validation logs (`--log-set validation`) or the 10 benchmark logs (`--log-set benchmark`): tables with median, mean, the best F1 of each log and version's runs and how far the runs are below it (mean or median gap, and the largest) and GTM's objective on the full log (comparable between versions) and on each version's filtered log (only within a version), paired Wilcoxon tests against the first version and per log (full-log objective first, which every run has, then F1 and pm4py's other metrics over the runs whose metrics finished within `--eval-timeout`; the runs without them are counted in the tables and listed at the end of `stats.md`), `--pairs A:B` for tests of B against A, the first population's repeated trees, the final tree's size and depth, and figures of what the variant filtering keeps (`--skip-rules` to leave them out); a version with the GNN chooser also writes its time per run (`gnn_stats.csv`, `gnn_summary.md`); every run's tree goes to `trees.jsonl` (since 8 Dec 2026), a run's pm4py metrics stop past `--eval-timeout` seconds or `--eval-memory-gb` more memory (default 2 GB; status `eval_timeout`, `error` says which), and `--recompute-timeouts [SECONDS]` computes pm4py's metrics again for the runs whose metrics timed out, from those trees, one tree at a time with its token replay spread over the cores (`--replay-workers`; the same numbers), with SECONDS per step (none without), and updates `table_runs.csv` in both folders (`recompute_limit_s`, `recompute_s`) |
| `convergence/run_convergence.py` | Convergence test: each version on the benchmark logs (`--log-set validation` for the validation logs), the full 60 s; the full-log objective of the best tree over time and generations, the seconds to the first generation, the time to 95 % / 99 % of each run's improvement, the objective at fixed generations and seconds (`convergence_checkpoints.md`), every version against the first (and the pairs of `--pairs A:B`) per log with Wilcoxon tests and the runs whose full-log objective fell (`convergence_paired.md`), the GNN chooser's time (`gnn_summary.md`), and per version where the benchmark's stagnation stop (limit 50) would have ended each run (`convergence/plot_stagnation.py`, also on its own for any result folder) |
| `original_gtm/` | **The GTM paper's published code** (https://github.com/jaxels20/genetic-tree-miner, commit 7ded0ea) as the package `gtm_original` (only the imports changed; checked to give the same runs as the repository) and `original.py`, which runs it for the two test scripts: a version with `algorithm = original` in its `best_parameters_bo.csv` (`GNN/versions/original`, `original_gnn_v3`) runs the original's algorithm, and its tree is scored like every version's; with chooser columns the GNN chooses its mutations. See its README |
| `final/run_final_original_v3.py` | **The final comparison: the paper's GTM against ours, each with and without GNN v3**: original, original_gnn (GNN v3's mutation choice, `GNN/versions/original_gnn_v3`), ours (`baseline_full_fast`) and ours_gnn (`gnn_v3_fast`: our GTM with the fast evaluation) on the benchmark and the convergence test, 22 seeds (→ `GNN/results/final_original_fast_benchmark`, `final_original_fast_convergencce`, each also `_no_limit`); `--evaluation direct` / `usual`: the second / first job (`baseline_full_direct`, `gnn_v3_direct` → `final_original_direct_*`; `baseline_full`, `gnn_v3` → `final_original_*`); resumable; `--dry-run` |
| `../GNN/run_size.py` | **Model size**, and the script that retrains GNN v3's three models from their data (`--sizes 48x4` for the final training): GNN v3's three models retrained at other sizes (default 16x2, 32x3, 48x4 = the control, 96x4, 64x6) on the same data, then the convergence test and the validation runs on the 6 validation logs, 22 seeds (→ `GNN/results/size_offline.md`, `size_convergence`, `size_validation`); records missing training data again; resumable; `--quick`, `--dry-run` |
| `log_stats/log_stats.py` | Statistics of every event log (benchmark, tuning, validation): cases, events, activities, variants, trace length, how concentrated the variants are, directly-follows pairs, loops, period; table as .md/.tex/.csv and the figure `log_overview.png` |
| `bayesian_optimization/bo_common.py` | Shared code of the scripts above: one GTM run scored on the full log (and the pm4py metrics), core count, CSV helpers. Scoring a final tree after the run uses GTM's big stack like the run itself, so a very deep tree does not end a run's record in a RecursionError. A results file that exists keeps its columns when a script adds new ones |
| `test_tune_budget.py` | The final tuning's logic (`smac/tune_budget.py`) with a made-up run: round 0 and the successive halving, today's setting with every stage, a full round of new settings each round, the budget, resuming with the same settings and no new runs, finding the better region, the chosen setting's file, a fixed stagnation limit (a space without it), continuing an earlier study in a wider space (no earlier run again, rounds go on, resuming; refused for a space that does not contain it or has other parameters) |
| `test_tree_speed.py` | The faster tree helpers of `src/Mutator.py` (9 Dec 2026): `canonical()` gives the same strings as the earlier two-pass normal form (5,000 random trees) and `deep_copy_tree()` the same trees with the attributes `ProcessTree.__init__` sets, in its order |
| `test_first_population.py` | The faster first population (`src/RandomTreeGenerator.py`): `fast_transitive_relations` gives pm4py's sets (random directly-follows graphs), and the generator with its per-sample cache the same trees and random state as pm4py's miner on every sample (BPIC15_4f, skipped without the log) |
| `test_run_limits.py` | The safety limits of the test scripts: `run_validation.run_tasks` kills a run's process past its memory or time and goes on with the others; `GeneticAlgorithm.run(max_seconds=...)` stops the search of a run without a time limit (on Receipt, skipped without the log) |
| `test_parallel_replay.py` | pm4py's metrics as the result tables report them (`bo_common._pm4py_metrics`): the same tree gets the same numbers every time and in any process (`pm4py_net`: names and order from the net's structure; pm4py's own conversion gave trees with many τ a fitness that changed from call to call), and the token replay spread over processes (`replay_metrics`) gives exactly the numbers of the replay in one; on Receipt (skipped without the log) |
| `test_fast_replay.py` | Our replay (`src/FastReplay`) against FastTokenBasedReplay on the same nets: fitness and precision to the last bit, the same errors, the nets it refuses, and the objective with `evaluation` fast against direct (`python -m unittest tests.test_fast_replay`; needs `pip install ./src/FastReplay`) |
| `test_process_tree.py`, `test_gnn.py` | Unit tests of the process tree (and of the trees the validation saves, `bo_common.tree_record`), of the GNN-guided mutation's parts in `src/gnn` (allowed actions give valid trees, tree serialization, the chooser, the NumPy model, the compiled code, GNN v2's detail candidates and detail model) and of the paper's GTM adapter (`python -m pytest tests`) |

Since 7 Dec 2026 both scripts run each run **without a time limit**: it stops after 50 generations without
improvement (`--stagnation-limit` in `run_validation.py`, `--no-limit-stagnation` in `run_convergence.py`). The whole
runs go to `<out-dir>_no_limit`, and the same runs stopped at `--time-limit` (60 s) to `<out-dir>`: the tree a run had
then (the best on L_f after the last generation that ended by then; with `final_selection` full the search ends 2.5 %
of the time limit early and the final choice judges the candidates of the champions found by then within its budget,
as a run with the time limit does), its metrics and the generations by then. A run that stopped before the time limit
is the same in both (`passed_cut` in `table_runs.csv` says which went past it). So one run gives both tests; every
runner in `final/` that calls the scripts gets both folders. Checked against real 3 s runs (same seeds): the same F1 in
9 of 12, the others a few generations apart (timing). In the convergence test a run that has stopped keeps its final
model in the figures and tables (over generations only one that stopped by stagnation, not one cut at the time limit),
a version's mean line ends when its last run stopped, `<out-dir>_no_limit` has checkpoints to 300 s, the runs' final
values in the paired tests (`end`), and the end row of a run says why it ended (`stop`). Both
folders have the stagnation figures (`stagnation_<version>[_linear].png`: every seed's curve and where the stagnation
stop ended it). Figures are PNG only. `--timed-runs` runs with a
real time limit instead (one folder, as before).

Safety limits (8 Dec 2026, after one run of the second mutation job never ended and grew until UCloud killed the whole
job): each run is its own process, and the scripts kill a run's process past `--run-memory-gb` (default 16) or still
going after `--run-kill-s` (default `--max-run-s` plus the time its metrics may take), then go on with the others; a
killed run is noted (`status` killed in `table_runs.csv`, `killed_runs.csv` in the convergence test, the end of
`stats.md`) and done again when the command runs again. The search of a run without a time limit stops after
`--max-run-s` (default 1800 s; the longest whole runs so far took 682 s): `capped` 1 in `table_runs.csv`, `stop` cap in
the convergence test. A run that ends before these limits is the same as without them.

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

`log_stats/` holds the statistics of the event logs. The results of GNN v1, v2 and v3 are in `GNN/results` (see
[GNN/README.md](../GNN/README.md)); `smac/results_budget_gtm` is the first, restricted final tuning.

The cleanup of 10 Dec 2026 removed the scripts of finished or dropped experiments, kept every result folder:
`smac/tune.py` (the SMAC tuner), `final/run_final_original.py` (the four-way comparison with GNN v1),
`final/run_final_fast.py`, `final/run_final_v2.py`, `final/run_final_v3.py`, `final/run_final_v3_budget.py`,
`final/run_direct_eval.py`, `final/run_mutations.py`, `final/run_local_search.py`,
`bayesian_optimization/bench_cores.py` and the unit tests of the removed options (`test_mutations.py`,
`test_stuck.py`, `test_local_search.py`). The scripts that were committed before are in the git history; a copy of
the repository just before the cleanup is in `backup_before_cleanup_2026-12-10.zip` (git-ignored, on the PC).

The experiments that led to this version (the validity fixes against the original GTM, crossover and retries,
canonical storage, variant filtering and its floor, the Optuna and SMAC studies, the other search spaces, the
deduplicated first population) and the failed tunings with the GNN are in the git history: the commit before the
tag `gnn-v1` has every script and result folder as it was run. The frozen code of the versions before 1 Dec 2026 is
in `backup_before_cleanup_2026-12-01.zip` and the PopulationSize 25 test (never committed) in
`backup_before_cleanup_2026-12-03.zip` (both git-ignored, on the PC).
