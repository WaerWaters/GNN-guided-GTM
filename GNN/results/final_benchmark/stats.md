# Benchmark of tuned settings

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
| gnn_bo | gnn_old | f1 | -0.0104 | 220 | 0.000 |
| gnn_bo | gnn_old | precision | -0.0131 | 220 | 0.006 |
| gnn_bo | gnn_old | fitness | -0.0027 | 220 | 0.000 |
| gnn_bo | gnn_old | simplicity | -0.0092 | 220 | 0.011 |
| gnn_bo | gnn_old | generalization | -0.0002 | 220 | 0.276 |
| gnn_bo | gnn_old | full_objective | -0.6067 | 220 | 0.000 |
| baseline | gnn_old | f1 | -0.0016 | 220 | 0.791 |
| baseline | gnn_old | precision | +0.0008 | 220 | 0.020 |
| baseline | gnn_old | fitness | -0.0016 | 220 | 0.016 |
| baseline | gnn_old | simplicity | +0.0102 | 220 | 0.008 |
| baseline | gnn_old | generalization | +0.0030 | 220 | 0.015 |
| baseline | gnn_old | full_objective | +0.0890 | 220 | 0.672 |
| random_bo | gnn_old | f1 | -0.0128 | 220 | 0.000 |
| random_bo | gnn_old | precision | -0.0187 | 220 | 0.006 |
| random_bo | gnn_old | fitness | -0.0029 | 220 | 0.001 |
| random_bo | gnn_old | simplicity | -0.0013 | 220 | 0.826 |
| random_bo | gnn_old | generalization | +0.0020 | 220 | 0.269 |
| random_bo | gnn_old | full_objective | -0.8543 | 220 | 0.000 |
| gnn_bo | baseline | f1 | -0.0088 | 220 | 0.000 |
| gnn_bo | baseline | precision | -0.0139 | 220 | 0.000 |
| gnn_bo | baseline | fitness | -0.0010 | 220 | 0.159 |
| gnn_bo | baseline | simplicity | -0.0194 | 220 | 0.000 |
| gnn_bo | baseline | generalization | -0.0032 | 220 | 0.000 |
| gnn_bo | baseline | full_objective | -0.6957 | 220 | 0.000 |
| gnn_bo | random_bo | f1 | +0.0023 | 220 | 0.410 |
| gnn_bo | random_bo | precision | +0.0056 | 220 | 0.482 |
| gnn_bo | random_bo | fitness | +0.0002 | 220 | 0.923 |
| gnn_bo | random_bo | simplicity | -0.0079 | 220 | 0.134 |
| gnn_bo | random_bo | generalization | -0.0022 | 220 | 0.043 |
| gnn_bo | random_bo | full_objective | +0.2477 | 220 | 0.498 |
| random_bo | baseline | f1 | -0.0112 | 220 | 0.000 |
| random_bo | baseline | precision | -0.0195 | 220 | 0.000 |
| random_bo | baseline | fitness | -0.0013 | 220 | 0.043 |
| random_bo | baseline | simplicity | -0.0115 | 220 | 0.018 |
| random_bo | baseline | generalization | -0.0010 | 220 | 0.011 |
| random_bo | baseline | full_objective | -0.9433 | 220 | 0.000 |

### gnn_bo against gnn_old, per log (same seed; wins / losses = pairs where gnn_bo is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0004 | 8 / 14 | 0.121 | -0.0848 | 6 / 16 | 0.017 |
| 2020-dd | 22 | -0.0020 | 8 / 14 | 0.156 | -0.1345 | 9 / 13 | 0.187 |
| 2013-op | 22 | -0.0118 | 0 / 22 | 0.000 | -1.0987 | 0 / 22 | 0.000 |
| 2020-ptc | 22 | -0.0008 | 6 / 16 | 0.003 | -0.1647 | 5 / 17 | 0.000 |
| RTF | 22 | -0.0074 | 11 / 11 | 0.750 | -1.2189 | 8 / 14 | 0.210 |
| 2020-id | 22 | -0.0452 | 11 / 11 | 0.610 | -1.5373 | 11 / 11 | 0.799 |
| 2020-pl | 22 | -0.0119 | 6 / 16 | 0.092 | -0.6679 | 5 / 17 | 0.030 |
| 2013-i | 22 | -0.0108 | 14 / 8 | 0.477 | -0.2331 | 12 / 10 | 0.108 |
| 2019 | 22 | -0.0053 | 7 / 15 | 0.063 | -0.2929 | 8 / 14 | 0.166 |
| 2017 | 22 | -0.0087 | 9 / 13 | 0.210 | -0.6339 | 7 / 15 | 0.176 |

