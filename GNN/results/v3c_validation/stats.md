# Validation of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | gnn_detail_joint | final_selection | mutation_count | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gnn_v2_full | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full |  |  |  |  |  |  |
| gnn_v3c | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | adaptive |  |  |  |  |  |
| gnn_v3c_k2 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 |  |  |  |  |  |
| baseline_full | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  | full |  |  |  |  |  |  |
| baseline_v3c | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  | full | adaptive |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| gnn_v3c | gnn_v2_full | f1 | +0.0016 | 132 | 0.028 |
| gnn_v3c | gnn_v2_full | precision | +0.0018 | 132 | 0.061 |
| gnn_v3c | gnn_v2_full | fitness | +0.0014 | 132 | 0.076 |
| gnn_v3c | gnn_v2_full | simplicity | -0.0062 | 132 | 0.142 |
| gnn_v3c | gnn_v2_full | generalization | -0.0035 | 132 | 0.622 |
| gnn_v3c | gnn_v2_full | full_objective | +0.0964 | 132 | 0.117 |
| gnn_v3c_k2 | gnn_v2_full | f1 | +0.0018 | 132 | 0.017 |
| gnn_v3c_k2 | gnn_v2_full | precision | +0.0013 | 132 | 0.212 |
| gnn_v3c_k2 | gnn_v2_full | fitness | +0.0022 | 132 | 0.000 |
| gnn_v3c_k2 | gnn_v2_full | simplicity | -0.0018 | 132 | 0.738 |
| gnn_v3c_k2 | gnn_v2_full | generalization | -0.0005 | 132 | 0.174 |
| gnn_v3c_k2 | gnn_v2_full | full_objective | +0.1593 | 132 | 0.023 |
| baseline_full | gnn_v2_full | f1 | -0.0386 | 132 | 0.000 |
| baseline_full | gnn_v2_full | precision | -0.0561 | 132 | 0.000 |
| baseline_full | gnn_v2_full | fitness | -0.0117 | 132 | 0.000 |
| baseline_full | gnn_v2_full | simplicity | +0.0496 | 132 | 0.000 |
| baseline_full | gnn_v2_full | generalization | -0.0095 | 132 | 0.000 |
| baseline_full | gnn_v2_full | full_objective | -3.1736 | 132 | 0.000 |
| baseline_v3c | gnn_v2_full | f1 | -0.0227 | 132 | 0.000 |
| baseline_v3c | gnn_v2_full | precision | -0.0310 | 132 | 0.000 |
| baseline_v3c | gnn_v2_full | fitness | -0.0087 | 132 | 0.000 |
| baseline_v3c | gnn_v2_full | simplicity | +0.0429 | 132 | 0.000 |
| baseline_v3c | gnn_v2_full | generalization | -0.0102 | 132 | 0.000 |
| baseline_v3c | gnn_v2_full | full_objective | -2.0249 | 132 | 0.000 |
| baseline_v3c | baseline_full | f1 | +0.0159 | 132 | 0.006 |
| baseline_v3c | baseline_full | precision | +0.0251 | 132 | 0.060 |
| baseline_v3c | baseline_full | fitness | +0.0030 | 132 | 0.125 |
| baseline_v3c | baseline_full | simplicity | -0.0067 | 132 | 0.305 |
| baseline_v3c | baseline_full | generalization | -0.0007 | 132 | 0.773 |
| baseline_v3c | baseline_full | full_objective | +1.1486 | 132 | 0.007 |
| gnn_v3c | gnn_v3c_k2 | f1 | -0.0002 | 132 | 0.849 |
| gnn_v3c | gnn_v3c_k2 | precision | +0.0005 | 132 | 0.262 |
| gnn_v3c | gnn_v3c_k2 | fitness | -0.0008 | 132 | 0.017 |
| gnn_v3c | gnn_v3c_k2 | simplicity | -0.0044 | 132 | 0.676 |
| gnn_v3c | gnn_v3c_k2 | generalization | -0.0031 | 132 | 0.432 |
| gnn_v3c | gnn_v3c_k2 | full_objective | -0.0629 | 132 | 0.517 |
| gnn_v3c | baseline_v3c | f1 | +0.0243 | 132 | 0.000 |
| gnn_v3c | baseline_v3c | precision | +0.0329 | 132 | 0.000 |
| gnn_v3c | baseline_v3c | fitness | +0.0101 | 132 | 0.000 |
| gnn_v3c | baseline_v3c | simplicity | -0.0491 | 132 | 0.000 |
| gnn_v3c | baseline_v3c | generalization | +0.0067 | 132 | 0.003 |
| gnn_v3c | baseline_v3c | full_objective | +2.1214 | 132 | 0.000 |

