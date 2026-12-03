# Benchmark of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| original | 30 |  |  | 0.25 | 0.8 |  | 0.001 |  |  |  |  |  |  |  |  | original | 0.1 | 0.4 | InductiveNoiseInjectionGenerator | 0.5 |
| original_gnn | 30 |  |  | 0.25 | 0.8 |  | 0.001 |  |  |  | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all | original | 0.1 | 0.4 | InductiveNoiseInjectionGenerator | 0.5 |
| ours | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  |
| ours_gnn | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| original_gnn | original | f1 | +0.0703 | 216 | 0.000 |
| original_gnn | original | precision | +0.1022 | 216 | 0.000 |
| original_gnn | original | fitness | +0.0099 | 216 | 0.000 |
| original_gnn | original | simplicity | -0.0278 | 216 | 0.000 |
| original_gnn | original | generalization | -0.0028 | 216 | 0.014 |
| original_gnn | original | full_objective | +3.8208 | 216 | 0.000 |
| ours | original | f1 | +0.0722 | 215 | 0.000 |
| ours | original | precision | +0.0989 | 215 | 0.000 |
| ours | original | fitness | +0.0168 | 215 | 0.000 |
| ours | original | simplicity | -0.0252 | 215 | 0.000 |
| ours | original | generalization | -0.0025 | 215 | 0.766 |
| ours | original | full_objective | +4.5253 | 215 | 0.000 |
| ours_gnn | original | f1 | +0.0699 | 216 | 0.000 |
| ours_gnn | original | precision | +0.0934 | 216 | 0.000 |
| ours_gnn | original | fitness | +0.0192 | 216 | 0.000 |
| ours_gnn | original | simplicity | -0.0376 | 216 | 0.000 |
| ours_gnn | original | generalization | -0.0028 | 216 | 0.953 |
| ours_gnn | original | full_objective | +4.3688 | 216 | 0.000 |
| ours_gnn | ours | f1 | -0.0038 | 219 | 0.109 |
| ours_gnn | ours | precision | -0.0076 | 219 | 0.033 |
| ours_gnn | ours | fitness | +0.0023 | 219 | 0.000 |
| ours_gnn | ours | simplicity | -0.0119 | 219 | 0.004 |
| ours_gnn | ours | generalization | -0.0005 | 219 | 0.736 |
| ours_gnn | ours | full_objective | -0.2098 | 219 | 0.782 |
| ours_gnn | original_gnn | f1 | -0.0004 | 220 | 0.071 |
| ours_gnn | original_gnn | precision | -0.0087 | 220 | 0.000 |
| ours_gnn | original_gnn | fitness | +0.0094 | 220 | 0.000 |
| ours_gnn | original_gnn | simplicity | -0.0096 | 220 | 0.099 |
| ours_gnn | original_gnn | generalization | +0.0021 | 220 | 0.003 |
| ours_gnn | original_gnn | full_objective | +0.5518 | 220 | 0.000 |

### original_gnn against original, per log (same seed; wins / losses = pairs where original_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0046 | 13 / 9 | 0.137 | +0.5037 | 15 / 7 | 0.054 |
| 2020-dd | 22 | +0.0155 | 14 / 8 | 0.009 | +1.2401 | 19 / 3 | 0.001 |
| 2013-op | 22 | -0.0024 | 10 / 12 | 0.354 | -0.0436 | 10 / 12 | 0.935 |
| 2020-ptc | 22 | +0.0037 | 14 / 8 | 0.085 | +0.4449 | 15 / 7 | 0.028 |
| RTF | 22 | -0.0124 | 6 / 10 | 0.036 | -0.9636 | 6 / 10 | 0.028 |
| 2020-id | 22 | +0.2073 | 21 / 1 | 0.000 | +9.8480 | 21 / 1 | 0.000 |
| 2020-pl | 22 | +0.2059 | 22 / 0 | 0.000 | +11.8872 | 22 / 0 | 0.000 |
| 2013-i | 22 | +0.0019 | 4 / 1 | 0.225 | -0.0042 | 4 / 14 | 0.116 |
| 2019 | 18 | +0.2441 | 18 / 0 | 0.000 | +11.7788 | 18 / 0 | 0.000 |
| 2017 | 22 | +0.0669 | 22 / 0 | 0.000 | +4.9640 | 22 / 0 | 0.000 |

