# Benchmark of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | gnn_detail_joint | final_selection | mutation_count | gnn_step_model | gnn_step_detail_model | evaluation | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| original | 30 |  |  | 0.25 | 0.8 |  | 0.001 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | original | 0.1 | 0.4 | InductiveNoiseInjectionGenerator | 0.5 |
| original_gnn | 30 |  |  | 0.25 | 0.8 |  | 0.001 |  |  |  | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  |  | 2 | GNN/models/v1d_tree/weights.npz | GNN/models/v3d/weights.npz |  | original | 0.1 | 0.4 | InductiveNoiseInjectionGenerator | 0.5 |
| ours | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  | full |  |  |  | fast |  |  |  |  |  |
| ours_gnn | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v1d_tree/weights.npz | GNN/models/v3d/weights.npz | fast |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s per run: each run without a time limit stopped at 60 s, the tree it had then; stagnation limit 50)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| original_gnn | original | f1 | +0.0737 | 220 | 0.000 |
| original_gnn | original | precision | +0.1100 | 220 | 0.000 |
| original_gnn | original | fitness | +0.0093 | 220 | 0.045 |
| original_gnn | original | simplicity | -0.0346 | 220 | 0.000 |
| original_gnn | original | generalization | -0.0127 | 220 | 0.000 |
| original_gnn | original | full_objective | +4.1835 | 220 | 0.000 |
| ours | original | f1 | +0.0685 | 219 | 0.000 |
| ours | original | precision | +0.0926 | 219 | 0.000 |
| ours | original | fitness | +0.0199 | 219 | 0.000 |
| ours | original | simplicity | -0.0283 | 219 | 0.000 |
| ours | original | generalization | +0.0060 | 219 | 0.282 |
| ours | original | full_objective | +4.4507 | 219 | 0.000 |
| ours_gnn | original | f1 | +0.0782 | 219 | 0.000 |
| ours_gnn | original | precision | +0.1065 | 219 | 0.000 |
| ours_gnn | original | fitness | +0.0220 | 219 | 0.000 |
| ours_gnn | original | simplicity | -0.0108 | 219 | 0.170 |
| ours_gnn | original | generalization | +0.0005 | 219 | 0.273 |
| ours_gnn | original | full_objective | +4.9880 | 219 | 0.000 |
| ours_gnn | ours | f1 | +0.0112 | 218 | 0.000 |
| ours_gnn | ours | precision | +0.0161 | 218 | 0.000 |
| ours_gnn | ours | fitness | +0.0021 | 218 | 0.012 |
| ours_gnn | ours | simplicity | +0.0170 | 218 | 0.000 |
| ours_gnn | ours | generalization | -0.0055 | 218 | 0.007 |
| ours_gnn | ours | full_objective | +0.5887 | 218 | 0.000 |
| ours_gnn | original_gnn | f1 | +0.0060 | 219 | 0.000 |
| ours_gnn | original_gnn | precision | -0.0013 | 219 | 0.097 |
| ours_gnn | original_gnn | fitness | +0.0127 | 219 | 0.000 |
| ours_gnn | original_gnn | simplicity | +0.0237 | 219 | 0.000 |
| ours_gnn | original_gnn | generalization | +0.0135 | 219 | 0.000 |
| ours_gnn | original_gnn | full_objective | +0.8594 | 219 | 0.000 |
| original_gnn | ours | f1 | +0.0052 | 219 | 0.002 |
| original_gnn | ours | precision | +0.0173 | 219 | 0.000 |
| original_gnn | ours | fitness | -0.0106 | 219 | 0.000 |
| original_gnn | ours | simplicity | -0.0060 | 219 | 0.358 |
| original_gnn | ours | generalization | -0.0188 | 219 | 0.000 |
| original_gnn | ours | full_objective | -0.2700 | 219 | 0.000 |

