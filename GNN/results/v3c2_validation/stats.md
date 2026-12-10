# Validation of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | gnn_detail_joint | final_selection | mutation_count | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gnn_v2_full | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full |  |  |  |  |  |  |
| gnn_v3c | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | adaptive |  |  |  |  |  |
| gnn_v3c_ts | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | thompson |  |  |  |  |  |
| gnn_v3c_k2 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 |  |  |  |  |  |
| gnn_v3c_k3 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 3 |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| gnn_v3c | gnn_v2_full | f1 | +0.0007 | 132 | 0.629 |
| gnn_v3c | gnn_v2_full | precision | -0.0004 | 132 | 0.931 |
| gnn_v3c | gnn_v2_full | fitness | +0.0019 | 132 | 0.000 |
| gnn_v3c | gnn_v2_full | simplicity | -0.0115 | 132 | 0.117 |
| gnn_v3c | gnn_v2_full | generalization | -0.0022 | 132 | 0.081 |
| gnn_v3c | gnn_v2_full | full_objective | +0.0524 | 132 | 0.432 |
| gnn_v3c_ts | gnn_v2_full | f1 | +0.0018 | 132 | 0.013 |
| gnn_v3c_ts | gnn_v2_full | precision | +0.0008 | 132 | 0.263 |
| gnn_v3c_ts | gnn_v2_full | fitness | +0.0028 | 132 | 0.000 |
| gnn_v3c_ts | gnn_v2_full | simplicity | -0.0052 | 132 | 0.227 |
| gnn_v3c_ts | gnn_v2_full | generalization | +0.0023 | 132 | 0.379 |
| gnn_v3c_ts | gnn_v2_full | full_objective | +0.1516 | 132 | 0.007 |
| gnn_v3c_k2 | gnn_v2_full | f1 | +0.0017 | 132 | 0.053 |
| gnn_v3c_k2 | gnn_v2_full | precision | +0.0010 | 132 | 0.400 |
| gnn_v3c_k2 | gnn_v2_full | fitness | +0.0024 | 132 | 0.000 |
| gnn_v3c_k2 | gnn_v2_full | simplicity | -0.0031 | 132 | 0.739 |
| gnn_v3c_k2 | gnn_v2_full | generalization | +0.0042 | 132 | 0.292 |
| gnn_v3c_k2 | gnn_v2_full | full_objective | +0.1538 | 132 | 0.051 |
| gnn_v3c_k3 | gnn_v2_full | f1 | +0.0023 | 132 | 0.016 |
| gnn_v3c_k3 | gnn_v2_full | precision | +0.0016 | 132 | 0.081 |
| gnn_v3c_k3 | gnn_v2_full | fitness | +0.0031 | 132 | 0.000 |
| gnn_v3c_k3 | gnn_v2_full | simplicity | -0.0112 | 132 | 0.010 |
| gnn_v3c_k3 | gnn_v2_full | generalization | +0.0018 | 132 | 0.227 |
| gnn_v3c_k3 | gnn_v2_full | full_objective | +0.1829 | 132 | 0.025 |
| gnn_v3c_ts | gnn_v3c | f1 | +0.0011 | 132 | 0.183 |
| gnn_v3c_ts | gnn_v3c | precision | +0.0012 | 132 | 0.495 |
| gnn_v3c_ts | gnn_v3c | fitness | +0.0009 | 132 | 0.349 |
| gnn_v3c_ts | gnn_v3c | simplicity | +0.0063 | 132 | 0.057 |
| gnn_v3c_ts | gnn_v3c | generalization | +0.0045 | 132 | 0.980 |
| gnn_v3c_ts | gnn_v3c | full_objective | +0.0992 | 132 | 0.159 |
| gnn_v3c_ts | gnn_v3c_k2 | f1 | +0.0001 | 132 | 0.883 |
| gnn_v3c_ts | gnn_v3c_k2 | precision | -0.0001 | 132 | 0.850 |
| gnn_v3c_ts | gnn_v3c_k2 | fitness | +0.0004 | 132 | 0.506 |
| gnn_v3c_ts | gnn_v3c_k2 | simplicity | -0.0021 | 132 | 0.598 |
| gnn_v3c_ts | gnn_v3c_k2 | generalization | -0.0018 | 132 | 0.625 |
| gnn_v3c_ts | gnn_v3c_k2 | full_objective | -0.0022 | 132 | 0.734 |
| gnn_v3c_k3 | gnn_v3c_k2 | f1 | +0.0006 | 132 | 0.120 |
| gnn_v3c_k3 | gnn_v3c_k2 | precision | +0.0006 | 132 | 0.128 |
| gnn_v3c_k3 | gnn_v3c_k2 | fitness | +0.0006 | 132 | 0.492 |
| gnn_v3c_k3 | gnn_v3c_k2 | simplicity | -0.0081 | 132 | 0.044 |
| gnn_v3c_k3 | gnn_v3c_k2 | generalization | -0.0023 | 132 | 0.136 |
| gnn_v3c_k3 | gnn_v3c_k2 | full_objective | +0.0291 | 132 | 0.216 |

