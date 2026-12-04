# Validation of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gnn_v1_fast | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all |  |  |  |  |  |  |  |  |  |
| gnn_v2b2 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  |  |  |  |  |
| gnn_v2b2c | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1dc_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2c/weights.npz | 0.1 | 0.1 | 0.0 |  |  |  |  |  |
| gnn_v2b2c_action | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1dc_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  |  |  |  |  |
| gnn_v2b2c_detail | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2c/weights.npz | 0.1 | 0.1 | 0.0 |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| gnn_v2b2 | gnn_v1_fast | f1 | +0.0097 | 132 | 0.001 |
| gnn_v2b2 | gnn_v1_fast | precision | +0.0161 | 132 | 0.007 |
| gnn_v2b2 | gnn_v1_fast | fitness | +0.0040 | 132 | 0.001 |
| gnn_v2b2 | gnn_v1_fast | simplicity | -0.0088 | 132 | 0.524 |
| gnn_v2b2 | gnn_v1_fast | generalization | +0.0078 | 132 | 0.001 |
| gnn_v2b2 | gnn_v1_fast | full_objective | +1.0517 | 132 | 0.000 |
| gnn_v2b2c | gnn_v1_fast | f1 | +0.0102 | 132 | 0.010 |
| gnn_v2b2c | gnn_v1_fast | precision | +0.0178 | 132 | 0.006 |
| gnn_v2b2c | gnn_v1_fast | fitness | +0.0025 | 132 | 0.252 |
| gnn_v2b2c | gnn_v1_fast | simplicity | -0.0155 | 132 | 0.121 |
| gnn_v2b2c | gnn_v1_fast | generalization | +0.0039 | 132 | 0.020 |
| gnn_v2b2c | gnn_v1_fast | full_objective | +1.0144 | 132 | 0.000 |
| gnn_v2b2c_action | gnn_v1_fast | f1 | -0.0051 | 132 | 0.022 |
| gnn_v2b2c_action | gnn_v1_fast | precision | -0.0005 | 132 | 0.027 |
| gnn_v2b2c_action | gnn_v1_fast | fitness | +0.0035 | 132 | 0.010 |
| gnn_v2b2c_action | gnn_v1_fast | simplicity | -0.0102 | 132 | 0.872 |
| gnn_v2b2c_action | gnn_v1_fast | generalization | +0.0062 | 132 | 0.000 |
| gnn_v2b2c_action | gnn_v1_fast | full_objective | +0.5209 | 132 | 0.001 |
| gnn_v2b2c_detail | gnn_v1_fast | f1 | +0.0149 | 132 | 0.001 |
| gnn_v2b2c_detail | gnn_v1_fast | precision | +0.0193 | 132 | 0.011 |
| gnn_v2b2c_detail | gnn_v1_fast | fitness | +0.0058 | 132 | 0.000 |
| gnn_v2b2c_detail | gnn_v1_fast | simplicity | -0.0106 | 132 | 0.704 |
| gnn_v2b2c_detail | gnn_v1_fast | generalization | +0.0090 | 132 | 0.000 |
| gnn_v2b2c_detail | gnn_v1_fast | full_objective | +1.2510 | 132 | 0.000 |

### gnn_v2b2 against gnn_v1_fast, per log (same seed; wins / losses = pairs where gnn_v2b2 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0118 | 11 / 11 | 0.726 | -0.2008 | 11 / 11 | 0.750 |
| BPIC15_2f | 22 | +0.0159 | 16 / 6 | 0.007 | +2.6725 | 17 / 5 | 0.013 |
| BPIC15_4f | 22 | +0.0276 | 17 / 5 | 0.005 | +1.6368 | 17 / 5 | 0.003 |
| BPIC15_5f | 22 | +0.0098 | 9 / 13 | 0.187 | +0.6510 | 9 / 13 | 0.353 |
| Receipt | 22 | +0.0147 | 16 / 6 | 0.014 | +1.2782 | 17 / 5 | 0.004 |
| HospBilling | 22 | +0.0021 | 12 / 10 | 0.353 | +0.2722 | 15 / 7 | 0.074 |

