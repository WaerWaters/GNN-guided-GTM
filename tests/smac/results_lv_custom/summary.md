# Standalone SMAC tuning of B_Lvariants: space `custom`

Daniel's own ranges.

1000 trials of 1000 (each one setting with one seed on 5 logs), 935 settings tried. Cost per log = (zero point - objective) / unit, between -3 and +3; a trial's cost is the mean over the logs (negative = better than a typical good run of the start phase).

| Hyperparameter | Range | Scale |
|---|---|---|
| population_size | 20 - 60 | linear |
| elite_share | 0.05 - 0.5 | linear |
| random_share | 0 - 0.3 | linear |
| tournament_share | 0.4 - 1 | linear |
| tournament_mutation_rate | 0.7 - 1 | linear |
| crossover_probability | 0 - 0.4 | linear |
| log_filtering | 0.0005 - 0.03 | log |
| coverage | 0.7 - 1 | linear |
| min_support | 0.002 - 0.01 | linear |
| activity_floor | 0 - 0.1 | linear |

Zero points and units from the start phase (100 settings, one seed):

| Log | Runs | Best | Median (all) | Zero point | Unit |
|---|---|---|---|---|---|
| 2013-cp | 100 | 95.61 | 94.81 | 95.21 | 0.25 |
| 2012 | 100 | 94.25 | 93.49 | 93.79 | 0.25 |
| Sepsis | 100 | 95.30 | 93.29 | 93.93 | 0.54 |
| BPIC14_f | 100 | 93.78 | 87.98 | 89.61 | 1.57 |
| BPIC15_3f | 100 | 92.65 | 89.20 | 91.42 | 0.91 |

SMAC's incumbent: setting 183, mean cost +0.338 over 6 seeds.

## Check: the shortlist with 11 new seeds (5000-5010)

| Setting | Seeds (tuning) | Cost (tuning) | Cost (check) | Mean F1 | Consistency | 2013-cp | 2012 | Sepsis | BPIC14_f | BPIC15_3f | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 786 | 4 | +0.306 | +0.240 | 0.9667 | 0.9818 | 94.832 | 93.468 | 93.999 | 90.412 | 90.918 | **chosen** |
| 481 | 4 | +0.317 | +0.687 | 0.9403 | 0.8727 | 94.727 | 93.345 | 91.955 | 89.512 | 90.328 |  |
| 575 | 4 | +0.139 | +0.749 | 0.9559 | 0.9636 | 94.771 | 93.64 | 92.788 | 88.355 | 91.684 |  |
| 529 | 4 | +0.222 | +0.782 | 0.9573 | 0.9818 | 94.66 | 93.648 | 92.745 | 89.27 | 90.226 |  |
| 183 | 6 | +0.338 | +0.816 | 0.9348 | 0.8909 | 94.952 | 93.209 | 90.648 | 89.227 | 89.221 |  |

Chosen (lowest check cost; within 0.2 of it the most consistent): setting 786

| Hyperparameter | Value |
|---|---|
| population_size | 45 |
| elite_count | 3 |
| random_count | 0 |
| tournament_size | 23 |
| tournament_mutation_rate | 0.7262 |
| crossover_probability | 0.2584 |
| log_filtering | 0.0005548 |
| coverage | 0.8133 |
| min_support | 0.005683 |
| activity_floor | 0.0579 |
| first_population | dedup |
| first_sample | log_variants |

**At the edge of the space** (within 5% of the range):

- elite_share at the lower edge (0.05): this edge is narrower than the full space, so it may have been too tight
- random_share at the lower edge (0) (also the edge of the full space)
- log_filtering at the lower edge (0.0005): this edge is narrower than the full space, so it may have been too tight