### gnn_v3c against gnn_v2_full, per log (same seed; wins / losses = pairs where gnn_v3c is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0013 | 9 / 13 | 0.276 | -0.0211 | 13 / 9 | 0.849 |
| BPIC15_2f | 22 | +0.0029 | 15 / 7 | 0.105 | +0.1784 | 16 / 6 | 0.074 |
| BPIC15_4f | 22 | -0.0005 | 12 / 10 | 1.000 | -0.0167 | 13 / 9 | 0.858 |
| BPIC15_5f | 22 | -0.0033 | 10 / 12 | 0.483 | -0.1422 | 11 / 11 | 0.633 |
| Receipt | 22 | +0.0070 | 14 / 8 | 0.054 | +0.3067 | 11 / 11 | 0.290 |
| HospBilling | 22 | -0.0003 | 9 / 13 | 0.353 | +0.0095 | 13 / 9 | 0.824 |

### gnn_v3c_ts against gnn_v2_full, per log (same seed; wins / losses = pairs where gnn_v3c_ts is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0011 | 13 / 9 | 0.799 | +0.0805 | 14 / 8 | 0.406 |
| BPIC15_2f | 22 | +0.0050 | 18 / 4 | 0.002 | +0.2559 | 16 / 6 | 0.005 |
| BPIC15_4f | 22 | -0.0014 | 9 / 13 | 0.235 | -0.0549 | 11 / 11 | 0.849 |
| BPIC15_5f | 22 | -0.0036 | 10 / 12 | 0.524 | -0.1518 | 11 / 11 | 0.750 |
| Receipt | 22 | +0.0092 | 18 / 4 | 0.006 | +0.6979 | 16 / 6 | 0.009 |
| HospBilling | 22 | +0.0005 | 15 / 7 | 0.147 | +0.0821 | 12 / 10 | 0.321 |

### gnn_v3c_k2 against gnn_v2_full, per log (same seed; wins / losses = pairs where gnn_v3c_k2 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0006 | 11 / 11 | 0.874 | -0.0250 | 9 / 13 | 0.702 |
| BPIC15_2f | 22 | +0.0026 | 14 / 8 | 0.321 | +0.1494 | 14 / 8 | 0.235 |
| BPIC15_4f | 22 | -0.0011 | 10 / 12 | 0.406 | -0.0224 | 10 / 12 | 0.897 |
| BPIC15_5f | 22 | -0.0006 | 12 / 10 | 0.899 | -0.0052 | 11 / 11 | 1.000 |
| Receipt | 22 | +0.0090 | 18 / 4 | 0.004 | +0.6491 | 14 / 8 | 0.042 |
| HospBilling | 22 | +0.0007 | 14 / 8 | 0.105 | +0.1770 | 16 / 6 | 0.016 |

### gnn_v3c_k3 against gnn_v2_full, per log (same seed; wins / losses = pairs where gnn_v3c_k3 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0005 | 10 / 12 | 0.799 | +0.0082 | 10 / 12 | 0.924 |
| BPIC15_2f | 22 | +0.0057 | 15 / 7 | 0.023 | +0.3363 | 14 / 8 | 0.021 |
| BPIC15_4f | 22 | +0.0006 | 14 / 8 | 0.610 | +0.0498 | 13 / 9 | 0.545 |
| BPIC15_5f | 22 | +0.0037 | 14 / 8 | 0.105 | +0.2619 | 16 / 6 | 0.068 |
| Receipt | 22 | +0.0043 | 16 / 6 | 0.156 | +0.4028 | 12 / 10 | 0.337 |
| HospBilling | 22 | +0.0000 | 10 / 12 | 1.000 | +0.0386 | 10 / 12 | 0.633 |