### gnn_v3c against gnn_v2_full, per log (same seed; wins / losses = pairs where gnn_v3c is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0027 | 15 / 7 | 0.021 | +0.1009 | 14 / 8 | 0.276 |
| BPIC15_2f | 22 | +0.0050 | 15 / 7 | 0.033 | +0.3051 | 16 / 6 | 0.023 |
| BPIC15_4f | 22 | -0.0016 | 7 / 15 | 0.337 | -0.0474 | 9 / 13 | 0.656 |
| BPIC15_5f | 22 | -0.0029 | 11 / 11 | 0.610 | -0.1360 | 12 / 10 | 0.566 |
| Receipt | 22 | +0.0051 | 14 / 8 | 0.098 | +0.3126 | 12 / 10 | 0.321 |
| HospBilling | 22 | +0.0013 | 13 / 9 | 0.276 | +0.0433 | 13 / 9 | 0.849 |

### gnn_v3c_k2 against gnn_v2_full, per log (same seed; wins / losses = pairs where gnn_v3c_k2 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0023 | 17 / 5 | 0.063 | +0.0883 | 11 / 11 | 0.503 |
| BPIC15_2f | 22 | +0.0026 | 12 / 10 | 0.337 | +0.1762 | 13 / 9 | 0.187 |
| BPIC15_4f | 22 | -0.0016 | 10 / 12 | 0.566 | -0.0391 | 11 / 11 | 0.949 |
| BPIC15_5f | 22 | +0.0002 | 14 / 8 | 0.775 | +0.0381 | 11 / 10 | 0.876 |
| Receipt | 22 | +0.0052 | 13 / 9 | 0.098 | +0.4087 | 14 / 8 | 0.129 |
| HospBilling | 22 | +0.0021 | 15 / 7 | 0.054 | +0.2837 | 15 / 7 | 0.079 |

### baseline_full against gnn_v2_full, per log (same seed; wins / losses = pairs where baseline_full is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0097 | 4 / 18 | 0.005 | -0.7254 | 2 / 20 | 0.000 |
| BPIC15_2f | 22 | -0.1494 | 1 / 21 | 0.000 | -13.5971 | 1 / 21 | 0.000 |
| BPIC15_4f | 22 | -0.0420 | 3 / 19 | 0.001 | -2.2236 | 3 / 19 | 0.001 |
| BPIC15_5f | 22 | -0.0168 | 5 / 17 | 0.003 | -1.3278 | 3 / 19 | 0.000 |
| Receipt | 22 | -0.0129 | 5 / 17 | 0.006 | -1.0606 | 7 / 15 | 0.019 |
| HospBilling | 22 | -0.0006 | 11 / 11 | 0.679 | -0.1070 | 10 / 12 | 0.408 |

### baseline_v3c against gnn_v2_full, per log (same seed; wins / losses = pairs where baseline_v3c is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0066 | 9 / 13 | 0.028 | -0.5100 | 4 / 18 | 0.002 |
| BPIC15_2f | 22 | -0.0929 | 3 / 19 | 0.000 | -8.8412 | 2 / 20 | 0.000 |
| BPIC15_4f | 22 | -0.0130 | 6 / 16 | 0.036 | -0.8463 | 4 / 18 | 0.003 |
| BPIC15_5f | 22 | -0.0095 | 8 / 14 | 0.337 | -1.0380 | 5 / 17 | 0.036 |
| Receipt | 22 | -0.0137 | 7 / 15 | 0.046 | -0.9009 | 4 / 18 | 0.010 |
| HospBilling | 22 | -0.0005 | 11 / 11 | 0.824 | -0.0133 | 14 / 8 | 0.702 |