### ours against original, per log (same seed; wins / losses = pairs where ours is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0048 | 15 / 7 | 0.042 | +0.4990 | 12 / 10 | 0.262 |
| 2020-dd | 22 | +0.0139 | 15 / 7 | 0.079 | +1.0455 | 13 / 9 | 0.092 |
| 2013-op | 22 | -0.0016 | 12 / 10 | 0.464 | +0.1550 | 14 / 8 | 0.388 |
| 2020-ptc | 22 | +0.0041 | 13 / 9 | 0.046 | +0.6224 | 16 / 6 | 0.001 |
| RTF | 22 | +0.0140 | 13 / 9 | 0.121 | +2.0234 | 17 / 5 | 0.007 |
| 2020-id | 22 | +0.2156 | 19 / 3 | 0.000 | +10.6448 | 22 / 0 | 0.000 |
| 2020-pl | 22 | +0.2386 | 22 / 0 | 0.000 | +17.5690 | 22 / 0 | 0.000 |
| 2013-i | 22 | -0.0340 | 0 / 22 | 0.000 | -3.3873 | 1 / 21 | 0.000 |
| 2019 | 17 | +0.2331 | 17 / 0 | 0.000 | +12.5894 | 17 / 0 | 0.000 |
| 2017 | 22 | +0.0699 | 20 / 2 | 0.000 | +5.3248 | 22 / 0 | 0.000 |

### ours_gnn against original, per log (same seed; wins / losses = pairs where ours_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0064 | 21 / 1 | 0.000 | +0.6476 | 19 / 3 | 0.000 |
| 2020-dd | 22 | +0.0145 | 20 / 2 | 0.000 | +1.1479 | 18 / 4 | 0.001 |
| 2013-op | 22 | +0.0029 | 16 / 6 | 0.138 | +0.5799 | 16 / 6 | 0.002 |
| 2020-ptc | 22 | +0.0054 | 16 / 6 | 0.003 | +0.6839 | 21 / 1 | 0.000 |
| RTF | 22 | +0.0090 | 14 / 8 | 0.424 | +1.3336 | 14 / 8 | 0.105 |
| 2020-id | 22 | +0.1775 | 19 / 3 | 0.000 | +9.0287 | 20 / 2 | 0.000 |
| 2020-pl | 22 | +0.2346 | 22 / 0 | 0.000 | +17.2675 | 22 / 0 | 0.000 |
| 2013-i | 22 | -0.0340 | 0 / 22 | 0.000 | -3.3873 | 1 / 21 | 0.000 |
| 2019 | 18 | +0.2565 | 18 / 0 | 0.000 | +13.1343 | 18 / 0 | 0.000 |
| 2017 | 22 | +0.0601 | 21 / 1 | 0.000 | +4.8453 | 21 / 1 | 0.000 |

### ours_gnn against ours, per log (same seed; wins / losses = pairs where ours_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0017 | 20 / 2 | 0.000 | +0.1486 | 15 / 7 | 0.121 |
| 2020-dd | 22 | +0.0006 | 15 / 7 | 0.166 | +0.1024 | 13 / 9 | 0.545 |
| 2013-op | 22 | +0.0045 | 22 / 0 | 0.000 | +0.4248 | 22 / 0 | 0.000 |
| 2020-ptc | 22 | +0.0013 | 16 / 6 | 0.039 | +0.0616 | 12 / 10 | 0.235 |
| RTF | 22 | -0.0050 | 15 / 7 | 0.770 | -0.6898 | 9 / 13 | 0.194 |
| 2020-id | 22 | -0.0381 | 8 / 14 | 0.085 | -1.6161 | 7 / 15 | 0.050 |
| 2020-pl | 22 | -0.0041 | 8 / 14 | 0.017 | -0.3015 | 8 / 14 | 0.036 |
| 2013-i | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| 2019 | 21 | +0.0122 | 11 / 10 | 0.633 | +0.2736 | 11 / 10 | 0.708 |
| 2017 | 22 | -0.0099 | 10 / 12 | 0.610 | -0.4795 | 12 / 10 | 0.566 |

