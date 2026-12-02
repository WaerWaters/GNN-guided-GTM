# SMAC tuning of the current code

2989 finished runs, 1480 settings tried. Cost = (reference mean - full-log objective) / reference spread per log (0 = the reference's average, negative = better).

**Incumbent: setting 801** with mean cost -1.929 over 30 runs; the reference (setting 1) has -0.081 over 1 runs.

| Log | Reference mean (sd) | Incumbent objective | Reference objective (same runs) |
|---|---|---|---|
| 2013-cp | 95.29 (0.03) | 95.27 (6 runs) | 95.31 (1 runs) |
| 2012 | 93.52 (1.16) | 93.14 (6 runs) | - |
| Sepsis | 93.65 (0.66) | 94.86 (6 runs) | - |
| BPIC14_f | 89.77 (1.78) | 91.42 (6 runs) | - |
| BPIC15_3f | 71.15 (2.84) | 91.79 (6 runs) | - |

First population (mean over the runs): different trees of the inductive miner / repeats among its 41 runs (incumbent) and 47 runs (reference)

| Log | Incumbent | Reference |
|---|---|---|
| 2013-cp | 3.0 / 38.0 | 5.0 / 42.0 |
| 2012 | 40.3 / 0.7 | - |
| Sepsis | 16.7 / 24.3 | - |
| BPIC14_f | 25.2 / 15.8 | - |
| BPIC15_3f | 17.7 / 23.3 | - |

| Hyperparameter | Reference | Incumbent |
|---|---|---|
| population_size | 47 | 41 |
| elite_count | 22 | 1 |
| random_count | 4 | 1 |
| tournament_size | 9 | 38 |
| tournament_mutation_rate | 0.6785 | 0.7963 |
| crossover_probability | 0.7302 | 0.3789 |
| log_filtering | 0.00829 | 0.02059 |
| coverage | 0.8597 | 0.8148 |
| min_support | 0.000718 | 0.009778 |
| activity_floor | 0.0148 | 0.1046 |
| first_population | duplicates | duplicates |
| first_sample | filtered | filtered |

Settings with the most runs (configs.csv has all):

| Setting | Runs | Mean cost | |
|---|---|---|---|
| 801 | 30 | -1.9293 | incumbent |
| 592 | 30 | -1.6414 |  |
| 1019 | 30 | -1.5723 |  |
| 591 | 30 | -1.1524 |  |
| 326 | 30 | -0.7843 |  |
| 503 | 28 | -1.4912 |  |
| 497 | 28 | -1.3953 |  |
| 450 | 26 | -1.1115 |  |
| 393 | 24 | -1.3795 |  |
| 419 | 24 | -1.1279 |  |
