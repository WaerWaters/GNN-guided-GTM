# Standalone SMAC tuning of our GTM: space `random`

GTM's random choice of mutations, retuned with the current code for the final comparison: the final tuning's ranges (Daniel's, 3 Dec 2026: the restricted space with population 20-50, tournament share 0.2-1, mutation 0.6-1, crossover 0-0.5; the same as gnn.json without the GNN chooser).

1000 trials of 1000 (each one setting with one seed on 5 logs), 981 settings tried. Cost per log = (zero point - objective) / unit, between -3 and +3; a trial's cost is the mean over the logs (negative = better than a typical good run of the start phase).

| Hyperparameter | Range | Scale |
|---|---|---|
| population_size | 20 - 50 | linear |
| elite_share | 0.05 - 0.5 | linear |
| random_share | 0 - 0.3 | linear |
| tournament_share | 0.2 - 1 | linear |
| tournament_mutation_rate | 0.6 - 1 | linear |
| crossover_probability | 0 - 0.5 | linear |
| log_filtering | 0.0005 - 0.03 | log |
| coverage | 0.75 - 1 | linear |
| min_support | 0.002 - 0.01 | linear |
| activity_floor | 0 - 0.1 | linear |

Zero points and units from the start phase (100 settings, one seed):

| Log | Runs | Best | Median (all) | Zero point | Unit |
|---|---|---|---|---|---|
| 2013-cp | 100 | 96.02 | 94.84 | 95.31 | 0.25 |
| 2012 | 100 | 94.59 | 93.53 | 93.79 | 0.25 |
| Sepsis | 100 | 95.44 | 93.56 | 94.60 | 0.51 |
| BPIC14_f | 100 | 93.27 | 87.29 | 88.01 | 1.39 |
| BPIC15_3f | 100 | 92.65 | 90.92 | 92.02 | 0.47 |

SMAC's incumbent: setting 207, mean cost +0.522 over 6 seeds.

## Check: the shortlist with 11 new seeds (5000-5010)

| Setting | Seeds (tuning) | Cost (tuning) | Cost (check) | Mean F1 | Consistency | 2013-cp | 2012 | Sepsis | BPIC14_f | BPIC15_3f | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 207 | 6 | +0.522 | +0.714 | 0.9632 | 0.9636 | 94.913 | 91.338 | 94.372 | 90.102 | 91.076 |  |
| 171 | 6 | +0.740 | +0.860 | 0.9614 | 0.9818 | 95.063 | 91.585 | 94.583 | 86.953 | 91.312 | **chosen** |
| 99 | 6 | +0.829 | +0.977 | 0.9545 | 0.9636 | 95.271 | 93.395 | 93.752 | 88.009 | 88.041 |  |

Chosen (lowest check cost; within 0.2 of it the most consistent): setting 171

| Hyperparameter | Value |
|---|---|
| population_size | 43 |
| elite_count | 16 |
| random_count | 3 |
| tournament_size | 25 |
| tournament_mutation_rate | 0.7505 |
| crossover_probability | 0.2619 |
| log_filtering | 0.02241 |
| coverage | 0.7819 |
| min_support | 0.008777 |
| activity_floor | 0.0955 |

Final trees (chosen setting, check runs): 49 nodes on average, at most 123; depth at most 38

**At the edge of the space** (within 5% of the range):

- activity_floor at the upper edge (0.1): this edge is narrower than the full space, so it may have been too tight