### baseline against gnn_old, per log (same seed; wins / losses = pairs where baseline is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0002 | 12 / 10 | 0.588 | +0.0594 | 12 / 10 | 0.443 |
| 2020-dd | 22 | -0.0012 | 12 / 10 | 0.503 | -0.1731 | 10 / 12 | 0.262 |
| 2013-op | 22 | -0.0034 | 0 / 21 | 0.000 | -0.3244 | 0 / 21 | 0.000 |
| 2020-ptc | 22 | -0.0009 | 8 / 14 | 0.187 | -0.1315 | 8 / 14 | 0.046 |
| RTF | 22 | +0.0075 | 13 / 9 | 0.371 | +0.6778 | 12 / 10 | 0.353 |
| 2020-id | 22 | -0.0050 | 15 / 7 | 0.009 | +1.1075 | 17 / 5 | 0.008 |
| 2020-pl | 22 | +0.0017 | 12 / 10 | 0.187 | +0.1182 | 11 / 11 | 0.262 |
| 2013-i | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| 2019 | 22 | -0.0147 | 15 / 7 | 0.483 | -0.3642 | 15 / 7 | 0.176 |
| 2017 | 22 | +0.0001 | 12 / 10 | 0.975 | -0.0799 | 10 / 12 | 0.656 |

### random_bo against gnn_old, per log (same seed; wins / losses = pairs where random_bo is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0002 | 10 / 12 | 0.483 | -0.0775 | 9 / 13 | 0.248 |
| 2020-dd | 22 | -0.0063 | 6 / 16 | 0.006 | -0.4807 | 7 / 15 | 0.016 |
| 2013-op | 22 | -0.0073 | 0 / 22 | 0.000 | -1.1886 | 0 / 22 | 0.000 |
| 2020-ptc | 22 | -0.0007 | 8 / 14 | 0.262 | -0.0824 | 11 / 11 | 0.337 |
| RTF | 22 | -0.0179 | 11 / 11 | 0.156 | -1.9710 | 4 / 18 | 0.004 |
| 2020-id | 22 | -0.0204 | 15 / 7 | 0.176 | -0.5521 | 11 / 11 | 0.503 |
| 2020-pl | 22 | +0.0017 | 17 / 5 | 0.021 | +0.0107 | 8 / 14 | 0.443 |
| 2013-i | 22 | -0.0249 | 7 / 15 | 0.001 | -0.5789 | 7 / 15 | 0.001 |
| 2019 | 22 | -0.0078 | 12 / 10 | 0.679 | -0.4173 | 15 / 7 | 0.799 |
| 2017 | 22 | -0.0438 | 4 / 18 | 0.007 | -3.2056 | 3 / 19 | 0.001 |

### gnn_bo against baseline, per log (same seed; wins / losses = pairs where gnn_bo is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0002 | 7 / 15 | 0.137 | -0.1442 | 7 / 15 | 0.036 |
| 2020-dd | 22 | -0.0008 | 11 / 11 | 0.750 | +0.0387 | 10 / 12 | 0.849 |
| 2013-op | 22 | -0.0084 | 2 / 17 | 0.000 | -0.7743 | 2 / 17 | 0.000 |
| 2020-ptc | 22 | +0.0001 | 9 / 13 | 0.874 | -0.0332 | 7 / 15 | 0.222 |
| RTF | 22 | -0.0150 | 11 / 11 | 0.524 | -1.8967 | 3 / 19 | 0.000 |
| 2020-id | 22 | -0.0401 | 7 / 15 | 0.054 | -2.6448 | 5 / 17 | 0.030 |
| 2020-pl | 22 | -0.0136 | 6 / 16 | 0.002 | -0.7861 | 5 / 17 | 0.003 |
| 2013-i | 22 | -0.0108 | 14 / 8 | 0.477 | -0.2331 | 12 / 10 | 0.108 |
| 2019 | 22 | +0.0093 | 6 / 16 | 0.187 | +0.0713 | 6 / 16 | 0.074 |
| 2017 | 22 | -0.0088 | 10 / 12 | 0.524 | -0.5540 | 9 / 13 | 0.388 |

