# SMAC tuning of the current code

2997 finished runs, 2033 settings tried. Cost = (reference mean - full-log objective) / reference spread per log (0 = the reference's average, negative = better).

**Incumbent: setting 719** with mean cost -0.671 over 30 runs; the reference (setting 1) has +0.363 over 1 runs.

| Log | Reference mean (sd) | Incumbent objective | Reference objective (same runs) |
|---|---|---|---|
| 2013-cp | 95.30 (0.07) | 95.28 (6 runs) | 95.21 (1 runs) |
| 2012 | 93.73 (0.22) | 93.20 (6 runs) | - |
| Sepsis | 93.75 (0.52) | 94.41 (6 runs) | - |
| BPIC14_f | 88.43 (1.66) | 88.34 (6 runs) | - |
| BPIC15_3f | 72.49 (3.79) | 89.01 (6 runs) | - |

First population (mean over the runs): different trees of the inductive miner / repeats among its 54 runs (incumbent) and 47 runs (reference)

| Log | Incumbent | Reference |
|---|---|---|
| 2013-cp | 5.3 / 48.7 | 5.0 / 42.0 |
| 2012 | 29.3 / 24.7 | - |
| Sepsis | 22.2 / 31.8 | - |
| BPIC14_f | 29.7 / 24.3 | - |
| BPIC15_3f | 26.8 / 27.2 | - |

| Hyperparameter | Reference | Incumbent |
|---|---|---|
| population_size | 47 | 54 |
| elite_count | 22 | 15 |
| random_count | 4 | 3 |
| tournament_size | 9 | 10 |
| tournament_mutation_rate | 0.6785 | 0.3817 |
| crossover_probability | 0.7302 | 0.5215 |
| log_filtering | 0.00829 | 0.005591 |
| coverage | 0.8597 | 0.9953 |
| min_support | 0.000718 | 0.002627 |
| activity_floor | 0.0148 | 0.0894 |
| first_population | dedup | dedup |
| first_sample | filtered | filtered |

Settings with the most runs (configs.csv has all):

| Setting | Runs | Mean cost | |
|---|---|---|---|
| 719 | 30 | -0.6714 | incumbent |
| 1646 | 16 | -0.43 |  |
| 575 | 9 | 1.5822 |  |
| 1496 | 8 | -1.6382 |  |
| 1222 | 8 | -1.6359 |  |
| 1366 | 8 | -1.4022 |  |
| 1929 | 8 | -1.4011 |  |
| 1658 | 8 | -1.3116 |  |
| 1107 | 8 | -1.3049 |  |
| 1364 | 8 | -1.2621 |  |
