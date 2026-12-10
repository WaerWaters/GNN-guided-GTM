# Validation of tuned settings

The versions are compared first on full_objective, GTM's objective of the final tree on the full log, which every run has; F1 and pm4py's other metrics only over the runs whose metrics finished within the time limit per metric (45 runs without them: see the end).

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
| optional | base | full_objective | +0.4127 | 154 | 73 / 67 | 0.369 |
| optional | base | f1 | -0.0007 | 146 | 82 / 64 | 0.332 |
| optional | base | precision | -0.0030 | 146 | 64 / 64 | 0.850 |
| optional | base | fitness | +0.0040 | 146 | 89 / 57 | 0.001 |
| optional | base | simplicity | -0.0061 | 146 | 73 / 73 | 0.724 |
| optional | base | generalization | -0.0015 | 146 | 75 / 71 | 0.535 |
| order | base | full_objective | +1.2891 | 154 | 80 / 60 | 0.010 |
| order | base | f1 | +0.0200 | 145 | 88 / 57 | 0.001 |
| order | base | precision | +0.0322 | 145 | 80 / 44 | 0.000 |
| order | base | fitness | +0.0017 | 145 | 74 / 71 | 0.373 |
| order | base | simplicity | -0.0075 | 145 | 76 / 64 | 0.338 |
| order | base | generalization | +0.0031 | 145 | 87 / 58 | 0.024 |
| all | base | full_objective | +0.7812 | 154 | 81 / 61 | 0.011 |
| all | base | f1 | +0.0122 | 141 | 85 / 56 | 0.003 |
| all | base | precision | +0.0168 | 141 | 63 / 50 | 0.033 |
| all | base | fitness | +0.0040 | 141 | 79 / 62 | 0.013 |
| all | base | simplicity | -0.0018 | 141 | 72 / 68 | 0.932 |
| all | base | generalization | -0.0036 | 141 | 66 / 75 | 0.075 |
| adaptive | base | full_objective | +0.9651 | 154 | 80 / 63 | 0.008 |
| adaptive | base | f1 | +0.0163 | 145 | 90 / 55 | 0.004 |
| adaptive | base | precision | +0.0235 | 145 | 69 / 59 | 0.033 |
| adaptive | base | fitness | +0.0029 | 145 | 85 / 60 | 0.025 |
| adaptive | base | simplicity | -0.0053 | 145 | 77 / 67 | 0.828 |
| adaptive | base | generalization | -0.0005 | 145 | 76 / 69 | 0.606 |
| all_adaptive | base | full_objective | +1.1295 | 154 | 91 / 52 | 0.000 |
| all_adaptive | base | f1 | +0.0182 | 138 | 89 / 49 | 0.000 |
| all_adaptive | base | precision | +0.0280 | 138 | 74 / 45 | 0.000 |
| all_adaptive | base | fitness | +0.0036 | 138 | 78 / 60 | 0.079 |
| all_adaptive | base | simplicity | +0.0010 | 138 | 75 / 61 | 0.375 |
| all_adaptive | base | generalization | -0.0007 | 138 | 71 / 67 | 0.948 |
| all | optional | full_objective | +0.3685 | 154 | 74 / 68 | 0.288 |
| all | optional | f1 | +0.0126 | 142 | 74 / 68 | 0.076 |
| all | optional | precision | +0.0197 | 142 | 70 / 51 | 0.028 |
| all | optional | fitness | -0.0000 | 142 | 63 / 79 | 0.816 |
| all | optional | simplicity | +0.0005 | 142 | 81 / 57 | 0.587 |
| all | optional | generalization | -0.0013 | 142 | 63 / 79 | 0.212 |
| all | order | full_objective | -0.5079 | 154 | 59 / 80 | 0.131 |
| all | order | f1 | -0.0042 | 140 | 68 / 72 | 0.506 |
| all | order | precision | -0.0083 | 140 | 44 / 61 | 0.152 |
| all | order | fitness | +0.0020 | 140 | 76 / 64 | 0.179 |
| all | order | simplicity | -0.0004 | 140 | 67 / 71 | 0.519 |
| all | order | generalization | -0.0055 | 140 | 54 / 86 | 0.002 |
| all_adaptive | all | full_objective | +0.3483 | 154 | 80 / 60 | 0.116 |
| all_adaptive | all | f1 | +0.0056 | 134 | 66 / 68 | 0.434 |
| all_adaptive | all | precision | +0.0097 | 134 | 56 / 55 | 0.300 |
| all_adaptive | all | fitness | -0.0005 | 134 | 62 / 72 | 0.590 |
| all_adaptive | all | simplicity | +0.0026 | 134 | 66 / 67 | 0.595 |
| all_adaptive | all | generalization | +0.0020 | 134 | 68 / 66 | 0.409 |

