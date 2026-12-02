# SMAC tuning of the current code

2991 finished runs, 2299 settings tried. Cost = (reference mean - full-log objective) / reference spread per log (0 = the reference's average, negative = better).

**Incumbent: setting 1409** with mean cost -0.646 over 30 runs; the reference (setting 1) has -0.301 over 1 runs.

| Log | Reference mean (sd) | Incumbent objective | Reference objective (same runs) |
|---|---|---|---|
| 2013-cp | 95.23 (0.14) | 94.89 (6 runs) | 95.31 (1 runs) |
| 2012 | 93.72 (0.13) | 93.61 (6 runs) | - |
| Sepsis | 93.54 (0.95) | 93.71 (6 runs) | - |
| BPIC14_f | 90.05 (2.89) | 89.05 (6 runs) | - |
| BPIC15_3f | 70.90 (3.77) | 90.42 (6 runs) | - |

First population (mean over the runs): different trees of the inductive miner / repeats among its 38 runs (incumbent) and 47 runs (reference)

| Log | Incumbent | Reference |
|---|---|---|
| 2013-cp | 11.5 / 26.5 | 13.0 / 34.0 |
| 2012 | 37.5 / 0.5 | - |
| Sepsis | 35.3 / 2.7 | - |
| BPIC14_f | 21.7 / 16.3 | - |
| BPIC15_3f | 38.0 / 0.0 | - |

| Hyperparameter | Reference | Incumbent |
|---|---|---|
| population_size | 47 | 38 |
| elite_count | 22 | 10 |
| random_count | 4 | 8 |
| tournament_size | 9 | 32 |
| tournament_mutation_rate | 0.6785 | 0.5552 |
| crossover_probability | 0.7302 | 0.9004 |
| log_filtering | 0.00829 | 0.002624 |
| coverage | 0.8597 | 0.8965 |
| min_support | 0.000718 | 0.004905 |
| activity_floor | 0.0148 | 0.0436 |
| first_population | dedup | dedup |
| first_sample | log_variants | log_variants |

Settings with the most runs (configs.csv has all):

| Setting | Runs | Mean cost | |
|---|---|---|---|
| 1409 | 30 | -0.6462 | incumbent |
| 437 | 30 | 0.65 |  |
| 882 | 23 | 0.1489 |  |
| 949 | 8 | -1.8895 |  |
| 1235 | 8 | -1.2939 |  |
| 857 | 8 | -1.1439 |  |
| 1176 | 8 | -1.1247 |  |
| 726 | 8 | -0.9521 |  |
| 786 | 8 | -0.7922 |  |
| 1270 | 8 | -0.6727 |  |
