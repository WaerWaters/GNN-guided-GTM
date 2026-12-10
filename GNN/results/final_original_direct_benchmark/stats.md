# Benchmark of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | gnn_detail_joint | final_selection | mutation_count | gnn_step_model | gnn_step_detail_model | evaluation | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| original | 30 |  |  | 0.25 | 0.8 |  | 0.001 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | original | 0.1 | 0.4 | InductiveNoiseInjectionGenerator | 0.5 |
| original_gnn | 30 |  |  | 0.25 | 0.8 |  | 0.001 |  |  |  | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  |  | 2 | GNN/models/v1d_tree/weights.npz | GNN/models/v3d/weights.npz |  | original | 0.1 | 0.4 | InductiveNoiseInjectionGenerator | 0.5 |
| ours | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  | full |  |  |  | direct |  |  |  |  |  |
| ours_gnn | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v1d_tree/weights.npz | GNN/models/v3d/weights.npz | direct |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| original_gnn | original | f1 | +0.0659 | 217 | 0.000 |
| original_gnn | original | precision | +0.0995 | 217 | 0.000 |
| original_gnn | original | fitness | +0.0074 | 217 | 0.006 |
| original_gnn | original | simplicity | -0.0328 | 217 | 0.000 |
| original_gnn | original | generalization | -0.0108 | 217 | 0.000 |
| original_gnn | original | full_objective | +3.8736 | 217 | 0.000 |
| ours | original | f1 | +0.0609 | 217 | 0.000 |
| ours | original | precision | +0.0813 | 217 | 0.000 |
| ours | original | fitness | +0.0187 | 217 | 0.000 |
| ours | original | simplicity | -0.0235 | 217 | 0.000 |
| ours | original | generalization | +0.0096 | 217 | 0.001 |
| ours | original | full_objective | +4.0922 | 217 | 0.000 |
| ours_gnn | original | f1 | +0.0713 | 217 | 0.000 |
| ours_gnn | original | precision | +0.0976 | 217 | 0.000 |
| ours_gnn | original | fitness | +0.0197 | 217 | 0.000 |
| ours_gnn | original | simplicity | -0.0097 | 217 | 0.290 |
| ours_gnn | original | generalization | -0.0007 | 217 | 0.038 |
| ours_gnn | original | full_objective | +4.6624 | 217 | 0.000 |
| ours_gnn | ours | f1 | +0.0103 | 220 | 0.000 |
| ours_gnn | ours | precision | +0.0161 | 220 | 0.000 |
| ours_gnn | ours | fitness | +0.0010 | 220 | 0.077 |
| ours_gnn | ours | simplicity | +0.0139 | 220 | 0.003 |
| ours_gnn | ours | generalization | -0.0101 | 220 | 0.000 |
| ours_gnn | ours | full_objective | +0.5641 | 220 | 0.000 |
| ours_gnn | original_gnn | f1 | +0.0055 | 220 | 0.000 |
| ours_gnn | original_gnn | precision | -0.0018 | 220 | 0.024 |
| ours_gnn | original_gnn | fitness | +0.0124 | 220 | 0.000 |
| ours_gnn | original_gnn | simplicity | +0.0226 | 220 | 0.000 |
| ours_gnn | original_gnn | generalization | +0.0101 | 220 | 0.000 |
| ours_gnn | original_gnn | full_objective | +0.7907 | 220 | 0.000 |
| original_gnn | ours | f1 | +0.0049 | 220 | 0.002 |
| original_gnn | ours | precision | +0.0179 | 220 | 0.000 |
| original_gnn | ours | fitness | -0.0114 | 220 | 0.000 |
| original_gnn | ours | simplicity | -0.0087 | 220 | 0.111 |
| original_gnn | ours | generalization | -0.0202 | 220 | 0.000 |
| original_gnn | ours | full_objective | -0.2267 | 220 | 0.000 |

### original_gnn against original, per log (same seed; wins / losses = pairs where original_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0005 | 3 / 19 | 0.014 | +0.1962 | 10 / 12 | 0.443 |
| 2020-dd | 22 | +0.0119 | 12 / 10 | 0.337 | +0.9056 | 17 / 5 | 0.011 |
| 2013-op | 22 | -0.0031 | 11 / 9 | 0.765 | -0.0918 | 13 / 7 | 0.970 |
| 2020-ptc | 22 | +0.0003 | 9 / 13 | 0.610 | +0.1837 | 9 / 13 | 0.588 |
| RTF | 22 | +0.0087 | 13 / 9 | 0.248 | +0.4124 | 13 / 9 | 0.483 |
| 2020-id | 22 | +0.2007 | 22 / 0 | 0.000 | +9.8274 | 22 / 0 | 0.000 |
| 2020-pl | 22 | +0.2156 | 21 / 1 | 0.000 | +15.2187 | 21 / 1 | 0.000 |
| 2013-i | 22 | -0.0058 | 4 / 15 | 0.004 | -0.3755 | 4 / 15 | 0.005 |
| 2019 | 20 | +0.1683 | 20 / 0 | 0.000 | +8.4777 | 20 / 0 | 0.000 |
| 2017 | 21 | +0.0721 | 18 / 3 | 0.000 | +4.4256 | 18 / 3 | 0.000 |

