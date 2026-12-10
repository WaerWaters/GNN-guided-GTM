# Benchmark of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | gnn_detail_joint | final_selection | mutation_count | gnn_step_model | gnn_step_detail_model | evaluation | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| original | 30 |  |  | 0.25 | 0.8 |  | 0.001 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | original | 0.1 | 0.4 | InductiveNoiseInjectionGenerator | 0.5 |
| original_gnn | 30 |  |  | 0.25 | 0.8 |  | 0.001 |  |  |  | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  |  | 2 | GNN/models/v1d_tree/weights.npz | GNN/models/v3d/weights.npz |  | original | 0.1 | 0.4 | InductiveNoiseInjectionGenerator | 0.5 |
| ours | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  | full |  |  |  | fast |  |  |  |  |  |
| ours_gnn | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v1d_tree/weights.npz | GNN/models/v3d/weights.npz | fast |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, no time limit; a run stops after 50 generations without improvement)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| original_gnn | original | f1 | +0.0102 | 220 | 0.457 |
| original_gnn | original | precision | +0.0211 | 220 | 0.000 |
| original_gnn | original | fitness | -0.0039 | 220 | 0.001 |
| original_gnn | original | simplicity | -0.0133 | 220 | 0.000 |
| original_gnn | original | generalization | -0.0139 | 220 | 0.000 |
| original_gnn | original | full_objective | +0.5561 | 220 | 0.000 |
| ours | original | f1 | +0.0031 | 219 | 0.008 |
| ours | original | precision | +0.0027 | 219 | 0.319 |
| ours | original | fitness | +0.0041 | 219 | 0.000 |
| ours | original | simplicity | -0.0041 | 219 | 0.310 |
| ours | original | generalization | +0.0027 | 219 | 0.197 |
| ours | original | full_objective | +0.5907 | 219 | 0.000 |
| ours_gnn | original | f1 | +0.0149 | 218 | 0.000 |
| ours_gnn | original | precision | +0.0205 | 218 | 0.000 |
| ours_gnn | original | fitness | +0.0056 | 218 | 0.000 |
| ours_gnn | original | simplicity | +0.0137 | 218 | 0.004 |
| ours_gnn | original | generalization | -0.0016 | 218 | 0.000 |
| ours_gnn | original | full_objective | +1.2024 | 218 | 0.000 |
| ours_gnn | ours | f1 | +0.0116 | 217 | 0.000 |
| ours_gnn | ours | precision | +0.0173 | 217 | 0.000 |
| ours_gnn | ours | fitness | +0.0018 | 217 | 0.015 |
| ours_gnn | ours | simplicity | +0.0170 | 217 | 0.001 |
| ours_gnn | ours | generalization | -0.0045 | 217 | 0.017 |
| ours_gnn | ours | full_objective | +0.6094 | 217 | 0.000 |
| ours_gnn | original_gnn | f1 | +0.0047 | 218 | 0.000 |
| ours_gnn | original_gnn | precision | -0.0008 | 218 | 0.117 |
| ours_gnn | original_gnn | fitness | +0.0097 | 218 | 0.000 |
| ours_gnn | original_gnn | simplicity | +0.0267 | 218 | 0.000 |
| ours_gnn | original_gnn | generalization | +0.0122 | 218 | 0.000 |
| ours_gnn | original_gnn | full_objective | +0.6571 | 218 | 0.000 |
| original_gnn | ours | f1 | +0.0068 | 219 | 0.023 |
| original_gnn | ours | precision | +0.0179 | 219 | 0.000 |
| original_gnn | ours | fitness | -0.0080 | 219 | 0.000 |
| original_gnn | ours | simplicity | -0.0087 | 219 | 0.155 |
| original_gnn | ours | generalization | -0.0166 | 219 | 0.000 |
| original_gnn | ours | full_objective | -0.0530 | 219 | 0.001 |

### original_gnn against original, per log (same seed; wins / losses = pairs where original_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0020 | 3 / 19 | 0.000 | -0.0630 | 11 / 10 | 0.394 |
| 2020-dd | 22 | +0.0026 | 9 / 13 | 1.000 | +0.4662 | 14 / 8 | 0.033 |
| 2013-op | 22 | -0.0016 | 10 / 9 | 0.717 | -0.1522 | 11 / 8 | 0.658 |
| 2020-ptc | 22 | -0.0007 | 7 / 15 | 0.290 | +0.0569 | 13 / 9 | 0.849 |
| RTF | 22 | +0.0056 | 13 / 9 | 0.353 | +0.1475 | 11 / 11 | 0.775 |
| 2020-id | 22 | +0.0520 | 15 / 7 | 0.021 | +1.7190 | 17 / 5 | 0.004 |
| 2020-pl | 22 | -0.0005 | 10 / 12 | 0.656 | +0.4146 | 20 / 2 | 0.000 |
| 2013-i | 22 | -0.0071 | 4 / 16 | 0.003 | -0.4783 | 4 / 16 | 0.003 |
| 2019 | 22 | +0.0042 | 11 / 11 | 0.371 | +0.5455 | 18 / 4 | 0.033 |
| 2017 | 22 | +0.0495 | 18 / 4 | 0.000 | +2.9048 | 20 / 2 | 0.000 |

