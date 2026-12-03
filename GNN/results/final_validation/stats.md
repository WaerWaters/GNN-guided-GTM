# Validation of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gnn_old | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all |
| gnn_bo | 24 | 11 | 0 | 18 | 0.759 | 0.4592 | 0.001485 | 0.8149 | 0.009479 | 0.0837 | gnn | GNN/models/v1_tree/weights.npz | 0.07285 | 0.4352 | all |
| baseline | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |
| random_bo | 43 | 16 | 3 | 25 | 0.7505 | 0.2619 | 0.02241 | 0.7819 | 0.008777 | 0.0955 |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| gnn_bo | gnn_old | f1 | -0.0379 | 154 | 0.000 |
| gnn_bo | gnn_old | precision | -0.0589 | 154 | 0.001 |
| gnn_bo | gnn_old | fitness | -0.0024 | 154 | 0.013 |
| gnn_bo | gnn_old | simplicity | +0.0027 | 154 | 0.636 |
| gnn_bo | gnn_old | generalization | -0.0180 | 154 | 0.000 |
| gnn_bo | gnn_old | full_objective | -1.9155 | 154 | 0.000 |
| baseline | gnn_old | f1 | -0.0369 | 154 | 0.000 |
| baseline | gnn_old | precision | -0.0524 | 154 | 0.000 |
| baseline | gnn_old | fitness | -0.0122 | 154 | 0.000 |
| baseline | gnn_old | simplicity | +0.0570 | 154 | 0.000 |
| baseline | gnn_old | generalization | +0.0009 | 154 | 0.258 |
| baseline | gnn_old | full_objective | -2.9561 | 154 | 0.000 |
| random_bo | gnn_old | f1 | -0.0174 | 154 | 0.005 |
| random_bo | gnn_old | precision | -0.0231 | 154 | 0.240 |
| random_bo | gnn_old | fitness | -0.0066 | 154 | 0.000 |
| random_bo | gnn_old | simplicity | +0.0440 | 154 | 0.000 |
| random_bo | gnn_old | generalization | -0.0016 | 154 | 0.120 |
| random_bo | gnn_old | full_objective | -1.7143 | 154 | 0.000 |
| gnn_bo | baseline | f1 | -0.0011 | 154 | 0.294 |
| gnn_bo | baseline | precision | -0.0066 | 154 | 0.885 |
| gnn_bo | baseline | fitness | +0.0099 | 154 | 0.000 |
| gnn_bo | baseline | simplicity | -0.0543 | 154 | 0.000 |
| gnn_bo | baseline | generalization | -0.0189 | 154 | 0.000 |
| gnn_bo | baseline | full_objective | +1.0406 | 154 | 0.163 |
| gnn_bo | random_bo | f1 | -0.0205 | 154 | 0.372 |
| gnn_bo | random_bo | precision | -0.0359 | 154 | 0.054 |
| gnn_bo | random_bo | fitness | +0.0043 | 154 | 0.007 |
| gnn_bo | random_bo | simplicity | -0.0413 | 154 | 0.000 |
| gnn_bo | random_bo | generalization | -0.0164 | 154 | 0.000 |
| gnn_bo | random_bo | full_objective | -0.2013 | 154 | 0.996 |
| random_bo | baseline | f1 | +0.0195 | 154 | 0.002 |
| random_bo | baseline | precision | +0.0293 | 154 | 0.016 |
| random_bo | baseline | fitness | +0.0056 | 154 | 0.016 |
| random_bo | baseline | simplicity | -0.0130 | 154 | 0.613 |
| random_bo | baseline | generalization | -0.0026 | 154 | 0.464 |
| random_bo | baseline | full_objective | +1.2418 | 154 | 0.004 |

