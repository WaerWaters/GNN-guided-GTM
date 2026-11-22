# Tests

GTM itself (`GTM.py`, `src/`) does not need anything in this folder. All scripts are run from the repository root
and read the event logs from `GNN/GNN_training/event_logs/` (or `--logs-dir`); see the docstring at the top of each
script for its options.

## Scripts that run with the current code

| Script | What it does |
|---|---|
| `bayesian_optimization/run_bo.py` | Bayesian optimization (Optuna TPE) of the hyperparameters on the BO logs (2013-cp, 2012, Sepsis, BPIC14_f); resumable |
| `bayesian_optimization/check_top.py` | Reruns the best trials of a study with 11 seeds and writes the chosen setting as `best_parameters_bo.csv` (the format of `best_parameters.csv`) |
| `bayesian_optimization/plot_bo.py` | Figures of a study: history, parallel coordinates, parameter importance |
| `bayesian_optimization/bench_cores.py` | How many GTM runs a machine can run at the same time without slowing each other down |
| `validation/run_validation.py` | Runs one or more studies' chosen settings with 11 seeds on the validation logs (`--log-set validation`) or the 10 benchmark logs (`--log-set benchmark`): tables with median, mean and consistency (share of runs with F1 ≥ 0.85 / 0.90 / 0.95), paired Wilcoxon tests against the first version, and figures of what the variant filtering keeps |
| `final/run_final_A.py` | BO with 500 trials, check, figures and benchmark in one command (the run that showed more trials do not help) |
| `add_consistency.py` | Adds consistency columns to saved result tables |
| `test_process_tree.py` | Unit tests of the process tree (`python -m pytest tests`) |

To compare a new version with the baseline, run it on the benchmark next to the baseline's study in the same job
(results depend on the machine), e.g.
`python tests/validation/run_validation.py --log-set benchmark --versions A_ext=results_bo_floor_A_extended new=<its study folder>`.

## Results

`bayesian_optimization/results_bo_floor_A_extended` is the study that chose the baseline (`best_parameters.csv`),
and `final/results_benchmark_AFG` holds its final benchmark (A_ext).

The other result folders are the experiments that led to this version. Their scripts ran on earlier versions of the
code and were removed with the options they tested, so only their results are kept:

| Folder | Experiment |
|---|---|
| `validity_bug_fix/` | The two fixes in `ProcessTree.py` (tau children, no 20-node limit) against the original GTM |
| `no_crossover/` | Children without crossover, and retrying mutations that give a tree that already exists |
| `canonical_storage/` | Storing trees in canonical form against storing them as they are |
| `variant_filtering/` | The GTM paper's variant filter against coverage-based filters |
| `variant_rates/` | The rate rule of the variant filtering (coverage and min support) |
| `floor_modes/` | Kinds of floor of the variant filtering (A–E), each with its own BO, on the benchmark |
| `bayesian_optimization/results_bo_*` | The BO studies: `60s` and `60s_with_rates` before the floor, `floor_A`–`floor_D` on the paper's three logs, `*_extended` with BPIC14_f added, `floor_A_final` with 500 trials |
| `validation/` | Validation runs: floor A on the paper's logs against on four logs, and floor A against no floor (E) |
| `final/results_benchmark_A_final`, `final/results_benchmark_AFG` | A with 500 trials against A_ext; floor only (F) and coverage as a dial (G) against A_ext |