### gnn_v2b2c against gnn_v1_fast, per log (same seed; wins / losses = pairs where gnn_v2b2c is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0139 | 13 / 9 | 0.702 | -0.2819 | 14 / 8 | 0.503 |
| BPIC15_2f | 22 | +0.0151 | 14 / 8 | 0.079 | +2.6445 | 14 / 8 | 0.042 |
| BPIC15_4f | 22 | +0.0487 | 18 / 4 | 0.000 | +2.6045 | 18 / 4 | 0.000 |
| BPIC15_5f | 22 | +0.0110 | 11 / 11 | 0.849 | +0.8155 | 13 / 9 | 0.702 |
| Receipt | 22 | -0.0020 | 10 / 12 | 0.924 | +0.0336 | 12 / 10 | 0.949 |
| HospBilling | 22 | +0.0020 | 10 / 12 | 1.000 | +0.2700 | 14 / 8 | 0.098 |

### gnn_v2b2c_action against gnn_v1_fast, per log (same seed; wins / losses = pairs where gnn_v2b2c_action is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0867 | 11 / 11 | 0.899 | -2.5681 | 12 / 10 | 0.899 |
| BPIC15_2f | 22 | +0.0060 | 15 / 7 | 0.054 | +2.1577 | 15 / 7 | 0.025 |
| BPIC15_4f | 22 | +0.0466 | 16 / 6 | 0.001 | +2.4836 | 17 / 5 | 0.001 |
| BPIC15_5f | 22 | +0.0004 | 10 / 12 | 0.176 | +0.2917 | 11 / 11 | 0.656 |
| Receipt | 22 | +0.0014 | 14 / 8 | 0.371 | +0.5536 | 15 / 7 | 0.198 |
| HospBilling | 22 | +0.0018 | 12 / 10 | 0.503 | +0.2068 | 13 / 9 | 0.198 |

### gnn_v2b2c_detail against gnn_v1_fast, per log (same seed; wins / losses = pairs where gnn_v2b2c_detail is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0321 | 19 / 3 | 0.001 | +1.3539 | 19 / 3 | 0.001 |
| BPIC15_2f | 22 | +0.0067 | 13 / 9 | 0.262 | +2.1782 | 13 / 9 | 0.105 |
| BPIC15_4f | 22 | +0.0288 | 15 / 7 | 0.017 | +1.6727 | 15 / 7 | 0.017 |
| BPIC15_5f | 22 | +0.0014 | 6 / 16 | 0.033 | +0.2375 | 9 / 13 | 0.166 |
| Receipt | 22 | +0.0184 | 18 / 4 | 0.010 | +1.8126 | 19 / 3 | 0.005 |
| HospBilling | 22 | +0.0022 | 12 / 10 | 0.566 | +0.2510 | 14 / 8 | 0.176 |

## Mean rank on mean F1 over 6 logs (1 = best)

- gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba): 4.33
- gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2: 2.33
- gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log): 2.67
- gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L: 3.67
- gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L: 2.00
- Friedman test over the logs: p = 0.059

## Variants kept per log

| Log | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L |
|---|---|---|---|---|---|
| BPIC15_1f | 33 | 33 | 33 | 33 | 33 |
| BPIC15_2f | 27 | 27 | 27 | 27 | 27 |
| BPIC15_4f | 33 | 33 | 33 | 33 | 33 |
| BPIC15_5f | 31 | 31 | 31 | 31 | 31 |
| Receipt | 20 | 20 | 20 | 20 | 20 |
| HospBilling | 18 | 18 | 18 | 18 | 18 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L |
|---|---|---|---|---|---|
| BPIC15_1f | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 |
| BPIC15_2f | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 |
| BPIC15_4f | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 |
| BPIC15_5f | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 |
| Receipt | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 |
| HospBilling | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 |
