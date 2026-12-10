# Validation of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | gnn_detail_joint | final_selection | mutation_count | gnn_step_model | gnn_step_detail_model | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gnn_v3c_k2 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 |  |  |  |  |  |  |  |
| gnn_v3d | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v3d_tree/weights.npz | GNN/models/v3d/weights.npz |  |  |  |  |  |
| gnn_v3d_action | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v3d_tree/weights.npz | GNN/models/v2b2/weights.npz |  |  |  |  |  |
| gnn_v3d_detail | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v1d_tree/weights.npz | GNN/models/v3d/weights.npz |  |  |  |  |  |
| gnn_v2_full | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full |  |  |  |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| gnn_v3d | gnn_v3c_k2 | f1 | -0.0022 | 132 | 0.002 |
| gnn_v3d | gnn_v3c_k2 | precision | -0.0037 | 132 | 0.003 |
| gnn_v3d | gnn_v3c_k2 | fitness | -0.0006 | 132 | 0.958 |
| gnn_v3d | gnn_v3c_k2 | simplicity | -0.0016 | 132 | 0.415 |
| gnn_v3d | gnn_v3c_k2 | generalization | +0.0073 | 132 | 0.000 |
| gnn_v3d | gnn_v3c_k2 | full_objective | -0.1195 | 132 | 0.014 |
| gnn_v3d_action | gnn_v3c_k2 | f1 | -0.0014 | 132 | 0.042 |
| gnn_v3d_action | gnn_v3c_k2 | precision | -0.0014 | 132 | 0.038 |
| gnn_v3d_action | gnn_v3c_k2 | fitness | -0.0014 | 132 | 0.768 |
| gnn_v3d_action | gnn_v3c_k2 | simplicity | -0.0019 | 132 | 0.239 |
| gnn_v3d_action | gnn_v3c_k2 | generalization | +0.0049 | 132 | 0.000 |
| gnn_v3d_action | gnn_v3c_k2 | full_objective | -0.1119 | 132 | 0.007 |
| gnn_v3d_detail | gnn_v3c_k2 | f1 | +0.0019 | 132 | 0.169 |
| gnn_v3d_detail | gnn_v3c_k2 | precision | +0.0027 | 132 | 0.230 |
| gnn_v3d_detail | gnn_v3c_k2 | fitness | +0.0010 | 132 | 0.600 |
| gnn_v3d_detail | gnn_v3c_k2 | simplicity | +0.0020 | 132 | 0.650 |
| gnn_v3d_detail | gnn_v3c_k2 | generalization | +0.0032 | 132 | 0.037 |
| gnn_v3d_detail | gnn_v3c_k2 | full_objective | +0.1865 | 132 | 0.015 |
| gnn_v2_full | gnn_v3c_k2 | f1 | -0.0030 | 132 | 0.000 |
| gnn_v2_full | gnn_v3c_k2 | precision | -0.0037 | 132 | 0.005 |
| gnn_v2_full | gnn_v3c_k2 | fitness | -0.0022 | 132 | 0.000 |
| gnn_v2_full | gnn_v3c_k2 | simplicity | +0.0029 | 132 | 0.395 |
| gnn_v2_full | gnn_v3c_k2 | generalization | -0.0047 | 132 | 0.376 |
| gnn_v2_full | gnn_v3c_k2 | full_objective | -0.2380 | 132 | 0.000 |
| gnn_v3d | gnn_v2_full | f1 | +0.0008 | 132 | 0.489 |
| gnn_v3d | gnn_v2_full | precision | +0.0001 | 132 | 0.962 |
| gnn_v3d | gnn_v2_full | fitness | +0.0015 | 132 | 0.002 |
| gnn_v3d | gnn_v2_full | simplicity | -0.0045 | 132 | 0.286 |
| gnn_v3d | gnn_v2_full | generalization | +0.0121 | 132 | 0.000 |
| gnn_v3d | gnn_v2_full | full_objective | +0.1185 | 132 | 0.123 |

### gnn_v3d against gnn_v3c_k2, per log (same seed; wins / losses = pairs where gnn_v3d is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0042 | 1 / 21 | 0.000 | -0.1995 | 9 / 13 | 0.039 |
| BPIC15_2f | 22 | -0.0025 | 9 / 13 | 0.156 | -0.1093 | 7 / 14 | 0.092 |
| BPIC15_4f | 22 | -0.0006 | 9 / 13 | 0.566 | +0.0355 | 12 / 10 | 0.874 |
| BPIC15_5f | 22 | -0.0097 | 4 / 18 | 0.002 | -0.5774 | 6 / 16 | 0.009 |
| Receipt | 22 | +0.0039 | 13 / 9 | 0.276 | +0.2014 | 12 / 10 | 0.276 |
| HospBilling | 22 | -0.0001 | 12 / 10 | 0.726 | -0.0674 | 11 / 11 | 0.399 |