### optional against base, per log (same seed; wins / losses = pairs where optional is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.3334 | 14 / 7 | 0.092 | 22 | +0.0053 | 13 / 9 | 0.176 |
| BPIC15_2f | 22 | +2.8208 | 14 / 7 | 0.210 | 14 | +0.0460 | 9 / 5 | 0.358 |
| BPIC15_3f | 22 | -0.2402 | 9 / 12 | 0.775 | 22 | -0.0047 | 9 / 13 | 0.775 |
| BPIC15_4f | 22 | -0.9178 | 5 / 12 | 0.137 | 22 | -0.0174 | 10 / 12 | 0.443 |
| BPIC15_5f | 22 | -0.4098 | 8 / 13 | 0.248 | 22 | -0.0070 | 11 / 11 | 0.483 |
| Receipt | 22 | +1.3930 | 16 / 4 | 0.001 | 22 | -0.0113 | 16 / 6 | 0.028 |
| HospBilling | 22 | -0.0905 | 7 / 12 | 0.337 | 22 | +0.0011 | 14 / 8 | 0.656 |

### order against base, per log (same seed; wins / losses = pairs where order is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.2972 | 13 / 7 | 0.176 | 22 | +0.0057 | 15 / 7 | 0.074 |
| BPIC15_2f | 22 | +6.2664 | 16 / 6 | 0.007 | 13 | +0.1367 | 12 / 1 | 0.002 |
| BPIC15_3f | 22 | +1.1926 | 14 / 8 | 0.105 | 22 | +0.0285 | 15 / 7 | 0.046 |
| BPIC15_4f | 22 | +0.9961 | 9 / 9 | 0.545 | 22 | +0.0211 | 13 / 9 | 0.276 |
| BPIC15_5f | 22 | +0.6696 | 9 / 8 | 0.610 | 22 | +0.0154 | 12 / 10 | 0.305 |
| Receipt | 22 | -0.4204 | 10 / 11 | 0.483 | 22 | -0.0206 | 10 / 12 | 0.321 |
| HospBilling | 22 | +0.0219 | 9 / 11 | 0.566 | 22 | +0.0009 | 11 / 11 | 0.463 |

### all against base, per log (same seed; wins / losses = pairs where all is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0578 | 12 / 8 | 0.424 | 22 | +0.0019 | 14 / 8 | 0.321 |
| BPIC15_2f | 22 | +3.3259 | 15 / 7 | 0.098 | 9 | +0.1199 | 7 / 2 | 0.074 |
| BPIC15_3f | 22 | +1.5151 | 13 / 7 | 0.079 | 22 | +0.0302 | 15 / 7 | 0.079 |
| BPIC15_4f | 22 | -0.4198 | 6 / 13 | 0.371 | 22 | -0.0091 | 9 / 13 | 0.610 |
| BPIC15_5f | 22 | +0.3175 | 11 / 8 | 0.371 | 22 | +0.0064 | 12 / 10 | 0.406 |
| Receipt | 22 | +0.9246 | 16 / 4 | 0.019 | 22 | +0.0006 | 17 / 5 | 0.014 |
| HospBilling | 22 | -0.2526 | 8 / 14 | 0.033 | 22 | -0.0006 | 11 / 11 | 0.545 |