### original_gnn against original, per log (same seed; wins / losses = pairs where original_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0020 | 3 / 19 | 0.000 | -0.0630 | 11 / 10 | 0.394 |
| 2020-dd | 22 | +0.0026 | 9 / 13 | 1.000 | +0.4662 | 14 / 8 | 0.033 |
| 2013-op | 22 | -0.0016 | 10 / 9 | 0.717 | -0.1522 | 11 / 8 | 0.658 |
| 2020-ptc | 22 | -0.0007 | 7 / 15 | 0.290 | +0.0616 | 13 / 9 | 0.824 |
| RTF | 22 | +0.0056 | 13 / 9 | 0.353 | +0.1475 | 11 / 11 | 0.775 |
| 2020-id | 22 | +0.2159 | 22 / 0 | 0.000 | +10.8695 | 22 / 0 | 0.000 |
| 2020-pl | 22 | +0.2112 | 22 / 0 | 0.000 | +15.4965 | 22 / 0 | 0.000 |
| 2013-i | 22 | -0.0071 | 4 / 16 | 0.003 | -0.4783 | 4 / 16 | 0.003 |
| 2019 | 22 | +0.2516 | 21 / 1 | 0.000 | +11.1816 | 21 / 1 | 0.000 |
| 2017 | 22 | +0.0620 | 20 / 2 | 0.000 | +4.3058 | 21 / 1 | 0.000 |

### ours against original, per log (same seed; wins / losses = pairs where ours is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0007 | 15 / 7 | 0.068 | -0.0205 | 12 / 10 | 1.000 |
| 2020-dd | 22 | +0.0004 | 12 / 10 | 0.899 | +0.2489 | 16 / 6 | 0.222 |
| 2013-op | 22 | +0.0002 | 12 / 10 | 0.961 | +0.4003 | 14 / 8 | 0.026 |
| 2020-ptc | 22 | +0.0010 | 13 / 9 | 0.371 | +0.3248 | 16 / 6 | 0.039 |
| RTF | 22 | +0.0147 | 13 / 9 | 0.063 | +1.9220 | 18 / 4 | 0.001 |
| 2020-id | 22 | +0.1316 | 19 / 3 | 0.006 | +8.2228 | 20 / 2 | 0.000 |
| 2020-pl | 22 | +0.2233 | 22 / 0 | 0.000 | +17.0020 | 22 / 0 | 0.000 |
| 2013-i | 22 | -0.0007 | 7 / 3 | 0.720 | -0.1498 | 4 / 6 | 0.385 |
| 2019 | 22 | +0.2559 | 22 / 0 | 0.000 | +12.1466 | 22 / 0 | 0.000 |
| 2017 | 21 | +0.0578 | 19 / 2 | 0.000 | +4.4081 | 21 / 0 | 0.000 |

### ours_gnn against original, per log (same seed; wins / losses = pairs where ours_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0009 | 14 / 8 | 0.059 | +0.4583 | 19 / 3 | 0.000 |
| 2020-dd | 22 | +0.0056 | 16 / 6 | 0.000 | +1.0721 | 22 / 0 | 0.000 |
| 2013-op | 22 | +0.0014 | 16 / 6 | 0.262 | +0.4960 | 16 / 6 | 0.009 |
| 2020-ptc | 22 | +0.0032 | 18 / 4 | 0.003 | +0.7015 | 21 / 1 | 0.000 |
| RTF | 22 | +0.0242 | 18 / 4 | 0.000 | +2.4151 | 20 / 2 | 0.000 |
| 2020-id | 22 | +0.2101 | 21 / 1 | 0.000 | +11.0063 | 22 / 0 | 0.000 |
| 2020-pl | 22 | +0.2209 | 22 / 0 | 0.000 | +16.7455 | 22 / 0 | 0.000 |
| 2013-i | 22 | -0.0007 | 6 / 3 | 0.858 | -0.3594 | 3 / 19 | 0.004 |
| 2019 | 21 | +0.2491 | 19 / 2 | 0.000 | +12.0818 | 21 / 0 | 0.000 |
| 2017 | 22 | +0.0746 | 22 / 0 | 0.000 | +5.5851 | 22 / 0 | 0.000 |