### gnn_v3c_ts against gnn_v3c, per log (same seed; wins / losses = pairs where gnn_v3c_ts is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0024 | 13 / 9 | 0.337 | +0.1016 | 12 / 10 | 0.874 |
| BPIC15_2f | 22 | +0.0021 | 13 / 9 | 0.443 | +0.0775 | 13 / 9 | 0.588 |
| BPIC15_4f | 22 | -0.0008 | 8 / 14 | 0.337 | -0.0382 | 12 / 10 | 0.924 |
| BPIC15_5f | 22 | -0.0003 | 11 / 11 | 0.975 | -0.0096 | 12 / 10 | 0.849 |
| Receipt | 22 | +0.0023 | 13 / 9 | 0.443 | +0.3913 | 15 / 7 | 0.147 |
| HospBilling | 22 | +0.0008 | 16 / 6 | 0.059 | +0.0725 | 11 / 11 | 0.524 |

### gnn_v3c_ts against gnn_v3c_k2, per log (same seed; wins / losses = pairs where gnn_v3c_ts is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0017 | 15 / 7 | 0.353 | +0.1055 | 13 / 9 | 0.353 |
| BPIC15_2f | 22 | +0.0024 | 14 / 8 | 0.321 | +0.1065 | 14 / 8 | 0.353 |
| BPIC15_4f | 22 | -0.0003 | 13 / 9 | 0.849 | -0.0325 | 15 / 7 | 0.290 |
| BPIC15_5f | 22 | -0.0031 | 10 / 12 | 0.610 | -0.1465 | 11 / 11 | 0.750 |
| Receipt | 22 | +0.0002 | 6 / 16 | 0.524 | +0.0488 | 12 / 10 | 0.799 |
| HospBilling | 22 | -0.0002 | 12 / 10 | 0.726 | -0.0949 | 8 / 14 | 0.046 |

### gnn_v3c_k3 against gnn_v3c_k2, per log (same seed; wins / losses = pairs where gnn_v3c_k3 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0001 | 10 / 12 | 1.000 | +0.0332 | 10 / 12 | 1.000 |
| BPIC15_2f | 22 | +0.0031 | 14 / 8 | 0.079 | +0.1869 | 13 / 9 | 0.187 |
| BPIC15_4f | 22 | +0.0017 | 12 / 10 | 0.137 | +0.0722 | 15 / 7 | 0.098 |
| BPIC15_5f | 22 | +0.0043 | 14 / 7 | 0.085 | +0.2671 | 15 / 7 | 0.059 |
| Receipt | 22 | -0.0048 | 13 / 9 | 0.726 | -0.2464 | 13 / 9 | 0.899 |
| HospBilling | 22 | -0.0007 | 6 / 16 | 0.068 | -0.1384 | 7 / 15 | 0.042 |

## Mean rank on mean F1 over 6 logs (1 = best)

- gnn_v2_full: GNN v2 + final choice on the full log: 3.33
- gnn_v3c: GNN v2 + A + adaptive number of mutations: 3.83
- gnn_v3c_ts: GNN v2 + A + adaptive mutations (Thompson sampling): 2.67
- gnn_v3c_k2: GNN v2 + A, always two mutations: 3.00
- gnn_v3c_k3: GNN v2 + A, always three mutations: 2.17
- Friedman test over the logs: p = 0.424

## Variants kept per log

| Log | gnn_v2_full: GNN v2 + final choice on the full log | gnn_v3c: GNN v2 + A + adaptive number of mutations | gnn_v3c_ts: GNN v2 + A + adaptive mutations (Thompson sampling) | gnn_v3c_k2: GNN v2 + A, always two mutations | gnn_v3c_k3: GNN v2 + A, always three mutations |
|---|---|---|---|---|---|
| BPIC15_1f | 33 | 33 | 33 | 33 | 33 |
| BPIC15_2f | 27 | 27 | 27 | 27 | 27 |
| BPIC15_4f | 33 | 33 | 33 | 33 | 33 |
| BPIC15_5f | 31 | 31 | 31 | 31 | 31 |
| Receipt | 20 | 20 | 20 | 20 | 20 |
| HospBilling | 18 | 18 | 18 | 18 | 18 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | gnn_v2_full: GNN v2 + final choice on the full log | gnn_v3c: GNN v2 + A + adaptive number of mutations | gnn_v3c_ts: GNN v2 + A + adaptive mutations (Thompson sampling) | gnn_v3c_k2: GNN v2 + A, always two mutations | gnn_v3c_k3: GNN v2 + A, always three mutations |
|---|---|---|---|---|---|
| BPIC15_1f | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 |
| BPIC15_2f | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 |
| BPIC15_4f | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 |
| BPIC15_5f | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 |
| Receipt | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 |
| HospBilling | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 |
