# Standalone SMAC tuning of B_Lvariants: space `restricted`

Restricted around the good runs of the earlier B_Lvariants SMAC study (top 25% per tuning log), with wider edges.

1000 trials of 1000 (each one setting with one seed on 5 logs), 955 settings tried. Cost per log = (zero point - objective) / unit, between -3 and +3; a trial's cost is the mean over the logs (negative = better than a typical good run of the start phase).

| Hyperparameter | Range | Scale |
|---|---|---|
| population_size | 25 - 50 | linear |
| elite_share | 0.05 - 0.5 | linear |
| random_share | 0 - 0.3 | linear |
| tournament_share | 0.4 - 1 | linear |
| tournament_mutation_rate | 0.4 - 1 | linear |
| crossover_probability | 0.3 - 1 | linear |
| log_filtering | 0.0005 - 0.03 | log |
| coverage | 0.75 - 1 | linear |
| min_support | 0.002 - 0.01 | linear |
| activity_floor | 0 - 0.1 | linear |

Zero points and units from the start phase (100 settings, one seed):

| Log | Runs | Best | Median (all) | Zero point | Unit |
|---|---|---|---|---|---|
| 2013-cp | 100 | 95.61 | 94.83 | 95.31 | 0.25 |
| 2012 | 100 | 94.39 | 93.45 | 93.73 | 0.25 |
| Sepsis | 99 | 95.19 | 93.24 | 94.04 | 0.62 |
| BPIC14_f | 100 | 94.03 | 88.07 | 90.92 | 1.79 |
| BPIC15_3f | 100 | 92.64 | 86.67 | 91.05 | 1.85 |

SMAC's incumbent: setting 681, mean cost +0.152 over 6 seeds.

## Check: the shortlist with 11 new seeds (5000-5010)

| Setting | Seeds (tuning) | Cost (tuning) | Cost (check) | Mean F1 | Consistency | 2013-cp | 2012 | Sepsis | BPIC14_f | BPIC15_3f | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 681 | 6 | +0.152 | +0.706 | 0.9253 | 0.8545 | 95.115 | 92.973 | 92.086 | 88.1 | 88.745 |  |
| 785 | 4 | +0.136 | +0.824 | 0.9467 | 0.9273 | 94.979 | 93.381 | 92.761 | 87.311 | 90.716 | **chosen** |
| 642 | 6 | +0.290 | +0.959 | 0.9409 | 0.8727 | 95.203 | 93.14 | 93.283 | 89.025 | 88.87 |  |
| 538 | 4 | +0.514 | +1.066 | 0.9264 | 0.8182 | 94.713 | 92.956 | 92.68 | 87.281 | 89.789 |  |
| 195 | 4 | +0.613 | +1.088 | 0.8839 | 0.7091 | 94.78 | 93.741 | 90.698 | 86.348 | 88.904 |  |

Chosen (lowest check cost; within 0.2 of it the most consistent): setting 785

| Hyperparameter | Value |
|---|---|
| population_size | 41 |
| elite_count | 8 |
| random_count | 0 |
| tournament_size | 36 |
| tournament_mutation_rate | 0.7467 |
| crossover_probability | 0.6362 |
| log_filtering | 0.001649 |
| coverage | 0.9823 |
| min_support | 0.004784 |
| activity_floor | 0.0577 |
| first_population | dedup |
| first_sample | log_variants |

**At the edge of the space** (within 5% of the range):

- random_share at the lower edge (0) (also the edge of the full space)