### gnn_bo against gnn_old, per log (same seed; wins / losses = pairs where gnn_bo is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0354 | 11 / 11 | 0.679 | -1.3720 | 9 / 13 | 0.222 |
| BPIC15_2f | 22 | -0.0471 | 9 / 13 | 0.276 | -3.4284 | 9 / 13 | 0.353 |
| BPIC15_3f | 22 | -0.0168 | 10 / 12 | 0.874 | -0.7269 | 9 / 13 | 0.702 |
| BPIC15_4f | 22 | -0.0471 | 6 / 16 | 0.001 | -2.6668 | 5 / 17 | 0.000 |
| BPIC15_5f | 22 | -0.0757 | 10 / 12 | 0.113 | -3.6459 | 8 / 14 | 0.068 |
| Receipt | 22 | -0.0408 | 11 / 11 | 0.388 | -1.2713 | 10 / 12 | 0.262 |
| HospBilling | 22 | -0.0027 | 6 / 16 | 0.017 | -0.2976 | 5 / 17 | 0.008 |

### baseline against gnn_old, per log (same seed; wins / losses = pairs where baseline is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0041 | 10 / 12 | 0.353 | -0.5680 | 7 / 15 | 0.079 |
| BPIC15_2f | 22 | -0.1564 | 0 / 22 | 0.000 | -12.5826 | 0 / 22 | 0.000 |
| BPIC15_3f | 22 | -0.0614 | 3 / 19 | 0.001 | -3.6254 | 4 / 18 | 0.000 |
| BPIC15_4f | 22 | -0.0181 | 7 / 15 | 0.079 | -1.4370 | 5 / 17 | 0.014 |
| BPIC15_5f | 22 | -0.0061 | 11 / 11 | 0.290 | -1.5590 | 6 / 16 | 0.017 |
| Receipt | 22 | -0.0097 | 11 / 11 | 0.353 | -0.8704 | 9 / 13 | 0.187 |
| HospBilling | 22 | -0.0024 | 7 / 15 | 0.074 | -0.0504 | 10 / 12 | 0.874 |

### random_bo against gnn_old, per log (same seed; wins / losses = pairs where random_bo is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0214 | 7 / 15 | 0.059 | -1.3629 | 2 / 20 | 0.000 |
| BPIC15_2f | 22 | -0.0871 | 3 / 19 | 0.000 | -8.0375 | 1 / 21 | 0.000 |
| BPIC15_3f | 22 | +0.0098 | 16 / 6 | 0.028 | +0.0892 | 9 / 13 | 0.824 |
| BPIC15_4f | 22 | -0.0250 | 11 / 11 | 0.337 | -1.3706 | 9 / 13 | 0.248 |
| BPIC15_5f | 22 | +0.0087 | 10 / 12 | 0.799 | -0.6148 | 5 / 17 | 0.046 |
| Receipt | 22 | -0.0057 | 8 / 14 | 0.321 | -0.6514 | 9 / 13 | 0.198 |
| HospBilling | 22 | -0.0011 | 10 / 12 | 0.176 | -0.0519 | 11 / 11 | 0.406 |

### gnn_bo against baseline, per log (same seed; wins / losses = pairs where gnn_bo is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0313 | 13 / 9 | 0.750 | -0.8039 | 12 / 10 | 0.824 |
| BPIC15_2f | 22 | +0.1093 | 19 / 3 | 0.001 | +9.1542 | 18 / 4 | 0.000 |
| BPIC15_3f | 22 | +0.0445 | 15 / 7 | 0.028 | +2.8984 | 16 / 6 | 0.017 |
| BPIC15_4f | 22 | -0.0290 | 8 / 14 | 0.156 | -1.2298 | 8 / 14 | 0.105 |
| BPIC15_5f | 22 | -0.0695 | 9 / 13 | 0.074 | -2.0869 | 11 / 11 | 0.235 |
| Receipt | 22 | -0.0311 | 13 / 9 | 0.899 | -0.4008 | 11 / 11 | 0.874 |
| HospBilling | 22 | -0.0003 | 9 / 13 | 0.337 | -0.2472 | 7 / 15 | 0.028 |

