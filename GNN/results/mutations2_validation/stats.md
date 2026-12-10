# Validation of tuned settings

The versions are compared first on full_objective, GTM's objective of the final tree on the full log, which every run has; F1 and pm4py's other metrics only over the runs whose metrics finished within the time limit per metric (43 runs without them: see the end).

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | gnn_detail_joint | final_selection | mutation_count | gnn_step_model | gnn_step_detail_model | evaluation | mutations | type_choice | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  | full |  |  |  | fast |  |  |  |  |  |  |  |
| optional | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  | full |  |  |  | fast | optional,subtree_loop | uniform |  |  |  |  |  |
| order | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  | full |  |  |  | fast | keep_order,reorder,move_position | uniform |  |  |  |  |  |
| all | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  | full |  |  |  | fast | all | uniform |  |  |  |  |  |
| adaptive | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  | full |  |  |  | fast |  | thompson |  |  |  |  |  |
| all_adaptive | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  | full |  |  |  | fast | all | thompson |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s per run: each run without a time limit stopped at 60 s, the tree it had then; stagnation limit 50)

Wins / losses: pairs where the version is higher / lower (full objective: by more than 0.05, the gain GTM counts as better).

| Version | Against | Metric | Mean difference | Pairs | Wins / losses | p (Wilcoxon) |
|---|---|---|---|---|---|---|
| optional | base | full_objective | +0.0560 | 154 | 71 / 68 | 0.571 |
| optional | base | f1 | -0.0034 | 146 | 78 / 68 | 0.387 |
| optional | base | precision | -0.0079 | 146 | 65 / 57 | 0.671 |
| optional | base | fitness | +0.0035 | 146 | 85 / 61 | 0.043 |
| optional | base | simplicity | -0.0029 | 146 | 73 / 70 | 0.668 |
| optional | base | generalization | -0.0026 | 146 | 74 / 72 | 0.246 |
| order | base | full_objective | +0.7077 | 154 | 79 / 64 | 0.091 |
| order | base | f1 | +0.0057 | 145 | 73 / 72 | 0.388 |
| order | base | precision | +0.0072 | 145 | 63 / 50 | 0.422 |
| order | base | fitness | +0.0020 | 145 | 77 / 68 | 0.389 |
| order | base | simplicity | -0.0023 | 145 | 72 / 69 | 0.687 |
| order | base | generalization | +0.0019 | 145 | 81 / 64 | 0.282 |
| all | base | full_objective | +0.5064 | 154 | 74 / 64 | 0.153 |
| all | base | f1 | +0.0082 | 143 | 74 / 69 | 0.144 |
| all | base | precision | +0.0115 | 143 | 64 / 48 | 0.075 |
| all | base | fitness | +0.0029 | 143 | 71 / 72 | 0.265 |
| all | base | simplicity | -0.0013 | 143 | 65 / 74 | 0.378 |
| all | base | generalization | -0.0006 | 143 | 72 / 71 | 0.606 |
| adaptive | base | full_objective | +0.5028 | 154 | 72 / 68 | 0.271 |
| adaptive | base | f1 | +0.0044 | 147 | 79 / 68 | 0.464 |
| adaptive | base | precision | +0.0046 | 147 | 65 / 56 | 0.514 |
| adaptive | base | fitness | +0.0025 | 147 | 84 / 63 | 0.072 |
| adaptive | base | simplicity | -0.0106 | 147 | 67 / 77 | 0.115 |
| adaptive | base | generalization | +0.0029 | 147 | 71 / 76 | 0.351 |
| all_adaptive | base | full_objective | +0.5057 | 154 | 77 / 70 | 0.116 |
| all_adaptive | base | f1 | +0.0084 | 138 | 78 / 60 | 0.019 |
| all_adaptive | base | precision | +0.0116 | 138 | 67 / 50 | 0.030 |
| all_adaptive | base | fitness | +0.0028 | 138 | 77 / 61 | 0.018 |
| all_adaptive | base | simplicity | +0.0076 | 138 | 77 / 60 | 0.265 |
| all_adaptive | base | generalization | -0.0043 | 138 | 63 / 75 | 0.062 |
| all | optional | full_objective | +0.4504 | 154 | 74 / 65 | 0.316 |
| all | optional | f1 | +0.0137 | 143 | 71 / 72 | 0.194 |
| all | optional | precision | +0.0230 | 143 | 66 / 51 | 0.047 |
| all | optional | fitness | -0.0006 | 143 | 62 / 81 | 0.297 |
| all | optional | simplicity | -0.0004 | 143 | 76 / 66 | 0.494 |
| all | optional | generalization | +0.0020 | 143 | 81 / 62 | 0.169 |
| all | order | full_objective | -0.2013 | 154 | 66 / 74 | 0.641 |
| all | order | f1 | +0.0029 | 141 | 78 / 63 | 0.197 |
| all | order | precision | +0.0051 | 141 | 60 / 51 | 0.307 |
| all | order | fitness | +0.0010 | 141 | 74 / 67 | 0.565 |
| all | order | simplicity | -0.0011 | 141 | 76 / 64 | 0.675 |
| all | order | generalization | -0.0022 | 141 | 66 / 75 | 0.241 |
| all_adaptive | all | full_objective | -0.0007 | 154 | 73 / 69 | 0.912 |
| all_adaptive | all | f1 | -0.0005 | 135 | 70 / 65 | 0.707 |
| all_adaptive | all | precision | -0.0010 | 135 | 55 / 52 | 0.739 |
| all_adaptive | all | fitness | -0.0001 | 135 | 74 / 61 | 0.748 |
| all_adaptive | all | simplicity | +0.0069 | 135 | 68 / 64 | 0.286 |
| all_adaptive | all | generalization | -0.0037 | 135 | 65 / 70 | 0.225 |

