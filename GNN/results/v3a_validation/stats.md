# Validation of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | gnn_detail_joint | final_selection | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gnn_v2b2 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  |  |  |  |  |  |  |
| gnn_v2_joint | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 | 1 |  |  |  |  |  |  |
| gnn_v2_full | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full |  |  |  |  |  |
| gnn_v3a | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 | 1 | full |  |  |  |  |  |
| baseline | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| baseline_full | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  | full |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| gnn_v2_joint | gnn_v2b2 | f1 | -0.0079 | 132 | 0.364 |
| gnn_v2_joint | gnn_v2b2 | precision | -0.0117 | 132 | 0.360 |
| gnn_v2_joint | gnn_v2b2 | fitness | -0.0003 | 132 | 0.559 |
| gnn_v2_joint | gnn_v2b2 | simplicity | -0.0109 | 132 | 0.025 |
| gnn_v2_joint | gnn_v2b2 | generalization | -0.0044 | 132 | 0.029 |
| gnn_v2_joint | gnn_v2b2 | full_objective | +0.0333 | 132 | 0.744 |
| gnn_v2_full | gnn_v2b2 | f1 | +0.0125 | 132 | 0.632 |
| gnn_v2_full | gnn_v2b2 | precision | +0.0139 | 132 | 0.970 |
| gnn_v2_full | gnn_v2b2 | fitness | -0.0004 | 132 | 0.967 |
| gnn_v2_full | gnn_v2b2 | simplicity | +0.0037 | 132 | 0.209 |
| gnn_v2_full | gnn_v2b2 | generalization | +0.0004 | 132 | 0.398 |
| gnn_v2_full | gnn_v2b2 | full_objective | +0.3992 | 132 | 0.414 |
| gnn_v3a | gnn_v2b2 | f1 | +0.0047 | 132 | 0.694 |
| gnn_v3a | gnn_v2b2 | precision | +0.0019 | 132 | 0.680 |
| gnn_v3a | gnn_v2b2 | fitness | -0.0011 | 132 | 0.227 |
| gnn_v3a | gnn_v2b2 | simplicity | -0.0016 | 132 | 0.905 |
| gnn_v3a | gnn_v2b2 | generalization | -0.0023 | 132 | 0.006 |
| gnn_v3a | gnn_v2b2 | full_objective | +0.4395 | 132 | 0.468 |
| baseline | gnn_v2b2 | f1 | -0.0201 | 132 | 0.000 |
| baseline | gnn_v2b2 | precision | -0.0328 | 132 | 0.000 |
| baseline | gnn_v2b2 | fitness | -0.0111 | 132 | 0.000 |
| baseline | gnn_v2b2 | simplicity | +0.0480 | 132 | 0.000 |
| baseline | gnn_v2b2 | generalization | -0.0095 | 132 | 0.000 |
| baseline | gnn_v2b2 | full_objective | -2.3207 | 132 | 0.000 |
| baseline_full | gnn_v2b2 | f1 | -0.0199 | 132 | 0.000 |
| baseline_full | gnn_v2b2 | precision | -0.0321 | 132 | 0.000 |
| baseline_full | gnn_v2b2 | fitness | -0.0108 | 132 | 0.000 |
| baseline_full | gnn_v2b2 | simplicity | +0.0475 | 132 | 0.000 |
| baseline_full | gnn_v2b2 | generalization | -0.0103 | 132 | 0.000 |
| baseline_full | gnn_v2b2 | full_objective | -2.2611 | 132 | 0.000 |
| baseline_full | baseline | f1 | +0.0002 | 132 | 0.198 |
| baseline_full | baseline | precision | +0.0007 | 132 | 0.077 |
| baseline_full | baseline | fitness | +0.0004 | 132 | 0.875 |
| baseline_full | baseline | simplicity | -0.0005 | 132 | 0.621 |
| baseline_full | baseline | generalization | -0.0008 | 132 | 0.472 |
| baseline_full | baseline | full_objective | +0.0596 | 132 | 0.177 |
| gnn_v3a | gnn_v2_joint | f1 | +0.0127 | 132 | 0.021 |
| gnn_v3a | gnn_v2_joint | precision | +0.0136 | 132 | 0.425 |
| gnn_v3a | gnn_v2_joint | fitness | -0.0007 | 132 | 0.399 |
| gnn_v3a | gnn_v2_joint | simplicity | +0.0093 | 132 | 0.478 |
| gnn_v3a | gnn_v2_joint | generalization | +0.0021 | 132 | 0.394 |
| gnn_v3a | gnn_v2_joint | full_objective | +0.4062 | 132 | 0.974 |
| gnn_v3a | gnn_v2_full | f1 | -0.0078 | 132 | 0.640 |
| gnn_v3a | gnn_v2_full | precision | -0.0120 | 132 | 0.921 |
| gnn_v3a | gnn_v2_full | fitness | -0.0006 | 132 | 0.339 |
| gnn_v3a | gnn_v2_full | simplicity | -0.0053 | 132 | 0.092 |
| gnn_v3a | gnn_v2_full | generalization | -0.0027 | 132 | 0.037 |
| gnn_v3a | gnn_v2_full | full_objective | +0.0403 | 132 | 0.526 |
| gnn_v3a | baseline_full | f1 | +0.0246 | 132 | 0.000 |
| gnn_v3a | baseline_full | precision | +0.0339 | 132 | 0.000 |
| gnn_v3a | baseline_full | fitness | +0.0097 | 132 | 0.000 |
| gnn_v3a | baseline_full | simplicity | -0.0491 | 132 | 0.000 |
| gnn_v3a | baseline_full | generalization | +0.0080 | 132 | 0.000 |
| gnn_v3a | baseline_full | full_objective | +2.7005 | 132 | 0.000 |