### gnn_bo against random_bo, per log (same seed; wins / losses = pairs where gnn_bo is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0139 | 16 / 6 | 0.147 | -0.0091 | 17 / 5 | 0.092 |
| BPIC15_2f | 22 | +0.0400 | 17 / 5 | 0.059 | +4.6091 | 17 / 5 | 0.028 |
| BPIC15_3f | 22 | -0.0267 | 9 / 13 | 0.198 | -0.8161 | 10 / 12 | 0.726 |
| BPIC15_4f | 22 | -0.0221 | 9 / 13 | 0.443 | -1.2962 | 9 / 13 | 0.156 |
| BPIC15_5f | 22 | -0.0844 | 6 / 16 | 0.007 | -3.0311 | 9 / 13 | 0.074 |
| Receipt | 22 | -0.0351 | 11 / 11 | 0.775 | -0.6199 | 11 / 11 | 0.750 |
| HospBilling | 22 | -0.0016 | 7 / 15 | 0.085 | -0.2457 | 6 / 16 | 0.008 |

### random_bo against baseline, per log (same seed; wins / losses = pairs where random_bo is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0173 | 8 / 14 | 0.276 | -0.7949 | 7 / 15 | 0.121 |
| BPIC15_2f | 22 | +0.0693 | 17 / 5 | 0.025 | +4.5451 | 17 / 5 | 0.011 |
| BPIC15_3f | 22 | +0.0712 | 20 / 2 | 0.000 | +3.7145 | 20 / 2 | 0.000 |
| BPIC15_4f | 22 | -0.0069 | 12 / 10 | 1.000 | +0.0664 | 13 / 9 | 0.406 |
| BPIC15_5f | 22 | +0.0148 | 13 / 9 | 0.388 | +0.9442 | 12 / 10 | 0.463 |
| Receipt | 22 | +0.0040 | 11 / 11 | 0.874 | +0.2190 | 10 / 12 | 0.726 |
| HospBilling | 22 | +0.0013 | 14 / 8 | 0.633 | -0.0015 | 9 / 13 | 0.566 |

## Mean rank on mean F1 over 7 logs (1 = best)

- gnn_old: BO on unknown logs: 1.29
- gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 3.57
- baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 3.00
- random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 2.14
- Friedman test over the logs: p = 0.006

## Variants kept per log

| Log | gnn_old: BO on unknown logs | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |
|---|---|---|---|---|
| BPIC15_1f | 33 | 19 | 33 | 21 |
| BPIC15_2f | 27 | 24 | 27 | 27 |
| BPIC15_3f | 26 | 27 | 26 | 28 |
| BPIC15_4f | 33 | 16 | 33 | 19 |
| BPIC15_5f | 31 | 24 | 31 | 29 |
| Receipt | 20 | 17 | 20 | 16 |
| HospBilling | 18 | 15 | 18 | 16 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | gnn_old: BO on unknown logs | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |
|---|---|---|---|---|
| BPIC15_1f | 12.0 / 29.0 | 5.3 / 18.7 | 12.0 / 29.0 | 8.0 / 35.0 |
| BPIC15_2f | 13.8 / 27.2 | 10.4 / 13.6 | 13.8 / 27.2 | 13.9 / 29.1 |
| BPIC15_3f | 16.1 / 24.9 | 13.6 / 10.4 | 16.1 / 24.9 | 17.7 / 25.3 |
| BPIC15_4f | 20.8 / 20.2 | 10.3 / 13.7 | 20.8 / 20.2 | 14.3 / 28.7 |
| BPIC15_5f | 15.3 / 25.7 | 10.8 / 13.2 | 15.3 / 25.7 | 15.1 / 27.9 |
| Receipt | 4.5 / 36.5 | 4.0 / 20.0 | 4.5 / 36.5 | 4.7 / 38.3 |
| HospBilling | 6.4 / 34.6 | 4.2 / 19.8 | 6.4 / 34.6 | 5.6 / 37.4 |