### ours against original, per log (same seed; wins / losses = pairs where ours is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0027 | 17 / 5 | 0.017 | +0.3058 | 15 / 7 | 0.054 |
| 2020-dd | 22 | +0.0109 | 13 / 9 | 0.463 | +0.6501 | 13 / 9 | 0.610 |
| 2013-op | 22 | +0.0006 | 13 / 9 | 0.807 | +0.4245 | 14 / 8 | 0.020 |
| 2020-ptc | 22 | +0.0046 | 17 / 5 | 0.004 | +0.8004 | 20 / 2 | 0.000 |
| RTF | 22 | +0.0167 | 16 / 6 | 0.036 | +2.2088 | 18 / 4 | 0.001 |
| 2020-id | 22 | +0.1384 | 17 / 5 | 0.002 | +7.8776 | 20 / 2 | 0.000 |
| 2020-pl | 22 | +0.2318 | 22 / 0 | 0.000 | +16.9040 | 22 / 0 | 0.000 |
| 2013-i | 22 | -0.0007 | 7 / 3 | 0.720 | -0.1498 | 4 / 6 | 0.385 |
| 2019 | 20 | +0.1713 | 20 / 0 | 0.000 | +9.0138 | 20 / 0 | 0.000 |
| 2017 | 21 | +0.0414 | 20 / 1 | 0.000 | +3.2982 | 20 / 1 | 0.000 |

### ours_gnn against original, per log (same seed; wins / losses = pairs where ours_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0023 | 12 / 10 | 0.113 | +0.7279 | 21 / 1 | 0.000 |
| 2020-dd | 22 | +0.0160 | 22 / 0 | 0.000 | +1.5806 | 22 / 0 | 0.000 |
| 2013-op | 22 | -0.0008 | 13 / 8 | 0.794 | +0.4457 | 15 / 6 | 0.021 |
| 2020-ptc | 22 | +0.0058 | 20 / 2 | 0.000 | +0.9353 | 22 / 0 | 0.000 |
| RTF | 22 | +0.0233 | 17 / 5 | 0.001 | +2.1727 | 19 / 3 | 0.000 |
| 2020-id | 22 | +0.1955 | 22 / 0 | 0.000 | +9.8762 | 22 / 0 | 0.000 |
| 2020-pl | 22 | +0.2299 | 22 / 0 | 0.000 | +16.7159 | 22 / 0 | 0.000 |
| 2013-i | 22 | -0.0007 | 6 / 3 | 0.858 | -0.3594 | 3 / 19 | 0.004 |
| 2019 | 20 | +0.1705 | 20 / 0 | 0.000 | +9.1197 | 20 / 0 | 0.000 |
| 2017 | 21 | +0.0810 | 20 / 1 | 0.000 | +5.8698 | 21 / 0 | 0.000 |

### ours_gnn against ours, per log (same seed; wins / losses = pairs where ours_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0003 | 10 / 12 | 0.443 | +0.4221 | 18 / 4 | 0.000 |
| 2020-dd | 22 | +0.0051 | 18 / 4 | 0.000 | +0.9305 | 21 / 1 | 0.000 |
| 2013-op | 22 | -0.0014 | 5 / 15 | 0.099 | +0.0213 | 6 / 14 | 0.881 |
| 2020-ptc | 22 | +0.0012 | 14 / 8 | 0.046 | +0.1349 | 16 / 6 | 0.092 |
| RTF | 22 | +0.0065 | 17 / 5 | 0.021 | -0.0361 | 10 / 12 | 0.610 |
| 2020-id | 22 | +0.0571 | 17 / 5 | 0.000 | +1.9986 | 17 / 5 | 0.000 |
| 2020-pl | 22 | -0.0019 | 9 / 13 | 0.235 | -0.1881 | 11 / 11 | 0.166 |
| 2013-i | 22 | -0.0000 | 0 / 1 | 0.317 | -0.2096 | 0 / 14 | 0.000 |
| 2019 | 22 | -0.0006 | 15 / 7 | 0.388 | +0.1130 | 16 / 6 | 0.248 |
| 2017 | 22 | +0.0377 | 17 / 5 | 0.000 | +2.4541 | 19 / 3 | 0.000 |