### gnn_v2_joint against gnn_v2b2, per log (same seed; wins / losses = pairs where gnn_v2_joint is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0280 | 15 / 7 | 0.105 | -0.6078 | 17 / 5 | 0.063 |
| BPIC15_2f | 22 | +0.0382 | 12 / 10 | 0.305 | +1.2730 | 12 / 10 | 0.443 |
| BPIC15_4f | 22 | -0.0004 | 12 / 10 | 0.610 | -0.0397 | 13 / 9 | 0.899 |
| BPIC15_5f | 22 | +0.0010 | 14 / 8 | 0.566 | +0.0757 | 13 / 9 | 0.633 |
| Receipt | 22 | -0.0578 | 8 / 14 | 0.113 | -0.3636 | 8 / 14 | 0.187 |
| HospBilling | 22 | -0.0007 | 9 / 13 | 0.305 | -0.1378 | 6 / 16 | 0.046 |

### gnn_v2_full against gnn_v2b2, per log (same seed; wins / losses = pairs where gnn_v2_full is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0427 | 14 / 8 | 0.337 | +1.4721 | 14 / 8 | 0.129 |
| BPIC15_2f | 22 | +0.0336 | 7 / 15 | 0.248 | +1.0219 | 9 / 13 | 0.290 |
| BPIC15_4f | 22 | -0.0005 | 11 / 11 | 0.610 | -0.0521 | 11 / 11 | 0.949 |
| BPIC15_5f | 22 | -0.0022 | 11 / 11 | 0.799 | -0.1032 | 12 / 10 | 0.899 |
| Receipt | 22 | +0.0015 | 13 / 7 | 0.279 | +0.1636 | 14 / 6 | 0.079 |
| HospBilling | 22 | -0.0000 | 11 / 8 | 0.421 | -0.1070 | 11 / 8 | 0.872 |