### ours_gnn against ours, per log (same seed; wins / losses = pairs where ours_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0002 | 10 / 12 | 0.503 | +0.4787 | 17 / 5 | 0.001 |
| 2020-dd | 22 | +0.0053 | 19 / 3 | 0.000 | +0.8232 | 19 / 3 | 0.000 |
| 2013-op | 22 | +0.0012 | 7 / 12 | 0.903 | +0.0957 | 7 / 12 | 0.490 |
| 2020-ptc | 22 | +0.0022 | 16 / 6 | 0.010 | +0.3767 | 18 / 4 | 0.000 |
| RTF | 22 | +0.0095 | 17 / 5 | 0.005 | +0.4931 | 13 / 9 | 0.156 |
| 2020-id | 22 | +0.0785 | 18 / 4 | 0.000 | +2.7835 | 20 / 2 | 0.000 |
| 2020-pl | 22 | -0.0024 | 8 / 14 | 0.085 | -0.2565 | 9 / 13 | 0.028 |
| 2013-i | 22 | -0.0000 | 0 / 1 | 0.317 | -0.2096 | 0 / 14 | 0.000 |
| 2019 | 21 | +0.0010 | 12 / 9 | 0.919 | +0.1388 | 11 / 10 | 0.452 |
| 2017 | 21 | +0.0161 | 12 / 9 | 0.203 | +1.1689 | 17 / 4 | 0.003 |

### ours_gnn against original_gnn, per log (same seed; wins / losses = pairs where ours_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0029 | 20 / 2 | 0.000 | +0.5213 | 18 / 4 | 0.000 |
| 2020-dd | 22 | +0.0031 | 20 / 2 | 0.000 | +0.6058 | 21 / 1 | 0.000 |
| 2013-op | 22 | +0.0030 | 15 / 3 | 0.004 | +0.6483 | 16 / 2 | 0.002 |
| 2020-ptc | 22 | +0.0039 | 20 / 2 | 0.000 | +0.6398 | 22 / 0 | 0.000 |
| RTF | 22 | +0.0186 | 18 / 4 | 0.001 | +2.2676 | 19 / 3 | 0.000 |
| 2020-id | 22 | -0.0058 | 12 / 10 | 0.702 | +0.1368 | 13 / 9 | 0.424 |
| 2020-pl | 22 | +0.0097 | 19 / 3 | 0.000 | +1.2490 | 20 / 2 | 0.000 |
| 2013-i | 22 | +0.0064 | 18 / 3 | 0.013 | +0.1189 | 15 / 7 | 0.078 |
| 2019 | 21 | +0.0054 | 15 / 6 | 0.050 | +1.1404 | 17 / 4 | 0.001 |
| 2017 | 22 | +0.0126 | 18 / 4 | 0.002 | +1.2792 | 21 / 1 | 0.000 |

### original_gnn against ours, per log (same seed; wins / losses = pairs where original_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0026 | 3 / 19 | 0.000 | -0.0425 | 10 / 12 | 0.503 |
| 2020-dd | 22 | +0.0022 | 8 / 14 | 0.824 | +0.2174 | 11 / 11 | 0.545 |
| 2013-op | 22 | -0.0018 | 7 / 15 | 0.569 | -0.5525 | 3 / 19 | 0.003 |
| 2020-ptc | 22 | -0.0017 | 5 / 17 | 0.046 | -0.2631 | 6 / 16 | 0.033 |
| RTF | 22 | -0.0091 | 8 / 14 | 0.121 | -1.7745 | 3 / 19 | 0.000 |
| 2020-id | 22 | +0.0844 | 20 / 2 | 0.000 | +2.6467 | 18 / 4 | 0.000 |
| 2020-pl | 22 | -0.0121 | 2 / 20 | 0.000 | -1.5055 | 2 / 20 | 0.000 |
| 2013-i | 22 | -0.0064 | 3 / 18 | 0.013 | -0.3285 | 5 / 16 | 0.076 |
| 2019 | 22 | -0.0043 | 7 / 15 | 0.019 | -0.9650 | 2 / 20 | 0.000 |
| 2017 | 21 | +0.0029 | 7 / 14 | 0.517 | -0.1263 | 4 / 17 | 0.137 |

## Mean rank on mean F1 over 10 logs (1 = best)

- original: the GTM paper's GTM (as published): 3.40
- original_gnn: the GTM paper's GTM + GNN v3: 3.00
- ours: baseline + final choice on the full log, fast evaluation: 2.20
- ours_gnn: GNN v3, fast evaluation: 1.40
- Friedman test over the logs: p = 0.003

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