### optional against base, per log (same seed; wins / losses = pairs where optional is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0950 | 11 / 9 | 0.610 | 22 | +0.0020 | 11 / 11 | 0.483 |
| BPIC15_2f | 22 | +0.9709 | 12 / 9 | 0.726 | 14 | +0.0170 | 8 / 6 | 0.626 |
| BPIC15_3f | 22 | -1.6825 | 9 / 12 | 0.166 | 22 | -0.0355 | 10 / 12 | 0.156 |
| BPIC15_4f | 22 | -0.3375 | 9 / 9 | 0.679 | 22 | -0.0068 | 10 / 12 | 0.545 |
| BPIC15_5f | 22 | +0.1515 | 7 / 12 | 0.610 | 22 | +0.0035 | 11 / 11 | 0.975 |
| Receipt | 22 | +1.2889 | 16 / 6 | 0.002 | 22 | +0.0021 | 18 / 4 | 0.013 |
| HospBilling | 22 | -0.0945 | 7 / 11 | 0.210 | 22 | +0.0014 | 10 / 12 | 0.849 |

### order against base, per log (same seed; wins / losses = pairs where order is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0771 | 10 / 11 | 0.849 | 22 | +0.0019 | 11 / 11 | 0.656 |
| BPIC15_2f | 22 | +3.3692 | 13 / 9 | 0.166 | 13 | +0.0261 | 7 / 6 | 0.787 |
| BPIC15_3f | 22 | -0.6431 | 8 / 12 | 0.503 | 22 | -0.0093 | 10 / 12 | 0.566 |
| BPIC15_4f | 22 | +0.7636 | 13 / 5 | 0.068 | 22 | +0.0146 | 12 / 10 | 0.524 |
| BPIC15_5f | 22 | +0.9572 | 10 / 8 | 0.222 | 22 | +0.0184 | 11 / 11 | 0.337 |
| Receipt | 22 | +0.3663 | 15 / 7 | 0.276 | 22 | -0.0040 | 14 / 8 | 0.524 |
| HospBilling | 22 | +0.0639 | 10 / 12 | 0.702 | 22 | +0.0003 | 8 / 14 | 0.187 |

### all against base, per log (same seed; wins / losses = pairs where all is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0849 | 11 / 7 | 0.633 | 22 | +0.0012 | 12 / 10 | 0.524 |
| BPIC15_2f | 22 | +2.0638 | 11 / 10 | 0.305 | 11 | +0.0743 | 6 / 5 | 0.123 |
| BPIC15_3f | 22 | +1.0941 | 13 / 9 | 0.290 | 22 | +0.0186 | 12 / 10 | 0.276 |
| BPIC15_4f | 22 | +0.0302 | 8 / 8 | 0.775 | 22 | +0.0004 | 11 / 11 | 0.799 |
| BPIC15_5f | 22 | +0.2799 | 9 / 10 | 0.633 | 22 | +0.0056 | 11 / 11 | 0.503 |
| Receipt | 22 | +0.0733 | 14 / 7 | 0.483 | 22 | -0.0102 | 15 / 7 | 0.337 |
| HospBilling | 22 | -0.0813 | 8 / 13 | 0.166 | 22 | +0.0002 | 7 / 15 | 0.092 |

