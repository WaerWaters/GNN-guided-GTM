# Standalone SMAC tuning of our GTM: space `gnn`

GTM with the GNN choosing the mutations (model v1_tree, scope all): the final tuning's ranges (Daniel's, 3 Dec 2026: the restricted space with population 20-50, tournament share 0.2-1, mutation 0.6-1, crossover 0-0.5; the same as random.json) plus the GNN chooser's temperature (gnn_tau, log scale, the earlier fixed 0.1 in the middle) and exploration share (gnn_eps, the part of each draw that is uniform over the allowed actions).

1000 trials of 1000 (each one setting with one seed on 5 logs), 991 settings tried. Cost per log = (zero point - objective) / unit, between -3 and +3; a trial's cost is the mean over the logs (negative = better than a typical good run of the start phase).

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
| gnn_tau | 0.01 - 1 | log |
| gnn_eps | 0 - 0.5 | linear |

Fixed: chooser = gnn, gnn_model = GNN/models/v1_tree/weights.npz, gnn_scope = all

Zero points and units from the start phase (100 settings, one seed):

| Log | Runs | Best | Median (all) | Zero point | Unit |
|---|---|---|---|---|---|
| 2013-cp | 100 | 95.61 | 94.83 | 95.21 | 0.25 |
| 2012 | 100 | 94.20 | 93.27 | 93.64 | 0.25 |
| Sepsis | 100 | 95.25 | 93.39 | 94.55 | 0.64 |
| BPIC14_f | 100 | 92.66 | 86.70 | 88.01 | 1.02 |
| BPIC15_3f | 100 | 92.41 | 91.34 | 92.01 | 0.29 |

SMAC's incumbent: setting 98, mean cost +1.007 over 6 seeds.

## Check: the shortlist with 11 new seeds (5000-5010)

| Setting | Seeds (tuning) | Cost (tuning) | Cost (check) | Mean F1 | Consistency | 2013-cp | 2012 | Sepsis | BPIC14_f | BPIC15_3f | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 98 | 6 | +1.007 | +0.413 | 0.966 | 1.0 | 94.736 | 93.703 | 94.415 | 86.799 | 91.614 | **chosen** |

Chosen (lowest check cost; within 0.2 of it the most consistent): setting 98

| Hyperparameter | Value |
|---|---|
| population_size | 24 |
| elite_count | 11 |
| random_count | 0 |
| tournament_size | 18 |
| tournament_mutation_rate | 0.759 |
| crossover_probability | 0.4592 |
| log_filtering | 0.001485 |
| coverage | 0.8149 |
| min_support | 0.009479 |
| activity_floor | 0.0837 |
| chooser | gnn |
| gnn_model | GNN/models/v1_tree/weights.npz |
| gnn_tau | 0.07285 |
| gnn_eps | 0.4352 |
| gnn_scope | all |

The chooser's share of the run time (chosen setting, check runs): 2.8 %

Final trees (chosen setting, check runs): 47 nodes on average, at most 120; depth at most 23

**At the edge of the space** (within 5% of the range):

- random_share at the lower edge (0) (also the edge of the full space)