### gnn_v3a against gnn_v2b2, per log (same seed; wins / losses = pairs where gnn_v3a is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0467 | 14 / 8 | 0.079 | +1.7095 | 16 / 6 | 0.019 |
| BPIC15_2f | 22 | +0.0352 | 12 / 10 | 0.750 | +1.1234 | 11 / 10 | 0.741 |
| BPIC15_4f | 22 | +0.0015 | 15 / 7 | 0.262 | +0.0749 | 12 / 10 | 0.503 |
| BPIC15_5f | 22 | -0.0052 | 10 / 12 | 0.198 | -0.2689 | 8 / 14 | 0.198 |
| Receipt | 22 | -0.0492 | 7 / 15 | 0.121 | +0.0018 | 10 / 12 | 0.949 |
| HospBilling | 22 | -0.0007 | 10 / 12 | 0.235 | -0.0039 | 11 / 11 | 1.000 |

### baseline against gnn_v2b2, per log (same seed; wins / losses = pairs where baseline is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0356 | 8 / 14 | 0.388 | +0.9713 | 8 / 14 | 0.388 |
| BPIC15_2f | 22 | -0.1063 | 1 / 21 | 0.000 | -10.9743 | 1 / 21 | 0.000 |
| BPIC15_4f | 22 | -0.0212 | 6 / 16 | 0.004 | -1.1459 | 4 / 18 | 0.001 |
| BPIC15_5f | 22 | -0.0105 | 8 / 14 | 0.276 | -1.1959 | 5 / 17 | 0.042 |
| Receipt | 22 | -0.0137 | 3 / 19 | 0.002 | -1.2052 | 7 / 15 | 0.004 |
| HospBilling | 22 | -0.0045 | 10 / 12 | 0.210 | -0.3741 | 8 / 14 | 0.054 |

### baseline_full against gnn_v2b2, per log (same seed; wins / losses = pairs where baseline_full is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0377 | 10 / 12 | 0.702 | +0.8761 | 8 / 14 | 0.198 |
| BPIC15_2f | 22 | -0.0952 | 2 / 20 | 0.000 | -10.6533 | 1 / 21 | 0.000 |
| BPIC15_4f | 22 | -0.0428 | 5 / 17 | 0.002 | -2.1838 | 4 / 18 | 0.001 |
| BPIC15_5f | 22 | -0.0120 | 10 / 12 | 0.874 | -0.8920 | 9 / 13 | 0.290 |
| Receipt | 22 | -0.0055 | 7 / 15 | 0.121 | -0.6044 | 9 / 13 | 0.129 |
| HospBilling | 22 | -0.0017 | 10 / 12 | 1.000 | -0.1090 | 10 / 12 | 0.726 |

### baseline_full against baseline, per log (same seed; wins / losses = pairs where baseline_full is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0021 | 13 / 9 | 0.262 | -0.0952 | 10 / 12 | 0.775 |
| BPIC15_2f | 22 | +0.0111 | 9 / 13 | 0.388 | +0.3210 | 11 / 11 | 0.750 |
| BPIC15_4f | 22 | -0.0216 | 11 / 11 | 0.524 | -1.0379 | 8 / 14 | 0.262 |
| BPIC15_5f | 22 | -0.0015 | 13 / 9 | 0.463 | +0.3039 | 12 / 10 | 0.337 |
| Receipt | 22 | +0.0083 | 15 / 6 | 0.039 | +0.6009 | 14 / 7 | 0.068 |
| HospBilling | 22 | +0.0029 | 13 / 8 | 0.181 | +0.2651 | 13 / 8 | 0.099 |