### ours against original, per log (same seed; wins / losses = pairs where ours is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0007 | 15 / 7 | 0.068 | -0.0205 | 12 / 10 | 1.000 |
| 2020-dd | 22 | +0.0004 | 12 / 10 | 0.899 | +0.2489 | 16 / 6 | 0.222 |
| 2013-op | 22 | +0.0002 | 12 / 10 | 0.961 | +0.4003 | 14 / 8 | 0.026 |
| 2020-ptc | 22 | +0.0011 | 14 / 8 | 0.337 | +0.3200 | 16 / 6 | 0.042 |
| RTF | 22 | +0.0154 | 14 / 8 | 0.050 | +2.0910 | 18 / 4 | 0.001 |
| 2020-id | 22 | -0.0339 | 6 / 16 | 0.074 | -1.1082 | 7 / 15 | 0.050 |
| 2020-pl | 22 | +0.0018 | 14 / 8 | 0.054 | +0.6981 | 19 / 3 | 0.000 |
| 2013-i | 22 | -0.0007 | 7 / 3 | 0.720 | -0.1498 | 4 / 6 | 0.385 |
| 2019 | 22 | +0.0033 | 14 / 8 | 0.098 | +0.6806 | 20 / 2 | 0.001 |
| 2017 | 21 | +0.0446 | 16 / 5 | 0.001 | +2.8495 | 18 / 3 | 0.000 |

### ours_gnn against original, per log (same seed; wins / losses = pairs where ours_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0009 | 14 / 8 | 0.059 | +0.4583 | 19 / 3 | 0.000 |
| 2020-dd | 22 | +0.0056 | 16 / 6 | 0.000 | +1.0721 | 22 / 0 | 0.000 |
| 2013-op | 22 | +0.0014 | 16 / 6 | 0.262 | +0.4960 | 16 / 6 | 0.009 |
| 2020-ptc | 22 | +0.0033 | 19 / 3 | 0.001 | +0.6967 | 21 / 1 | 0.000 |
| RTF | 22 | +0.0251 | 18 / 4 | 0.000 | +2.5649 | 20 / 2 | 0.000 |
| 2020-id | 22 | +0.0447 | 12 / 10 | 0.424 | +1.6753 | 17 / 5 | 0.092 |
| 2020-pl | 22 | -0.0006 | 11 / 11 | 0.899 | +0.4416 | 19 / 3 | 0.001 |
| 2013-i | 22 | -0.0007 | 6 / 3 | 0.858 | -0.3594 | 3 / 19 | 0.004 |
| 2019 | 20 | +0.0066 | 14 / 6 | 0.033 | +0.8616 | 18 / 2 | 0.000 |
| 2017 | 22 | +0.0622 | 21 / 1 | 0.000 | +4.0863 | 22 / 0 | 0.000 |

### ours_gnn against ours, per log (same seed; wins / losses = pairs where ours_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0002 | 10 / 12 | 0.503 | +0.4787 | 17 / 5 | 0.001 |
| 2020-dd | 22 | +0.0053 | 19 / 3 | 0.000 | +0.8232 | 19 / 3 | 0.000 |
| 2013-op | 22 | +0.0012 | 7 / 12 | 0.903 | +0.0957 | 7 / 12 | 0.490 |
| 2020-ptc | 22 | +0.0022 | 16 / 6 | 0.010 | +0.3767 | 18 / 4 | 0.000 |
| RTF | 22 | +0.0097 | 16 / 6 | 0.013 | +0.4739 | 13 / 9 | 0.129 |
| 2020-id | 22 | +0.0785 | 18 / 4 | 0.000 | +2.7835 | 20 / 2 | 0.000 |
| 2020-pl | 22 | -0.0024 | 8 / 14 | 0.085 | -0.2565 | 9 / 13 | 0.028 |
| 2013-i | 22 | -0.0000 | 0 / 1 | 0.317 | -0.2096 | 0 / 14 | 0.000 |
| 2019 | 20 | +0.0047 | 13 / 7 | 0.277 | +0.3631 | 13 / 7 | 0.064 |
| 2017 | 21 | +0.0165 | 13 / 8 | 0.082 | +1.1679 | 17 / 4 | 0.003 |