### gnn_v3d_action against gnn_v3c_k2, per log (same seed; wins / losses = pairs where gnn_v3d_action is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0075 | 5 / 17 | 0.003 | -0.3537 | 6 / 16 | 0.021 |
| BPIC15_2f | 22 | +0.0011 | 12 / 10 | 0.775 | +0.1207 | 9 / 13 | 0.899 |
| BPIC15_4f | 22 | -0.0005 | 9 / 13 | 0.610 | +0.0103 | 8 / 14 | 0.113 |
| BPIC15_5f | 22 | -0.0004 | 8 / 14 | 0.424 | -0.0786 | 8 / 14 | 0.353 |
| Receipt | 22 | -0.0019 | 9 / 13 | 0.337 | -0.2926 | 8 / 14 | 0.290 |
| HospBilling | 22 | +0.0007 | 14 / 8 | 0.113 | -0.0777 | 9 / 13 | 0.276 |

### gnn_v3d_detail against gnn_v3c_k2, per log (same seed; wins / losses = pairs where gnn_v3d_detail is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0022 | 9 / 13 | 0.566 | +0.1238 | 12 / 10 | 0.235 |
| BPIC15_2f | 22 | +0.0004 | 11 / 11 | 0.874 | +0.0732 | 11 / 11 | 0.566 |
| BPIC15_4f | 22 | +0.0022 | 11 / 11 | 0.524 | +0.1456 | 12 / 10 | 0.406 |
| BPIC15_5f | 22 | -0.0035 | 11 / 11 | 0.633 | -0.1758 | 13 / 9 | 0.775 |
| Receipt | 22 | +0.0103 | 16 / 6 | 0.010 | +0.8343 | 15 / 7 | 0.014 |
| HospBilling | 22 | -0.0003 | 12 / 10 | 0.702 | +0.1177 | 13 / 9 | 0.166 |

### gnn_v2_full against gnn_v3c_k2, per log (same seed; wins / losses = pairs where gnn_v2_full is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0101 | 5 / 17 | 0.006 | -0.5810 | 4 / 18 | 0.003 |
| BPIC15_2f | 22 | -0.0031 | 6 / 16 | 0.017 | -0.1747 | 6 / 16 | 0.050 |
| BPIC15_4f | 22 | -0.0003 | 11 / 11 | 1.000 | +0.0041 | 14 / 8 | 0.548 |
| BPIC15_5f | 22 | -0.0033 | 7 / 15 | 0.137 | -0.2488 | 7 / 15 | 0.063 |
| Receipt | 22 | -0.0010 | 7 / 15 | 0.187 | -0.2866 | 7 / 15 | 0.147 |
| HospBilling | 22 | -0.0003 | 11 / 11 | 0.524 | -0.1408 | 9 / 13 | 0.187 |

### gnn_v3d against gnn_v2_full, per log (same seed; wins / losses = pairs where gnn_v3d is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0059 | 13 / 8 | 0.073 | +0.3814 | 16 / 6 | 0.017 |
| BPIC15_2f | 22 | +0.0006 | 11 / 11 | 0.775 | +0.0654 | 9 / 13 | 0.750 |
| BPIC15_4f | 22 | -0.0003 | 9 / 13 | 0.443 | +0.0314 | 10 / 12 | 0.697 |
| BPIC15_5f | 22 | -0.0064 | 9 / 13 | 0.210 | -0.3286 | 10 / 12 | 0.371 |
| Receipt | 22 | +0.0049 | 14 / 8 | 0.156 | +0.4881 | 14 / 8 | 0.198 |
| HospBilling | 22 | +0.0002 | 10 / 12 | 0.679 | +0.0733 | 13 / 9 | 0.463 |

## Mean rank on mean F1 over 6 logs (1 = best)

- gnn_v3c_k2: GNN v2 + A, always two mutations: 2.17
- gnn_v3d: GNN v3d: always two, second-step models: 3.67
- gnn_v3d_action: GNN v3d, only the second-step action model: 2.83
- gnn_v3d_detail: GNN v3d, only the second-step detail model: 2.33
- gnn_v2_full: GNN v2 + final choice on the full log: 4.00
- Friedman test over the logs: p = 0.180

## Variants kept per log

| Log | gnn_v3c_k2: GNN v2 + A, always two mutations | gnn_v3d: GNN v3d: always two, second-step models | gnn_v3d_action: GNN v3d, only the second-step action model | gnn_v3d_detail: GNN v3d, only the second-step detail model | gnn_v2_full: GNN v2 + final choice on the full log |
|---|---|---|---|---|---|
| BPIC15_1f | 33 | 33 | 33 | 33 | 33 |
| BPIC15_2f | 27 | 27 | 27 | 27 | 27 |
| BPIC15_4f | 33 | 33 | 33 | 33 | 33 |
| BPIC15_5f | 31 | 31 | 31 | 31 | 31 |
| Receipt | 20 | 20 | 20 | 20 | 20 |
| HospBilling | 18 | 18 | 18 | 18 | 18 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | gnn_v3c_k2: GNN v2 + A, always two mutations | gnn_v3d: GNN v3d: always two, second-step models | gnn_v3d_action: GNN v3d, only the second-step action model | gnn_v3d_detail: GNN v3d, only the second-step detail model | gnn_v2_full: GNN v2 + final choice on the full log |
|---|---|---|---|---|---|
| BPIC15_1f | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 |
| BPIC15_2f | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 |
| BPIC15_4f | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 |
| BPIC15_5f | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 |
| Receipt | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 |
| HospBilling | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 |