### ours_gnn against original_gnn, per log (same seed; wins / losses = pairs where ours_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0028 | 20 / 2 | 0.000 | +0.5317 | 21 / 1 | 0.000 |
| 2020-dd | 22 | +0.0041 | 21 / 1 | 0.000 | +0.6750 | 19 / 3 | 0.000 |
| 2013-op | 22 | +0.0023 | 11 / 5 | 0.147 | +0.5375 | 15 / 1 | 0.001 |
| 2020-ptc | 22 | +0.0055 | 19 / 3 | 0.000 | +0.7516 | 22 / 0 | 0.000 |
| RTF | 22 | +0.0146 | 18 / 4 | 0.004 | +1.7603 | 18 / 4 | 0.001 |
| 2020-id | 22 | -0.0053 | 10 / 12 | 0.406 | +0.0488 | 12 / 10 | 0.633 |
| 2020-pl | 22 | +0.0143 | 21 / 1 | 0.000 | +1.4972 | 21 / 1 | 0.000 |
| 2013-i | 22 | +0.0051 | 17 / 3 | 0.023 | +0.0160 | 13 / 9 | 0.164 |
| 2019 | 22 | +0.0031 | 15 / 7 | 0.129 | +0.6950 | 17 / 5 | 0.009 |
| 2017 | 22 | +0.0085 | 16 / 6 | 0.006 | +1.3942 | 22 / 0 | 0.000 |

### original_gnn against ours, per log (same seed; wins / losses = pairs where original_gnn is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0032 | 1 / 21 | 0.000 | -0.1096 | 8 / 14 | 0.129 |
| 2020-dd | 22 | +0.0010 | 9 / 13 | 0.899 | +0.2555 | 12 / 10 | 0.262 |
| 2013-op | 22 | -0.0036 | 5 / 17 | 0.139 | -0.5162 | 3 / 19 | 0.004 |
| 2020-ptc | 22 | -0.0043 | 3 / 19 | 0.001 | -0.6167 | 1 / 21 | 0.000 |
| RTF | 22 | -0.0080 | 6 / 16 | 0.063 | -1.7964 | 3 / 19 | 0.001 |
| 2020-id | 22 | +0.0624 | 17 / 5 | 0.000 | +1.9498 | 17 / 5 | 0.000 |
| 2020-pl | 22 | -0.0162 | 1 / 21 | 0.000 | -1.6853 | 1 / 21 | 0.000 |
| 2013-i | 22 | -0.0051 | 3 / 17 | 0.024 | -0.2256 | 6 / 14 | 0.142 |
| 2019 | 22 | -0.0036 | 6 / 16 | 0.021 | -0.5821 | 4 / 18 | 0.001 |
| 2017 | 22 | +0.0292 | 13 / 9 | 0.036 | +1.0600 | 11 / 11 | 0.105 |

## Mean rank on mean F1 over 10 logs (1 = best)

- original: BO on the paper's 3 logs: 3.40
- original_gnn: the GTM paper's GTM + GNN v3: 2.90
- ours: baseline + final choice on the full log, direct evaluation: 1.90
- ours_gnn: GNN v3, direct evaluation: 1.80
- Friedman test over the logs: p = 0.012

## Variants kept per log

| Log | original: BO on the paper's 3 logs | original_gnn: the GTM paper's GTM + GNN v3 | ours: baseline + final choice on the full log, direct evaluation | ours_gnn: GNN v3, direct evaluation |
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

| Log | original: BO on the paper's 3 logs | original_gnn: the GTM paper's GTM + GNN v3 | ours: baseline + final choice on the full log, direct evaluation | ours_gnn: GNN v3, direct evaluation |
|---|---|---|---|---|
| 2020-rfp | - | - | 2.0 / 39.0 | 2.0 / 39.0 |
| 2020-dd | - | - | 4.9 / 36.1 | 4.9 / 36.1 |
| 2013-op | - | - | 10.8 / 30.2 | 10.8 / 30.2 |
| 2020-ptc | - | - | 5.4 / 35.6 | 5.4 / 35.6 |
| RTF | - | - | 8.0 / 33.0 | 8.0 / 33.0 |
| 2020-id | - | - | 4.7 / 36.3 | 4.7 / 36.3 |
| 2020-pl | - | - | 3.7 / 37.3 | 3.7 / 37.3 |
| 2013-i | - | - | 4.4 / 36.6 | 4.4 / 36.6 |
| 2019 | - | - | 5.8 / 35.2 | 5.8 / 35.2 |
| 2017 | - | - | 13.5 / 27.5 | 13.5 / 27.5 |