### gnn_v3a against gnn_v2_joint, per log (same seed; wins / losses = pairs where gnn_v3a is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0748 | 9 / 13 | 0.566 | +2.3173 | 8 / 14 | 0.610 |
| BPIC15_2f | 22 | -0.0030 | 7 / 15 | 0.054 | -0.1496 | 7 / 15 | 0.068 |
| BPIC15_4f | 22 | +0.0019 | 11 / 10 | 0.715 | +0.1146 | 12 / 9 | 0.394 |
| BPIC15_5f | 22 | -0.0062 | 3 / 18 | 0.007 | -0.3445 | 5 / 16 | 0.023 |
| Receipt | 22 | +0.0085 | 8 / 13 | 0.848 | +0.3654 | 16 / 5 | 0.014 |
| HospBilling | 22 | -0.0000 | 9 / 10 | 0.968 | +0.1340 | 11 / 8 | 0.077 |

### gnn_v3a against gnn_v2_full, per log (same seed; wins / losses = pairs where gnn_v3a is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0040 | 13 / 9 | 0.166 | +0.2374 | 14 / 8 | 0.098 |
| BPIC15_2f | 22 | +0.0016 | 15 / 7 | 0.321 | +0.1015 | 12 / 10 | 0.406 |
| BPIC15_4f | 22 | +0.0020 | 12 / 10 | 0.424 | +0.1270 | 12 / 10 | 0.545 |
| BPIC15_5f | 22 | -0.0030 | 10 / 12 | 0.463 | -0.1656 | 10 / 12 | 0.443 |
| Receipt | 22 | -0.0507 | 8 / 14 | 0.092 | -0.1618 | 10 / 12 | 0.406 |
| HospBilling | 22 | -0.0007 | 6 / 16 | 0.039 | +0.1032 | 10 / 12 | 0.726 |

### gnn_v3a against baseline_full, per log (same seed; wins / losses = pairs where gnn_v3a is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0090 | 18 / 4 | 0.001 | +0.8334 | 18 / 4 | 0.000 |
| BPIC15_2f | 22 | +0.1304 | 22 / 0 | 0.000 | +11.7767 | 22 / 0 | 0.000 |
| BPIC15_4f | 22 | +0.0443 | 17 / 5 | 0.005 | +2.2587 | 18 / 4 | 0.001 |
| BPIC15_5f | 22 | +0.0068 | 9 / 13 | 0.524 | +0.6231 | 13 / 9 | 0.775 |
| Receipt | 22 | -0.0438 | 11 / 11 | 0.566 | +0.6061 | 16 / 6 | 0.050 |
| HospBilling | 22 | +0.0010 | 8 / 14 | 0.176 | +0.1051 | 10 / 12 | 0.750 |

## Mean rank on mean F1 over 6 logs (1 = best)

- gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2): 2.67
- gnn_v2_joint: GNN v2 + joint choice of action and details: 3.33
- gnn_v2_full: GNN v2 + final choice on the full log: 2.50
- gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log: 2.83
- baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 5.00
- baseline_full: baseline + final choice on the full log: 4.67
- Friedman test over the logs: p = 0.078

## Variants kept per log

| Log | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | gnn_v2_joint: GNN v2 + joint choice of action and details | gnn_v2_full: GNN v2 + final choice on the full log | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | baseline_full: baseline + final choice on the full log |
|---|---|---|---|---|---|---|
| BPIC15_1f | 33 | 33 | 33 | 33 | 33 | 33 |
| BPIC15_2f | 27 | 27 | 27 | 27 | 27 | 27 |
| BPIC15_4f | 33 | 33 | 33 | 33 | 33 | 33 |
| BPIC15_5f | 31 | 31 | 31 | 31 | 31 | 31 |
| Receipt | 20 | 20 | 20 | 20 | 20 | 20 |
| HospBilling | 18 | 18 | 18 | 18 | 18 | 18 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | gnn_v2_joint: GNN v2 + joint choice of action and details | gnn_v2_full: GNN v2 + final choice on the full log | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | baseline_full: baseline + final choice on the full log |
|---|---|---|---|---|---|---|
| BPIC15_1f | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 |
| BPIC15_2f | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 |
| BPIC15_4f | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 |
| BPIC15_5f | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 |
| Receipt | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 |
| HospBilling | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 |