### ours_gnn against original_gnn, per log (same seed; wins / losses = pairs where ours_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0029 | 20 / 2 | 0.000 | +0.5213 | 18 / 4 | 0.000 |
| 2020-dd | 22 | +0.0031 | 20 / 2 | 0.000 | +0.6058 | 21 / 1 | 0.000 |
| 2013-op | 22 | +0.0030 | 15 / 3 | 0.004 | +0.6483 | 16 / 2 | 0.002 |
| 2020-ptc | 22 | +0.0039 | 20 / 2 | 0.000 | +0.6398 | 22 / 0 | 0.000 |
| RTF | 22 | +0.0196 | 19 / 3 | 0.000 | +2.4174 | 20 / 2 | 0.000 |
| 2020-id | 22 | -0.0073 | 10 / 12 | 0.262 | -0.0438 | 13 / 9 | 0.633 |
| 2020-pl | 22 | -0.0001 | 14 / 8 | 0.503 | +0.0270 | 12 / 10 | 0.656 |
| 2013-i | 22 | +0.0064 | 18 / 3 | 0.013 | +0.1189 | 15 / 7 | 0.078 |
| 2019 | 20 | +0.0030 | 14 / 6 | 0.058 | +0.4345 | 14 / 6 | 0.003 |
| 2017 | 22 | +0.0127 | 17 / 5 | 0.004 | +1.1815 | 21 / 1 | 0.000 |

### original_gnn against ours, per log (same seed; wins / losses = pairs where original_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0026 | 3 / 19 | 0.000 | -0.0425 | 10 / 12 | 0.503 |
| 2020-dd | 22 | +0.0022 | 8 / 14 | 0.824 | +0.2174 | 11 / 11 | 0.545 |
| 2013-op | 22 | -0.0018 | 7 / 15 | 0.569 | -0.5525 | 3 / 19 | 0.003 |
| 2020-ptc | 22 | -0.0017 | 5 / 17 | 0.046 | -0.2631 | 6 / 16 | 0.033 |
| RTF | 22 | -0.0099 | 7 / 15 | 0.068 | -1.9436 | 2 / 20 | 0.000 |
| 2020-id | 22 | +0.0858 | 20 / 2 | 0.000 | +2.8273 | 20 / 2 | 0.000 |
| 2020-pl | 22 | -0.0023 | 2 / 20 | 0.004 | -0.2835 | 2 / 20 | 0.003 |
| 2013-i | 22 | -0.0064 | 3 / 18 | 0.013 | -0.3285 | 5 / 16 | 0.076 |
| 2019 | 22 | +0.0009 | 10 / 12 | 0.424 | -0.1352 | 9 / 13 | 0.371 |
| 2017 | 21 | +0.0032 | 8 / 13 | 0.683 | -0.0249 | 6 / 15 | 0.338 |

## Mean rank on mean F1 over 10 logs (1 = best)

- original: the GTM paper's GTM (as published): 3.10
- original_gnn: the GTM paper's GTM + GNN v3: 2.90
- ours: baseline + final choice on the full log, fast evaluation: 2.40
- ours_gnn: GNN v3, fast evaluation: 1.60
- Friedman test over the logs: p = 0.045

## Variants kept per log

| Log | original: the GTM paper's GTM (as published) | original_gnn: the GTM paper's GTM + GNN v3 | ours: baseline + final choice on the full log, fast evaluation | ours_gnn: GNN v3, fast evaluation |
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

| Log | original: the GTM paper's GTM (as published) | original_gnn: the GTM paper's GTM + GNN v3 | ours: baseline + final choice on the full log, fast evaluation | ours_gnn: GNN v3, fast evaluation |
|---|---|---|---|---|
| 2020-rfp | - | - | 2.0 / 39.0 | 2.0 / 39.0 |
| 2020-dd | - | - | 4.9 / 36.1 | 4.9 / 36.1 |
| 2013-op | - | - | 10.8 / 30.2 | 10.8 / 30.2 |
| 2020-ptc | - | - | 5.4 / 35.6 | 5.4 / 35.6 |
| RTF | - | - | 8.0 / 33.0 | 8.0 / 33.0 |
| 2020-id | - | - | 4.7 / 36.3 | 4.7 / 36.3 |
| 2020-pl | - | - | 3.7 / 37.3 | 3.7 / 37.3 |
| 2013-i | - | - | 4.4 / 36.6 | 4.4 / 36.6 |
| 2019 | - | - | 5.8 / 35.2 | 5.9 / 35.1 |
| 2017 | - | - | 13.3 / 27.7 | 13.5 / 27.5 |
