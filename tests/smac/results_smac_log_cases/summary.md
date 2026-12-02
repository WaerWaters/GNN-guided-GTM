# SMAC tuning of the current code

2996 finished runs, 1970 settings tried. Cost = (reference mean - full-log objective) / reference spread per log (0 = the reference's average, negative = better).

**Incumbent: setting 1067** with mean cost -1.672 over 30 runs; the reference (setting 1) has -1.163 over 1 runs.

| Log | Reference mean (sd) | Incumbent objective | Reference objective (same runs) |
|---|---|---|---|
| 2013-cp | 95.32 (0.11) | 95.39 (6 runs) | 95.61 (1 runs) |
| 2012 | 93.58 (1.12) | 93.63 (6 runs) | - |
| Sepsis | 93.53 (0.73) | 94.59 (6 runs) | - |
| BPIC14_f | 89.36 (1.85) | 88.88 (6 runs) | - |
| BPIC15_3f | 71.40 (2.62) | 89.30 (6 runs) | - |

First population (mean over the runs): different trees of the inductive miner / repeats among its 57 runs (incumbent) and 47 runs (reference)

| Log | Incumbent | Reference |
|---|---|---|
| 2013-cp | 10.2 / 46.8 | 9.0 / 38.0 |
| 2012 | 50.5 / 6.5 | - |
| Sepsis | 56.0 / 1.0 | - |
| BPIC14_f | 4.0 / 53.0 | - |
| BPIC15_3f | 57.0 / 0.0 | - |

| Hyperparameter | Reference | Incumbent |
|---|---|---|
| population_size | 47 | 57 |
| elite_count | 22 | 27 |
| random_count | 4 | 7 |
| tournament_size | 9 | 25 |
| tournament_mutation_rate | 0.6785 | 0.5368 |
| crossover_probability | 0.7302 | 0.8877 |
| log_filtering | 0.00829 | 0.00764 |
| coverage | 0.8597 | 0.8828 |
| min_support | 0.000718 | 0.004103 |
| activity_floor | 0.0148 | 0.0415 |
| first_population | dedup | dedup |
| first_sample | log_cases | log_cases |

Settings with the most runs (configs.csv has all):

| Setting | Runs | Mean cost | |
|---|---|---|---|
| 1067 | 30 | -1.6719 | incumbent |
| 963 | 30 | -0.5701 |  |
| 703 | 30 | -0.2467 |  |
| 936 | 30 | -0.1937 |  |
| 867 | 27 | -0.2336 |  |
| 453 | 24 | 0.6196 |  |
| 719 | 23 | -0.4862 |  |
| 665 | 20 | 0.4173 |  |
| 809 | 16 | -1.2145 |  |
| 1028 | 16 | -1.0123 |  |