### adaptive against base, per log (same seed; wins / losses = pairs where adaptive is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.4889 | 15 / 5 | 0.017 | 22 | +0.0079 | 14 / 8 | 0.079 |
| BPIC15_2f | 22 | +4.8704 | 16 / 4 | 0.003 | 13 | +0.1344 | 12 / 1 | 0.000 |
| BPIC15_3f | 22 | +1.6712 | 14 / 7 | 0.059 | 22 | +0.0322 | 14 / 8 | 0.079 |
| BPIC15_4f | 22 | -0.9088 | 8 / 13 | 0.371 | 22 | -0.0184 | 11 / 11 | 0.524 |
| BPIC15_5f | 22 | -0.0375 | 6 / 13 | 0.262 | 22 | +0.0010 | 10 / 12 | 0.566 |
| Receipt | 22 | +0.6409 | 13 / 9 | 0.235 | 22 | +0.0029 | 13 / 9 | 0.483 |
| HospBilling | 22 | +0.0305 | 8 / 12 | 0.610 | 22 | +0.0024 | 16 / 6 | 0.059 |

### all_adaptive against base, per log (same seed; wins / losses = pairs where all_adaptive is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.3684 | 15 / 5 | 0.079 | 22 | +0.0059 | 13 / 9 | 0.166 |
| BPIC15_2f | 22 | +4.9015 | 16 / 5 | 0.002 | 9 | +0.1355 | 8 / 1 | 0.008 |
| BPIC15_3f | 22 | +1.5256 | 16 / 5 | 0.042 | 21 | +0.0281 | 15 / 6 | 0.070 |
| BPIC15_4f | 22 | +0.0371 | 9 / 10 | 0.874 | 21 | +0.0085 | 13 / 8 | 0.473 |
| BPIC15_5f | 22 | -0.0093 | 11 / 10 | 0.750 | 21 | +0.0059 | 12 / 9 | 0.452 |
| Receipt | 22 | +1.0395 | 16 / 6 | 0.019 | 22 | +0.0107 | 17 / 5 | 0.008 |
| HospBilling | 22 | +0.0438 | 8 / 11 | 0.443 | 22 | +0.0017 | 11 / 11 | 0.899 |

### all against optional, per log (same seed; wins / losses = pairs where all is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.2756 | 5 / 14 | 0.054 | 22 | -0.0034 | 9 / 13 | 0.337 |
| BPIC15_2f | 22 | +0.5051 | 12 / 8 | 0.750 | 10 | +0.0403 | 6 / 4 | 0.375 |
| BPIC15_3f | 22 | +1.7553 | 15 / 7 | 0.074 | 22 | +0.0349 | 16 / 6 | 0.059 |
| BPIC15_4f | 22 | +0.4980 | 11 / 10 | 0.656 | 22 | +0.0083 | 10 / 12 | 0.750 |
| BPIC15_5f | 22 | +0.7273 | 14 / 6 | 0.033 | 22 | +0.0134 | 14 / 8 | 0.046 |
| Receipt | 22 | -0.4684 | 10 / 11 | 0.610 | 22 | +0.0118 | 10 / 12 | 0.849 |
| HospBilling | 22 | -0.1621 | 7 / 12 | 0.588 | 22 | -0.0017 | 9 / 13 | 0.849 |