### baseline_v3c against baseline_full, per log (same seed; wins / losses = pairs where baseline_v3c is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0031 | 13 / 9 | 0.610 | +0.2154 | 13 / 9 | 0.503 |
| BPIC15_2f | 22 | +0.0565 | 17 / 5 | 0.042 | +4.7559 | 16 / 6 | 0.005 |
| BPIC15_4f | 22 | +0.0289 | 12 / 10 | 0.129 | +1.3773 | 12 / 10 | 0.248 |
| BPIC15_5f | 22 | +0.0073 | 11 / 11 | 0.463 | +0.2897 | 14 / 8 | 0.321 |
| Receipt | 22 | -0.0008 | 13 / 9 | 0.483 | +0.1598 | 10 / 12 | 0.849 |
| HospBilling | 22 | +0.0001 | 8 / 14 | 0.702 | +0.0937 | 9 / 13 | 0.874 |

### gnn_v3c against gnn_v3c_k2, per log (same seed; wins / losses = pairs where gnn_v3c is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0004 | 9 / 13 | 0.949 | +0.0126 | 10 / 12 | 0.975 |
| BPIC15_2f | 22 | +0.0024 | 14 / 8 | 0.262 | +0.1290 | 15 / 7 | 0.262 |
| BPIC15_4f | 22 | -0.0000 | 12 / 10 | 0.799 | -0.0082 | 7 / 15 | 0.321 |
| BPIC15_5f | 22 | -0.0030 | 11 / 11 | 0.633 | -0.1740 | 10 / 12 | 0.465 |
| Receipt | 22 | -0.0001 | 9 / 13 | 0.726 | -0.0962 | 10 / 12 | 0.633 |
| HospBilling | 22 | -0.0008 | 7 / 15 | 0.210 | -0.2403 | 10 / 12 | 0.176 |

### gnn_v3c against baseline_v3c, per log (same seed; wins / losses = pairs where gnn_v3c is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0093 | 18 / 4 | 0.000 | +0.6109 | 20 / 2 | 0.000 |
| BPIC15_2f | 22 | +0.0979 | 21 / 1 | 0.000 | +9.1463 | 21 / 1 | 0.000 |
| BPIC15_4f | 22 | +0.0114 | 15 / 7 | 0.276 | +0.7989 | 16 / 6 | 0.042 |
| BPIC15_5f | 22 | +0.0067 | 13 / 9 | 0.656 | +0.9021 | 15 / 7 | 0.085 |
| Receipt | 22 | +0.0189 | 16 / 6 | 0.003 | +1.2134 | 17 / 5 | 0.004 |
| HospBilling | 22 | +0.0018 | 12 / 10 | 0.443 | +0.0567 | 13 / 9 | 0.406 |

## Mean rank on mean F1 over 6 logs (1 = best)

- gnn_v2_full: GNN v2 + final choice on the full log: 2.50
- gnn_v3c: GNN v2 + A + adaptive number of mutations: 2.00
- gnn_v3c_k2: GNN v2 + A, always two mutations: 1.50
- baseline_full: baseline + final choice on the full log: 4.83
- baseline_v3c: Baseline + A + adaptive number of mutations: 4.17
- Friedman test over the logs: p = 0.001

## Variants kept per log

| Log | gnn_v2_full: GNN v2 + final choice on the full log | gnn_v3c: GNN v2 + A + adaptive number of mutations | gnn_v3c_k2: GNN v2 + A, always two mutations | baseline_full: baseline + final choice on the full log | baseline_v3c: Baseline + A + adaptive number of mutations |
|---|---|---|---|---|---|
| BPIC15_1f | 33 | 33 | 33 | 33 | 33 |
| BPIC15_2f | 27 | 27 | 27 | 27 | 27 |
| BPIC15_4f | 33 | 33 | 33 | 33 | 33 |
| BPIC15_5f | 31 | 31 | 31 | 31 | 31 |
| Receipt | 20 | 20 | 20 | 20 | 20 |
| HospBilling | 18 | 18 | 18 | 18 | 18 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | gnn_v2_full: GNN v2 + final choice on the full log | gnn_v3c: GNN v2 + A + adaptive number of mutations | gnn_v3c_k2: GNN v2 + A, always two mutations | baseline_full: baseline + final choice on the full log | baseline_v3c: Baseline + A + adaptive number of mutations |
|---|---|---|---|---|---|
| BPIC15_1f | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 |
| BPIC15_2f | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 |
| BPIC15_4f | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 |
| BPIC15_5f | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 |
| Receipt | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 |
| HospBilling | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 |