### gnn_bo against random_bo, per log (same seed; wins / losses = pairs where gnn_bo is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0002 | 10 / 12 | 0.463 | -0.0073 | 12 / 10 | 0.949 |
| 2020-dd | 22 | +0.0043 | 13 / 9 | 0.222 | +0.3462 | 13 / 9 | 0.166 |
| 2013-op | 22 | -0.0045 | 0 / 22 | 0.000 | +0.0899 | 8 / 14 | 0.591 |
| 2020-ptc | 22 | -0.0001 | 6 / 16 | 0.248 | -0.0822 | 5 / 17 | 0.013 |
| RTF | 22 | +0.0105 | 13 / 9 | 0.524 | +0.7521 | 13 / 9 | 0.371 |
| 2020-id | 22 | -0.0248 | 10 / 12 | 0.679 | -0.9852 | 11 / 11 | 0.679 |
| 2020-pl | 22 | -0.0136 | 6 / 16 | 0.001 | -0.6786 | 7 / 15 | 0.013 |
| 2013-i | 22 | +0.0141 | 12 / 5 | 0.033 | +0.3458 | 13 / 4 | 0.037 |
| 2019 | 22 | +0.0025 | 6 / 16 | 0.222 | +0.1244 | 6 / 16 | 0.235 |
| 2017 | 22 | +0.0352 | 13 / 9 | 0.025 | +2.5717 | 13 / 9 | 0.011 |

### random_bo against baseline, per log (same seed; wins / losses = pairs where random_bo is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0000 | 8 / 14 | 0.566 | -0.1369 | 9 / 13 | 0.156 |
| 2020-dd | 22 | -0.0051 | 5 / 17 | 0.030 | -0.3076 | 8 / 14 | 0.147 |
| 2013-op | 22 | -0.0039 | 5 / 17 | 0.017 | -0.8642 | 2 / 20 | 0.000 |
| 2020-ptc | 22 | +0.0002 | 8 / 14 | 0.566 | +0.0491 | 15 / 7 | 0.222 |
| RTF | 22 | -0.0255 | 6 / 16 | 0.014 | -2.6488 | 4 / 18 | 0.000 |
| 2020-id | 22 | -0.0153 | 7 / 15 | 0.210 | -1.6596 | 8 / 14 | 0.113 |
| 2020-pl | 22 | -0.0001 | 10 / 12 | 0.702 | -0.1075 | 6 / 16 | 0.046 |
| 2013-i | 22 | -0.0249 | 7 / 15 | 0.001 | -0.5789 | 7 / 15 | 0.001 |
| 2019 | 22 | +0.0069 | 9 / 13 | 0.566 | -0.0531 | 11 / 11 | 0.775 |
| 2017 | 22 | -0.0439 | 4 / 18 | 0.001 | -3.1257 | 4 / 18 | 0.000 |

## Mean rank on mean F1 over 10 logs (1 = best)

- gnn_old: BO on unknown logs: 1.40
- gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 3.30
- baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 2.10
- random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 3.20
- Friedman test over the logs: p = 0.002

## Variants kept per log

| Log | gnn_old: BO on unknown logs | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |
|---|---|---|---|---|
| 2020-rfp | 16 | 14 | 16 | 14 |
| 2020-dd | 15 | 13 | 15 | 13 |
| 2013-op | 22 | 14 | 22 | 11 |
| 2020-ptc | 30 | 25 | 30 | 25 |
| RTF | 11 | 6 | 11 | 6 |
| 2020-id | 40 | 28 | 40 | 28 |
| 2020-pl | 48 | 44 | 48 | 45 |
| 2013-i | 23 | 14 | 23 | 14 |
| 2019 | 53 | 51 | 53 | 56 |
| 2017 | 84 | 151 | 84 | 191 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | gnn_old: BO on unknown logs | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |
|---|---|---|---|---|
| 2020-rfp | 2.0 / 39.0 | 2.0 / 22.0 | 2.0 / 39.0 | 2.0 / 41.0 |
| 2020-dd | 4.9 / 36.1 | 3.6 / 20.4 | 4.9 / 36.1 | 3.9 / 39.1 |
| 2013-op | 10.8 / 30.2 | 8.9 / 15.1 | 10.8 / 30.2 | 7.0 / 36.0 |
| 2020-ptc | 5.4 / 35.6 | 3.4 / 20.6 | 5.4 / 35.6 | 4.2 / 38.8 |
| RTF | 8.0 / 33.0 | 4.0 / 20.0 | 8.0 / 33.0 | 4.0 / 39.0 |
| 2020-id | 4.7 / 36.3 | 2.8 / 21.2 | 4.7 / 36.3 | 3.5 / 39.5 |
| 2020-pl | 3.7 / 37.3 | 3.6 / 20.4 | 3.7 / 37.3 | 4.9 / 38.1 |
| 2013-i | 4.4 / 36.6 | 2.8 / 21.2 | 4.4 / 36.6 | 3.0 / 40.0 |
| 2019 | 5.8 / 35.2 | 6.6 / 17.4 | 5.8 / 35.2 | 11.7 / 31.3 |
| 2017 | 13.5 / 27.5 | 13.1 / 10.9 | 13.5 / 27.5 | 40.4 / 2.6 |