### all against order, per log (same seed; wins / losses = pairs where all is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.2394 | 7 / 14 | 0.198 | 22 | -0.0039 | 8 / 14 | 0.248 |
| BPIC15_2f | 22 | -2.9405 | 8 / 12 | 0.137 | 8 | -0.0132 | 4 / 4 | 1.000 |
| BPIC15_3f | 22 | +0.3225 | 11 / 9 | 0.799 | 22 | +0.0017 | 11 / 11 | 0.924 |
| BPIC15_4f | 22 | -1.4159 | 5 / 15 | 0.074 | 22 | -0.0302 | 8 / 14 | 0.054 |
| BPIC15_5f | 22 | -0.3521 | 8 / 9 | 0.949 | 22 | -0.0089 | 11 / 11 | 0.679 |
| Receipt | 22 | +1.3450 | 13 / 9 | 0.079 | 22 | +0.0212 | 14 / 8 | 0.098 |
| HospBilling | 22 | -0.2746 | 7 / 12 | 0.063 | 22 | -0.0015 | 12 / 10 | 0.874 |

### all_adaptive against all, per log (same seed; wins / losses = pairs where all_adaptive is higher / lower, full objective by more than 0.05)

| Log | Pairs | Full objective: difference | Full objective: wins / losses | Full objective: p | F1 pairs | F1: difference | F1: wins / losses | F1: p |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.3106 | 11 / 10 | 0.424 | 22 | +0.0041 | 10 / 12 | 0.463 |
| BPIC15_2f | 22 | +1.5756 | 14 / 8 | 0.222 | 5 | +0.0179 | 2 / 3 | 1.000 |
| BPIC15_3f | 22 | +0.0105 | 12 / 9 | 0.750 | 21 | -0.0036 | 11 / 10 | 0.946 |
| BPIC15_4f | 22 | +0.4568 | 11 / 9 | 0.899 | 21 | +0.0181 | 11 / 10 | 0.658 |
| BPIC15_5f | 22 | -0.3268 | 9 / 8 | 0.874 | 21 | -0.0006 | 10 / 11 | 0.838 |
| Receipt | 22 | +0.1148 | 12 / 9 | 0.633 | 22 | +0.0101 | 11 / 11 | 0.975 |
| HospBilling | 22 | +0.2964 | 11 / 7 | 0.098 | 22 | +0.0023 | 11 / 11 | 0.524 |

## Mean rank on the mean of the full objective over 7 logs (1 = best)

- base: baseline + final choice on the full log, fast evaluation: 4.57
- optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks: 4.57
- order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position: 2.86
- all: baseline + A, fast evaluation, with all five changes to the mutations: 3.86
- adaptive: baseline + A, fast evaluation, adaptive mutation type: 3.00
- all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type: 2.14
- Friedman test over the logs: p = 0.079

## Mean rank on the mean of F1 (runs with pm4py's metrics) over 7 logs (1 = best)

- base: baseline + final choice on the full log, fast evaluation: 4.86
- optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks: 4.86
- order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position: 2.86
- all: baseline + A, fast evaluation, with all five changes to the mutations: 3.71
- adaptive: baseline + A, fast evaluation, adaptive mutation type: 2.86
- all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type: 1.86
- Friedman test over the logs: p = 0.013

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
| BPIC15_2f | base | 5 | 22 | 81.54 / 80.47 | 393 / 313 |
| BPIC15_2f | optional | 3 | 22 | 82.10 / 83.76 | 343 / 242 |
| BPIC15_2f | order | 6 | 22 | 83.45 / 88.31 | 378 / 174 |
| BPIC15_2f | all | 11 | 22 | 82.51 / 85.57 | 373 / 260 |
| BPIC15_2f | adaptive | 5 | 22 | 83.25 / 86.27 | 440 / 271 |
| BPIC15_2f | all_adaptive | 12 | 22 | 85.24 / 86.07 | 393 / 263 |
| BPIC15_3f | all_adaptive | 1 | 22 | 85.26 / 91.10 | 482 / 99 |
| BPIC15_4f | all_adaptive | 1 | 22 | 84.88 / 89.99 | 328 / 103 |
| BPIC15_5f | all_adaptive | 1 | 22 | 86.58 / 91.56 | 454 / 116 |