### ours_gnn against original_gnn, per log (same seed; wins / losses = pairs where ours_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0018 | 21 / 1 | 0.000 | +0.1439 | 18 / 4 | 0.013 |
| 2020-dd | 22 | -0.0010 | 17 / 5 | 0.028 | -0.0922 | 15 / 7 | 0.147 |
| 2013-op | 22 | +0.0052 | 14 / 8 | 0.387 | +0.6234 | 20 / 2 | 0.000 |
| 2020-ptc | 22 | +0.0017 | 18 / 4 | 0.000 | +0.2391 | 17 / 5 | 0.001 |
| RTF | 22 | +0.0215 | 15 / 7 | 0.013 | +2.2973 | 17 / 5 | 0.001 |
| 2020-id | 22 | -0.0298 | 3 / 19 | 0.007 | -0.8193 | 8 / 14 | 0.276 |
| 2020-pl | 22 | +0.0287 | 21 / 1 | 0.000 | +5.3802 | 22 / 0 | 0.000 |
| 2013-i | 22 | -0.0358 | 0 / 22 | 0.000 | -3.3831 | 0 / 22 | 0.000 |
| 2019 | 22 | +0.0108 | 19 / 3 | 0.000 | +1.2474 | 22 / 0 | 0.000 |
| 2017 | 22 | -0.0068 | 13 / 9 | 0.874 | -0.1187 | 13 / 9 | 0.750 |

## Mean rank on mean F1 over 10 logs (1 = best)

- original: BO on the paper's 3 logs: 3.50
- original_gnn: BO on the paper's 3 logs: 2.50
- ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 2.00
- ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1): 2.00
- Friedman test over the logs: p = 0.028

## Variants kept per log

| Log | original: BO on the paper's 3 logs | original_gnn: BO on the paper's 3 logs | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) |
|---|---|---|---|---|
| 2020-rfp | 55 | 55 | 16 | 16 |
| 2020-dd | 61 | 61 | 15 | 15 |
| 2013-op | 63 | 63 | 22 | 22 |
| 2020-ptc | 116 | 116 | 30 | 30 |
| RTF | 131 | 131 | 11 | 11 |
| 2020-id | 382 | 382 | 40 | 40 |
| 2020-pl | 638 | 638 | 48 | 48 |
| 2013-i | 644 | 644 | 23 | 23 |
| 2019 | 495 | 495 | 53 | 53 |
| 2017 | 267 | 267 | 84 | 84 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | original: BO on the paper's 3 logs | original_gnn: BO on the paper's 3 logs | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) |
|---|---|---|---|---|
| 2020-rfp | - | - | 2.0 / 39.0 | 2.0 / 39.0 |
| 2020-dd | - | - | 4.9 / 36.1 | 4.9 / 36.1 |
| 2013-op | - | - | 10.8 / 30.2 | 10.8 / 30.2 |
| 2020-ptc | - | - | 5.4 / 35.6 | 5.4 / 35.6 |
| RTF | - | - | 8.0 / 33.0 | 8.0 / 33.0 |
| 2020-id | - | - | 4.7 / 36.3 | 4.7 / 36.3 |
| 2020-pl | - | - | 3.7 / 37.3 | 3.7 / 37.3 |
| 2013-i | - | - | 4.4 / 36.6 | 4.4 / 36.6 |
| 2019 | - | - | 5.9 / 35.1 | 5.8 / 35.2 |
| 2017 | - | - | 13.5 / 27.5 | 13.5 / 27.5 |