### adaptive against base, per log (same seed; wins / losses = pairs where adaptive is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.1106 | 10 / 9 | 0.610 | 22 | +0.0009 | 11 / 11 | 0.799 |
| BPIC15_2f | 22 | +2.7276 | 12 / 9 | 0.176 | 15 | +0.0382 | 7 / 8 | 0.421 |
| BPIC15_3f | 22 | +0.9226 | 10 / 9 | 0.545 | 22 | +0.0148 | 12 / 10 | 0.588 |
| BPIC15_4f | 22 | -0.7964 | 11 / 10 | 0.975 | 22 | -0.0158 | 12 / 10 | 0.899 |
| BPIC15_5f | 22 | +0.0935 | 7 / 13 | 0.849 | 22 | +0.0019 | 12 / 10 | 0.899 |
| Receipt | 22 | +0.2630 | 10 / 12 | 0.610 | 22 | +0.0003 | 12 / 10 | 0.702 |
| HospBilling | 22 | +0.1988 | 12 / 6 | 0.262 | 22 | +0.0016 | 13 / 9 | 0.610 |

### all_adaptive against base, per log (same seed; wins / losses = pairs where all_adaptive is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.6328 | 10 / 12 | 0.799 | 22 | -0.0130 | 11 / 11 | 0.799 |
| BPIC15_2f | 22 | +2.9153 | 11 / 11 | 0.085 | 8 | +0.1157 | 5 / 3 | 0.109 |
| BPIC15_3f | 22 | -0.1561 | 10 / 12 | 0.975 | 21 | -0.0011 | 10 / 11 | 0.892 |
| BPIC15_4f | 22 | -0.0180 | 10 / 10 | 1.000 | 22 | +0.0018 | 11 / 11 | 0.849 |
| BPIC15_5f | 22 | +0.7605 | 11 / 8 | 0.337 | 21 | +0.0205 | 13 / 8 | 0.111 |
| Receipt | 22 | +0.6837 | 17 / 5 | 0.025 | 22 | +0.0029 | 18 / 4 | 0.019 |
| HospBilling | 22 | -0.0124 | 8 / 12 | 0.248 | 22 | +0.0005 | 10 / 12 | 0.176 |

### all against optional, per log (same seed; wins / losses = pairs where all is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0102 | 9 / 11 | 0.799 | 22 | -0.0008 | 11 / 11 | 0.899 |
| BPIC15_2f | 22 | +1.0928 | 11 / 10 | 0.633 | 11 | +0.0790 | 7 / 4 | 0.175 |
| BPIC15_3f | 22 | +2.7766 | 17 / 4 | 0.004 | 22 | +0.0541 | 17 / 5 | 0.004 |
| BPIC15_4f | 22 | +0.3677 | 8 / 8 | 0.975 | 22 | +0.0072 | 9 / 13 | 0.799 |
| BPIC15_5f | 22 | +0.1284 | 12 / 8 | 0.337 | 22 | +0.0022 | 12 / 10 | 0.503 |
| Receipt | 22 | -1.2156 | 7 / 14 | 0.042 | 22 | -0.0123 | 7 / 15 | 0.121 |
| HospBilling | 22 | +0.0131 | 10 / 10 | 0.899 | 22 | -0.0011 | 8 / 14 | 0.105 |

### all against order, per log (same seed; wins / losses = pairs where all is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0078 | 12 / 9 | 0.799 | 22 | -0.0007 | 13 / 9 | 0.750 |
| BPIC15_2f | 22 | -1.3054 | 8 / 13 | 0.463 | 9 | +0.0596 | 6 / 3 | 0.164 |
| BPIC15_3f | 22 | +1.7372 | 17 / 5 | 0.019 | 22 | +0.0279 | 16 / 6 | 0.079 |
| BPIC15_4f | 22 | -0.7334 | 5 / 11 | 0.248 | 22 | -0.0142 | 9 / 13 | 0.524 |
| BPIC15_5f | 22 | -0.6773 | 6 / 12 | 0.321 | 22 | -0.0127 | 10 / 12 | 0.566 |
| Receipt | 22 | -0.2931 | 9 / 13 | 0.463 | 22 | -0.0062 | 12 / 10 | 0.949 |
| HospBilling | 22 | -0.1452 | 9 / 11 | 0.305 | 22 | -0.0001 | 12 / 10 | 1.000 |

