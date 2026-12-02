# Standalone SMAC tuning of B_Lvariants: space `full`

The given search space (A_ext's ranges).

1000 trials of 1000 (each one setting with one seed on 5 logs), 935 settings tried. Cost per log = (zero point - objective) / unit, between -3 and +3; a trial's cost is the mean over the logs (negative = better than a typical good run of the start phase).

| Hyperparameter | Range | Scale |
|---|---|---|
| population_size | 20 - 60 | linear |
| elite_share | 0 - 1 | linear |
| random_share | 0 - 1 | linear |
| tournament_share | 0 - 1 | linear |
| tournament_mutation_rate | 0.01 - 1 | linear |
| crossover_probability | 0 - 1 | linear |
| log_filtering | 0 - 0.1 | linear |
| coverage | 0 - 1 | linear |
| min_support | 0 - 0.01 | linear |
| activity_floor | 0 - 0.2 | linear |

Zero points and units from the start phase (100 settings, one seed):

| Log | Runs | Best | Median (all) | Zero point | Unit |
|---|---|---|---|---|---|
| 2013-cp | 100 | 95.87 | 92.39 | 94.81 | 0.79 |
| 2012 | 100 | 93.72 | 79.08 | 85.71 | 4.97 |
| Sepsis | 100 | 95.31 | 93.28 | 94.20 | 0.51 |
| BPIC14_f | 100 | 93.48 | 88.26 | 90.77 | 1.38 |
| BPIC15_3f | 100 | 91.15 | 66.83 | 75.33 | 5.81 |

SMAC's incumbent: setting 363, mean cost -0.743 over 6 seeds.

## Check: the shortlist with 11 new seeds (5000-5010)

| Setting | Seeds (tuning) | Cost (tuning) | Cost (check) | Mean F1 | Consistency | 2013-cp | 2012 | Sepsis | BPIC14_f | BPIC15_3f | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 627 | 4 | -0.859 | -0.869 | 0.9613 | 0.9455 | 95.142 | 90.611 | 94.564 | 90.216 | 89.287 | **chosen** |
| 680 | 4 | -0.727 | -0.817 | 0.955 | 0.9273 | 95.516 | 91.209 | 94.321 | 89.576 | 89.184 |  |
| 883 | 4 | -0.900 | -0.624 | 0.9607 | 0.9455 | 95.046 | 92.472 | 93.923 | 89.599 | 90.244 |  |
| 572 | 4 | -0.896 | -0.591 | 0.931 | 0.8182 | 95.156 | 89.53 | 94.368 | 89.847 | 86.816 |  |
| 363 | 6 | -0.743 | -0.467 | 0.9322 | 0.8909 | 94.957 | 90.021 | 94.019 | 91.184 | 83.096 |  |

Chosen (lowest check cost; within 0.2 of it the most consistent): setting 627

| Hyperparameter | Value |
|---|---|
| population_size | 60 |
| elite_count | 10 |
| random_count | 8 |
| tournament_size | 21 |
| tournament_mutation_rate | 0.9418 |
| crossover_probability | 0.5516 |
| log_filtering | 0.0007692 |
| coverage | 0.9472 |
| min_support | 0.005181 |
| activity_floor | 0.117 |
| first_population | dedup |
| first_sample | log_variants |

**At the edge of the space** (within 5% of the range):

- population_size at the upper edge (60) (also the edge of the full space)
- log_filtering at the lower edge (0) (also the edge of the full space)
