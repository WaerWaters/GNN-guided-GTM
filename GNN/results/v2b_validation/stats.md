# Validation of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gnn_v1_fast | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all |  |  |  |  |  |  |  |  |  |
| gnn_v2b | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b/weights.npz | 0.1 | 0.1 |  |  |  |  |  |  |
| gnn_v2b_uniform | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all | uniform | 0.1 | 1.0 |  |  |  |  |  |  |
| gnn_v2b_share30 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b/weights.npz | 0.1 | 0.1 | 0.3 |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| gnn_v2b | gnn_v1_fast | f1 | +0.0072 | 132 | 0.824 |
| gnn_v2b | gnn_v1_fast | precision | +0.0083 | 132 | 0.701 |
| gnn_v2b | gnn_v1_fast | fitness | +0.0017 | 132 | 0.071 |
| gnn_v2b | gnn_v1_fast | simplicity | -0.0012 | 132 | 0.103 |
| gnn_v2b | gnn_v1_fast | generalization | +0.0127 | 132 | 0.000 |
| gnn_v2b | gnn_v1_fast | full_objective | +0.3619 | 132 | 0.282 |
| gnn_v2b_uniform | gnn_v1_fast | f1 | +0.0128 | 132 | 0.258 |
| gnn_v2b_uniform | gnn_v1_fast | precision | +0.0186 | 132 | 0.039 |
| gnn_v2b_uniform | gnn_v1_fast | fitness | -0.0005 | 132 | 0.949 |
| gnn_v2b_uniform | gnn_v1_fast | simplicity | +0.0099 | 132 | 0.010 |
| gnn_v2b_uniform | gnn_v1_fast | generalization | +0.0043 | 132 | 0.027 |
| gnn_v2b_uniform | gnn_v1_fast | full_objective | +0.5341 | 132 | 0.123 |
| gnn_v2b_share30 | gnn_v1_fast | f1 | +0.0058 | 132 | 0.622 |
| gnn_v2b_share30 | gnn_v1_fast | precision | +0.0065 | 132 | 0.756 |
| gnn_v2b_share30 | gnn_v1_fast | fitness | +0.0019 | 132 | 0.066 |
| gnn_v2b_share30 | gnn_v1_fast | simplicity | -0.0051 | 132 | 0.125 |
| gnn_v2b_share30 | gnn_v1_fast | generalization | +0.0120 | 132 | 0.000 |
| gnn_v2b_share30 | gnn_v1_fast | full_objective | +0.5327 | 132 | 0.309 |

### gnn_v2b against gnn_v1_fast, per log (same seed; wins / losses = pairs where gnn_v2b is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0135 | 14 / 8 | 0.210 | -0.2266 | 14 / 8 | 0.147 |
| BPIC15_2f | 22 | +0.0371 | 11 / 11 | 1.000 | +1.4987 | 10 / 12 | 1.000 |
| BPIC15_4f | 22 | -0.0050 | 11 / 11 | 0.545 | -0.2366 | 11 / 11 | 0.588 |
| BPIC15_5f | 22 | +0.0261 | 12 / 10 | 0.321 | +1.2733 | 14 / 8 | 0.129 |
| Receipt | 22 | -0.0020 | 6 / 16 | 0.290 | -0.3374 | 8 / 14 | 0.371 |
| HospBilling | 22 | +0.0003 | 13 / 9 | 0.588 | +0.1999 | 16 / 6 | 0.003 |

### gnn_v2b_uniform against gnn_v1_fast, per log (same seed; wins / losses = pairs where gnn_v2b_uniform is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0136 | 16 / 6 | 0.025 | +0.7339 | 14 / 8 | 0.033 |
| BPIC15_2f | 22 | +0.0385 | 12 / 10 | 0.483 | +1.0812 | 11 / 11 | 0.750 |
| BPIC15_4f | 22 | -0.0106 | 9 / 13 | 0.063 | -0.5609 | 8 / 14 | 0.092 |
| BPIC15_5f | 22 | +0.0293 | 11 / 11 | 0.566 | +1.4067 | 8 / 14 | 1.000 |
| Receipt | 22 | +0.0060 | 12 / 10 | 0.353 | +0.4014 | 13 / 9 | 0.483 |
| HospBilling | 22 | -0.0001 | 12 / 10 | 0.975 | +0.1425 | 16 / 6 | 0.019 |

### gnn_v2b_share30 against gnn_v1_fast, per log (same seed; wins / losses = pairs where gnn_v2b_share30 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0177 | 11 / 11 | 0.924 | -0.4347 | 12 / 10 | 0.924 |
| BPIC15_2f | 22 | +0.0389 | 12 / 10 | 0.424 | +2.8731 | 12 / 10 | 0.371 |
| BPIC15_4f | 22 | -0.0116 | 15 / 7 | 0.566 | -0.4758 | 12 / 10 | 0.679 |
| BPIC15_5f | 22 | +0.0263 | 12 / 10 | 0.463 | +1.2910 | 13 / 9 | 0.503 |
| Receipt | 22 | -0.0011 | 10 / 12 | 0.874 | -0.1107 | 9 / 13 | 0.924 |
| HospBilling | 22 | -0.0003 | 11 / 11 | 1.000 | +0.0533 | 15 / 7 | 0.166 |

## Mean rank on mean F1 over 6 logs (1 = best)

- gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba): 2.50
- gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model): 2.67
- gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control): 1.83
- gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal: 3.00
- Friedman test over the logs: p = 0.457

## Variants kept per log

| Log | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal |
|---|---|---|---|---|
| BPIC15_1f | 33 | 33 | 33 | 33 |
| BPIC15_2f | 27 | 27 | 27 | 27 |
| BPIC15_4f | 33 | 33 | 33 | 33 |
| BPIC15_5f | 31 | 31 | 31 | 31 |
| Receipt | 20 | 20 | 20 | 20 |
| HospBilling | 18 | 18 | 18 | 18 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal |
|---|---|---|---|---|
| BPIC15_1f | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 |
| BPIC15_2f | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 |
| BPIC15_4f | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 |
| BPIC15_5f | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 |
| Receipt | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 |
| HospBilling | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 |