### all_adaptive against all, per log (same seed; wins / losses = pairs where all_adaptive is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.7177 | 11 / 9 | 0.899 | 22 | -0.0141 | 11 / 11 | 1.000 |
| BPIC15_2f | 22 | +0.8515 | 11 / 11 | 0.566 | 5 | +0.0416 | 4 / 1 | 0.125 |
| BPIC15_3f | 22 | -1.2502 | 9 / 12 | 0.176 | 21 | -0.0291 | 7 / 14 | 0.055 |
| BPIC15_4f | 22 | -0.0482 | 8 / 9 | 0.566 | 22 | +0.0013 | 11 / 11 | 0.799 |
| BPIC15_5f | 22 | +0.4806 | 10 / 9 | 0.503 | 21 | +0.0153 | 12 / 9 | 0.288 |
| Receipt | 22 | +0.6104 | 12 / 9 | 0.371 | 22 | +0.0131 | 13 / 9 | 0.353 |
| HospBilling | 22 | +0.0689 | 12 / 10 | 0.424 | 22 | +0.0003 | 12 / 10 | 0.545 |

## Mean rank on the mean of the full objective over 7 logs (1 = best)

- base: baseline + final choice on the full log, fast evaluation: 4.57
- optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks: 4.14
- order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position: 2.43
- all: baseline + A, fast evaluation, with all five changes to the mutations: 3.29
- adaptive: baseline + A, fast evaluation, adaptive mutation type: 3.14
- all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type: 3.43
- Friedman test over the logs: p = 0.329

## Mean rank on the mean of F1 (runs with pm4py's metrics) over 7 logs (1 = best)

- base: baseline + final choice on the full log, fast evaluation: 4.71
- optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks: 3.71
- order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position: 3.14
- all: baseline + A, fast evaluation, with all five changes to the mutations: 3.29
- adaptive: baseline + A, fast evaluation, adaptive mutation type: 3.57
- all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type: 2.57
- Friedman test over the logs: p = 0.401

## Variants kept per log

| Log | base: baseline + final choice on the full log, fast evaluation | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | all: baseline + A, fast evaluation, with all five changes to the mutations | adaptive: baseline + A, fast evaluation, adaptive mutation type | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type |
|---|---|---|---|---|---|---|
| BPIC15_1f | 33 | 33 | 33 | 33 | 33 | 33 |
| BPIC15_2f | 27 | 27 | 27 | 27 | 27 | 27 |
| BPIC15_3f | 26 | 26 | 26 | 26 | 26 | 26 |
| BPIC15_4f | 33 | 33 | 33 | 33 | 33 | 33 |
| BPIC15_5f | 31 | 31 | 31 | 31 | 31 | 31 |
| Receipt | 20 | 20 | 20 | 20 | 20 | 20 |
| HospBilling | 18 | 18 | 18 | 18 | 18 | 18 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | base: baseline + final choice on the full log, fast evaluation | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | all: baseline + A, fast evaluation, with all five changes to the mutations | adaptive: baseline + A, fast evaluation, adaptive mutation type | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type |
|---|---|---|---|---|---|---|
| BPIC15_1f | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 |
| BPIC15_2f | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 |
| BPIC15_3f | 16.1 / 24.9 | 16.1 / 24.9 | 16.1 / 24.9 | 16.1 / 24.9 | 16.1 / 24.9 | 16.1 / 24.9 |
| BPIC15_4f | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 |
| BPIC15_5f | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 |
| Receipt | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 |
| HospBilling | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 |

## Runs without pm4py's metrics (status eval_timeout)

A metric did not finish within the time limit per metric (--eval-timeout; --recompute-timeouts computes them again from the saved trees). These runs count in the full objective, not in F1. Their mean full objective against the version's other runs on the log, and the mean size of their trees:

| Log | Version | Runs without | of | Full objective: them / the others | Tree nodes: them / the others |
|---|---|---|---|---|---|
| BPIC15_2f | base | 4 | 22 | 80.77 / 82.53 | 386 / 255 |
| BPIC15_2f | optional | 5 | 22 | 82.27 / 83.45 | 363 / 256 |
| BPIC15_2f | order | 5 | 22 | 85.29 / 85.66 | 358 / 238 |
| BPIC15_2f | all | 9 | 22 | 81.96 / 85.87 | 372 / 281 |
| BPIC15_2f | adaptive | 5 | 22 | 83.17 / 85.46 | 456 / 225 |
| BPIC15_2f | all_adaptive | 13 | 22 | 85.04 / 85.25 | 402 / 309 |
| BPIC15_3f | all_adaptive | 1 | 22 | 86.44 / 90.14 | 356 / 97 |
| BPIC15_5f | all_adaptive | 1 | 22 | 86.43 / 92.05 | 320 / 119 |
