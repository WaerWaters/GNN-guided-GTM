# Benchmark of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | gnn_detail_joint | final_selection | mutation_count | gnn_step_model | gnn_step_detail_model | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| baseline_full | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  | full |  |  |  |  |  |  |  |  |
| gnn_v2 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  |  |  |  |  |  |  |  |  |  |
| gnn_v2_full | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full |  |  |  |  |  |  |  |  |
| gnn_v3c_k2 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 |  |  |  |  |  |  |  |
| gnn_v3 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v1d_tree/weights.npz | GNN/models/v3d/weights.npz |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| baseline_full | baseline | f1 | +0.0011 | 220 | 0.089 |
| baseline_full | baseline | precision | -0.0019 | 220 | 0.237 |
| baseline_full | baseline | fitness | +0.0050 | 220 | 0.077 |
| baseline_full | baseline | simplicity | +0.0041 | 220 | 0.150 |
| baseline_full | baseline | generalization | +0.0096 | 220 | 0.202 |
| baseline_full | baseline | full_objective | +0.2574 | 220 | 0.004 |
| gnn_v2 | baseline | f1 | +0.0040 | 220 | 0.087 |
| gnn_v2 | baseline | precision | +0.0077 | 220 | 0.073 |
| gnn_v2 | baseline | fitness | -0.0008 | 220 | 0.419 |
| gnn_v2 | baseline | simplicity | -0.0004 | 220 | 0.890 |
| gnn_v2 | baseline | generalization | -0.0139 | 220 | 0.000 |
| gnn_v2 | baseline | full_objective | +0.1590 | 220 | 0.071 |
| gnn_v2_full | baseline | f1 | +0.0093 | 220 | 0.000 |
| gnn_v2_full | baseline | precision | +0.0114 | 220 | 0.000 |
| gnn_v2_full | baseline | fitness | +0.0056 | 220 | 0.007 |
| gnn_v2_full | baseline | simplicity | +0.0054 | 220 | 0.256 |
| gnn_v2_full | baseline | generalization | -0.0033 | 220 | 0.000 |
| gnn_v2_full | baseline | full_objective | +0.6459 | 220 | 0.000 |
| gnn_v3c_k2 | baseline | f1 | +0.0099 | 218 | 0.000 |
| gnn_v3c_k2 | baseline | precision | +0.0105 | 218 | 0.000 |
| gnn_v3c_k2 | baseline | fitness | +0.0077 | 218 | 0.000 |
| gnn_v3c_k2 | baseline | simplicity | +0.0114 | 218 | 0.024 |
| gnn_v3c_k2 | baseline | generalization | +0.0029 | 218 | 0.080 |
| gnn_v3c_k2 | baseline | full_objective | +0.7428 | 218 | 0.000 |
| gnn_v3 | baseline | f1 | +0.0100 | 220 | 0.000 |
| gnn_v3 | baseline | precision | +0.0111 | 220 | 0.000 |
| gnn_v3 | baseline | fitness | +0.0075 | 220 | 0.000 |
| gnn_v3 | baseline | simplicity | +0.0107 | 220 | 0.032 |
| gnn_v3 | baseline | generalization | -0.0003 | 220 | 0.006 |
| gnn_v3 | baseline | full_objective | +0.7369 | 220 | 0.000 |
| gnn_v3 | gnn_v2 | f1 | +0.0060 | 220 | 0.000 |
| gnn_v3 | gnn_v2 | precision | +0.0033 | 220 | 0.000 |
| gnn_v3 | gnn_v2 | fitness | +0.0083 | 220 | 0.000 |
| gnn_v3 | gnn_v2 | simplicity | +0.0111 | 220 | 0.020 |
| gnn_v3 | gnn_v2 | generalization | +0.0135 | 220 | 0.004 |
| gnn_v3 | gnn_v2 | full_objective | +0.5779 | 220 | 0.000 |
| gnn_v2_full | gnn_v2 | f1 | +0.0053 | 220 | 0.000 |
| gnn_v2_full | gnn_v2 | precision | +0.0037 | 220 | 0.005 |
| gnn_v2_full | gnn_v2 | fitness | +0.0064 | 220 | 0.000 |
| gnn_v2_full | gnn_v2 | simplicity | +0.0058 | 220 | 0.267 |
| gnn_v2_full | gnn_v2 | generalization | +0.0106 | 220 | 0.097 |
| gnn_v2_full | gnn_v2 | full_objective | +0.4869 | 220 | 0.000 |
| gnn_v3c_k2 | gnn_v2_full | f1 | +0.0004 | 218 | 0.009 |
| gnn_v3c_k2 | gnn_v2_full | precision | -0.0010 | 218 | 0.860 |
| gnn_v3c_k2 | gnn_v2_full | fitness | +0.0019 | 218 | 0.000 |
| gnn_v3c_k2 | gnn_v2_full | simplicity | +0.0061 | 218 | 0.155 |
| gnn_v3c_k2 | gnn_v2_full | generalization | +0.0060 | 218 | 0.039 |
| gnn_v3c_k2 | gnn_v2_full | full_objective | +0.0777 | 218 | 0.028 |
| gnn_v3 | gnn_v3c_k2 | f1 | +0.0002 | 218 | 0.535 |
| gnn_v3 | gnn_v3c_k2 | precision | +0.0006 | 218 | 0.737 |
| gnn_v3 | gnn_v3c_k2 | fitness | -0.0001 | 218 | 0.207 |
| gnn_v3 | gnn_v3c_k2 | simplicity | -0.0006 | 218 | 0.789 |
| gnn_v3 | gnn_v3c_k2 | generalization | -0.0032 | 218 | 0.185 |
| gnn_v3 | gnn_v3c_k2 | full_objective | +0.0021 | 218 | 0.808 |
| gnn_v3 | baseline_full | f1 | +0.0089 | 220 | 0.000 |
| gnn_v3 | baseline_full | precision | +0.0130 | 220 | 0.000 |
| gnn_v3 | baseline_full | fitness | +0.0026 | 220 | 0.000 |
| gnn_v3 | baseline_full | simplicity | +0.0066 | 220 | 0.491 |
| gnn_v3 | baseline_full | generalization | -0.0099 | 220 | 0.000 |
| gnn_v3 | baseline_full | full_objective | +0.4796 | 220 | 0.000 |

### baseline_full against baseline, per log (same seed; wins / losses = pairs where baseline_full is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0003 | 7 / 15 | 0.305 | +0.1698 | 15 / 7 | 0.137 |
| 2020-dd | 22 | +0.0006 | 10 / 12 | 0.588 | -0.0254 | 12 / 10 | 0.824 |
| 2013-op | 22 | +0.0026 | 22 / 0 | 0.000 | +0.2936 | 22 / 0 | 0.000 |
| 2020-ptc | 22 | -0.0014 | 8 / 14 | 0.147 | -0.1252 | 10 / 12 | 0.371 |
| RTF | 22 | +0.0007 | 5 / 5 | 0.799 | +0.3038 | 7 / 3 | 0.139 |
| 2020-id | 22 | -0.0115 | 9 / 13 | 0.849 | -0.5977 | 10 / 12 | 0.874 |
| 2020-pl | 22 | -0.0013 | 9 / 13 | 0.105 | -0.1837 | 9 / 13 | 0.166 |
| 2013-i | 22 | +0.0333 | 22 / 0 | 0.000 | +3.2375 | 22 / 0 | 0.000 |
| 2019 | 22 | -0.0147 | 9 / 13 | 0.406 | -0.6027 | 8 / 14 | 0.063 |
| 2017 | 22 | +0.0034 | 11 / 11 | 0.679 | +0.1036 | 12 / 10 | 0.824 |

### gnn_v2 against baseline, per log (same seed; wins / losses = pairs where gnn_v2 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0003 | 10 / 12 | 0.463 | +0.3438 | 16 / 6 | 0.001 |
| 2020-dd | 22 | +0.0023 | 14 / 8 | 0.121 | +0.3421 | 15 / 7 | 0.046 |
| 2013-op | 22 | -0.0033 | 6 / 12 | 0.136 | -0.4064 | 5 / 13 | 0.039 |
| 2020-ptc | 22 | +0.0010 | 16 / 6 | 0.033 | -0.0408 | 7 / 15 | 0.371 |
| RTF | 22 | +0.0050 | 14 / 8 | 0.187 | +0.2352 | 16 / 6 | 0.305 |
| 2020-id | 22 | +0.0229 | 18 / 4 | 0.001 | +1.3651 | 18 / 4 | 0.001 |
| 2020-pl | 22 | -0.0037 | 8 / 14 | 0.030 | -0.2863 | 10 / 12 | 0.039 |
| 2013-i | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| 2019 | 22 | +0.0152 | 8 / 14 | 0.176 | -0.1113 | 8 / 14 | 0.290 |
| 2017 | 22 | +0.0004 | 12 / 10 | 0.424 | +0.1485 | 13 / 9 | 0.337 |

### gnn_v2_full against baseline, per log (same seed; wins / losses = pairs where gnn_v2_full is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0003 | 11 / 11 | 0.799 | +0.2674 | 16 / 6 | 0.009 |
| 2020-dd | 22 | +0.0022 | 14 / 8 | 0.074 | +0.4630 | 16 / 6 | 0.004 |
| 2013-op | 22 | -0.0014 | 10 / 11 | 0.336 | +0.0116 | 10 / 11 | 0.902 |
| 2020-ptc | 22 | +0.0006 | 16 / 6 | 0.079 | -0.0170 | 10 / 12 | 0.656 |
| RTF | 22 | +0.0060 | 13 / 9 | 0.276 | +0.4727 | 17 / 5 | 0.121 |
| 2020-id | 22 | +0.0217 | 19 / 3 | 0.003 | +1.2137 | 17 / 5 | 0.004 |
| 2020-pl | 22 | -0.0015 | 7 / 15 | 0.033 | -0.1905 | 11 / 11 | 0.063 |
| 2013-i | 22 | +0.0333 | 22 / 0 | 0.000 | +3.0600 | 22 / 0 | 0.000 |
| 2019 | 22 | +0.0175 | 12 / 10 | 1.000 | +0.0606 | 14 / 8 | 0.588 |
| 2017 | 22 | +0.0142 | 13 / 9 | 0.187 | +1.1176 | 16 / 6 | 0.033 |

### gnn_v3c_k2 against baseline, per log (same seed; wins / losses = pairs where gnn_v3c_k2 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0003 | 11 / 11 | 0.799 | +0.4268 | 18 / 4 | 0.000 |
| 2020-dd | 22 | +0.0043 | 16 / 6 | 0.003 | +0.7406 | 21 / 1 | 0.000 |
| 2013-op | 22 | +0.0012 | 7 / 6 | 0.194 | +0.2860 | 8 / 5 | 0.074 |
| 2020-ptc | 22 | +0.0010 | 14 / 8 | 0.054 | +0.1015 | 13 / 9 | 0.388 |
| RTF | 22 | +0.0097 | 17 / 5 | 0.016 | +0.5253 | 15 / 7 | 0.147 |
| 2020-id | 22 | +0.0135 | 14 / 8 | 0.079 | +0.9294 | 15 / 7 | 0.036 |
| 2020-pl | 22 | -0.0014 | 8 / 14 | 0.025 | -0.1587 | 9 / 13 | 0.063 |
| 2013-i | 22 | +0.0333 | 22 / 0 | 0.000 | +3.0279 | 22 / 0 | 0.000 |
| 2019 | 20 | +0.0213 | 16 / 4 | 0.014 | +0.2542 | 15 / 5 | 0.030 |
| 2017 | 22 | +0.0170 | 14 / 8 | 0.085 | +1.2505 | 19 / 3 | 0.000 |

### gnn_v3 against baseline, per log (same seed; wins / losses = pairs where gnn_v3 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0001 | 10 / 12 | 0.824 | +0.3649 | 17 / 5 | 0.001 |
| 2020-dd | 22 | +0.0039 | 12 / 10 | 0.092 | +0.7409 | 18 / 4 | 0.000 |
| 2013-op | 22 | +0.0009 | 8 / 5 | 0.345 | +0.2820 | 10 / 3 | 0.023 |
| 2020-ptc | 22 | +0.0008 | 12 / 10 | 0.198 | +0.1495 | 14 / 8 | 0.113 |
| RTF | 22 | +0.0108 | 18 / 4 | 0.007 | +0.5328 | 16 / 6 | 0.085 |
| 2020-id | 22 | +0.0205 | 17 / 5 | 0.002 | +1.2223 | 18 / 4 | 0.002 |
| 2020-pl | 22 | -0.0014 | 8 / 14 | 0.222 | -0.1256 | 13 / 9 | 0.524 |
| 2013-i | 22 | +0.0333 | 22 / 0 | 0.000 | +3.0279 | 22 / 0 | 0.000 |
| 2019 | 22 | +0.0202 | 18 / 4 | 0.006 | +0.2945 | 18 / 4 | 0.007 |
| 2017 | 22 | +0.0115 | 14 / 8 | 0.105 | +0.8801 | 17 / 5 | 0.036 |

### gnn_v3 against gnn_v2, per log (same seed; wins / losses = pairs where gnn_v3 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0004 | 7 / 15 | 0.176 | +0.0211 | 10 / 12 | 0.949 |
| 2020-dd | 22 | +0.0016 | 14 / 8 | 0.290 | +0.3988 | 16 / 6 | 0.004 |
| 2013-op | 22 | +0.0042 | 14 / 6 | 0.017 | +0.6884 | 17 / 3 | 0.000 |
| 2020-ptc | 22 | -0.0002 | 10 / 12 | 0.262 | +0.1902 | 19 / 3 | 0.001 |
| RTF | 22 | +0.0058 | 19 / 3 | 0.007 | +0.2976 | 10 / 12 | 0.733 |
| 2020-id | 22 | -0.0024 | 10 / 12 | 0.524 | -0.1428 | 8 / 14 | 0.588 |
| 2020-pl | 22 | +0.0023 | 16 / 6 | 0.025 | +0.1608 | 14 / 8 | 0.105 |
| 2013-i | 22 | +0.0333 | 22 / 0 | 0.000 | +3.0279 | 22 / 0 | 0.000 |
| 2019 | 22 | +0.0050 | 18 / 4 | 0.001 | +0.4058 | 17 / 5 | 0.003 |
| 2017 | 22 | +0.0111 | 14 / 8 | 0.210 | +0.7316 | 16 / 6 | 0.059 |

### gnn_v2_full against gnn_v2, per log (same seed; wins / losses = pairs where gnn_v2_full is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0001 | 11 / 11 | 0.949 | -0.0764 | 9 / 13 | 0.463 |
| 2020-dd | 22 | -0.0001 | 13 / 9 | 0.545 | +0.1209 | 13 / 9 | 0.187 |
| 2013-op | 22 | +0.0019 | 16 / 6 | 0.081 | +0.4180 | 21 / 1 | 0.000 |
| 2020-ptc | 22 | -0.0004 | 5 / 16 | 0.039 | +0.0238 | 11 / 10 | 0.741 |
| RTF | 22 | +0.0010 | 13 / 6 | 0.520 | +0.2376 | 16 / 3 | 0.016 |
| 2020-id | 22 | -0.0012 | 12 / 10 | 0.799 | -0.1514 | 10 / 12 | 0.656 |
| 2020-pl | 22 | +0.0022 | 12 / 10 | 0.235 | +0.0958 | 12 / 10 | 0.388 |
| 2013-i | 22 | +0.0333 | 22 / 0 | 0.000 | +3.0600 | 22 / 0 | 0.000 |
| 2019 | 22 | +0.0023 | 15 / 7 | 0.079 | +0.1719 | 14 / 8 | 0.105 |
| 2017 | 22 | +0.0138 | 12 / 10 | 0.463 | +0.9691 | 14 / 8 | 0.121 |

### gnn_v3c_k2 against gnn_v2_full, per log (same seed; wins / losses = pairs where gnn_v3c_k2 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0000 | 11 / 11 | 0.702 | +0.1594 | 13 / 9 | 0.129 |
| 2020-dd | 22 | +0.0021 | 14 / 8 | 0.105 | +0.2776 | 15 / 7 | 0.046 |
| 2013-op | 22 | +0.0025 | 13 / 8 | 0.107 | +0.2744 | 16 / 5 | 0.006 |
| 2020-ptc | 22 | +0.0005 | 14 / 8 | 0.074 | +0.1185 | 15 / 7 | 0.030 |
| RTF | 22 | +0.0037 | 15 / 6 | 0.030 | +0.0526 | 10 / 11 | 0.768 |
| 2020-id | 22 | -0.0082 | 9 / 13 | 0.290 | -0.2843 | 11 / 11 | 0.702 |
| 2020-pl | 22 | +0.0001 | 12 / 10 | 1.000 | +0.0318 | 12 / 10 | 0.750 |
| 2013-i | 22 | +0.0000 | 0 / 0 | 1.000 | -0.0321 | 0 / 2 | 0.157 |
| 2019 | 20 | +0.0009 | 11 / 9 | 0.388 | +0.0433 | 8 / 12 | 0.898 |
| 2017 | 22 | +0.0028 | 15 / 7 | 0.129 | +0.1329 | 10 / 12 | 1.000 |

### gnn_v3 against gnn_v3c_k2, per log (same seed; wins / losses = pairs where gnn_v3 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0004 | 12 / 10 | 0.443 | -0.0619 | 9 / 13 | 0.371 |
| 2020-dd | 22 | -0.0004 | 8 / 14 | 0.222 | +0.0003 | 14 / 8 | 0.849 |
| 2013-op | 22 | -0.0002 | 8 / 8 | 0.856 | -0.0040 | 9 / 7 | 0.979 |
| 2020-ptc | 22 | -0.0002 | 10 / 12 | 0.290 | +0.0480 | 12 / 10 | 0.588 |
| RTF | 22 | +0.0011 | 10 / 12 | 0.633 | +0.0075 | 10 / 12 | 0.824 |
| 2020-id | 22 | +0.0070 | 13 / 9 | 0.371 | +0.2929 | 12 / 10 | 0.424 |
| 2020-pl | 22 | -0.0000 | 12 / 10 | 0.656 | +0.0331 | 10 / 12 | 0.874 |
| 2013-i | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| 2019 | 20 | +0.0009 | 10 / 10 | 0.756 | +0.0827 | 10 / 10 | 0.546 |
| 2017 | 22 | -0.0055 | 9 / 13 | 0.371 | -0.3704 | 13 / 9 | 0.524 |

### gnn_v3 against baseline_full, per log (same seed; wins / losses = pairs where gnn_v3 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0002 | 12 / 10 | 0.775 | +0.1951 | 15 / 7 | 0.105 |
| 2020-dd | 22 | +0.0033 | 16 / 6 | 0.005 | +0.7663 | 20 / 2 | 0.000 |
| 2013-op | 22 | -0.0017 | 5 / 16 | 0.118 | -0.0116 | 6 / 15 | 0.563 |
| 2020-ptc | 22 | +0.0022 | 17 / 5 | 0.003 | +0.2747 | 17 / 5 | 0.004 |
| RTF | 22 | +0.0101 | 20 / 2 | 0.000 | +0.2290 | 14 / 8 | 0.321 |
| 2020-id | 22 | +0.0321 | 17 / 5 | 0.002 | +1.8200 | 18 / 4 | 0.003 |
| 2020-pl | 22 | -0.0002 | 12 / 10 | 0.899 | +0.0581 | 12 / 10 | 0.849 |
| 2013-i | 22 | -0.0000 | 0 / 1 | 0.317 | -0.2096 | 0 / 14 | 0.000 |
| 2019 | 22 | +0.0349 | 19 / 3 | 0.000 | +0.8973 | 18 / 4 | 0.000 |
| 2017 | 22 | +0.0081 | 12 / 10 | 0.305 | +0.7764 | 17 / 5 | 0.006 |

## Mean rank on mean F1 over 10 logs (1 = best)

- baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 4.70
- baseline_full: baseline + final choice on the full log: 4.20
- gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2): 4.00
- gnn_v2_full: GNN v2 + final choice on the full log: 3.10
- gnn_v3c_k2: GNN v2 + A, always two mutations: 2.10
- gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model: 2.90
- Friedman test over the logs: p = 0.016

## Variants kept per log

| Log | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | baseline_full: baseline + final choice on the full log | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | gnn_v2_full: GNN v2 + final choice on the full log | gnn_v3c_k2: GNN v2 + A, always two mutations | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model |
|---|---|---|---|---|---|---|
| 2020-rfp | 16 | 16 | 16 | 16 | 16 | 16 |
| 2020-dd | 15 | 15 | 15 | 15 | 15 | 15 |
| 2013-op | 22 | 22 | 22 | 22 | 22 | 22 |
| 2020-ptc | 30 | 30 | 30 | 30 | 30 | 30 |
| RTF | 11 | 11 | 11 | 11 | 11 | 11 |
| 2020-id | 40 | 40 | 40 | 40 | 40 | 40 |
| 2020-pl | 48 | 48 | 48 | 48 | 48 | 48 |
| 2013-i | 23 | 23 | 23 | 23 | 23 | 23 |
| 2019 | 53 | 53 | 53 | 53 | 53 | 53 |
| 2017 | 84 | 84 | 84 | 84 | 84 | 84 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | baseline_full: baseline + final choice on the full log | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | gnn_v2_full: GNN v2 + final choice on the full log | gnn_v3c_k2: GNN v2 + A, always two mutations | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model |
|---|---|---|---|---|---|---|
| 2020-rfp | 2.0 / 39.0 | 2.0 / 39.0 | 2.0 / 39.0 | 2.0 / 39.0 | 2.0 / 39.0 | 2.0 / 39.0 |
| 2020-dd | 4.9 / 36.1 | 4.9 / 36.1 | 4.9 / 36.1 | 4.9 / 36.1 | 4.9 / 36.1 | 4.9 / 36.1 |
| 2013-op | 10.8 / 30.2 | 10.8 / 30.2 | 10.8 / 30.2 | 10.8 / 30.2 | 10.8 / 30.2 | 10.8 / 30.2 |
| 2020-ptc | 5.4 / 35.6 | 5.4 / 35.6 | 5.4 / 35.6 | 5.4 / 35.6 | 5.4 / 35.6 | 5.4 / 35.6 |
| RTF | 8.0 / 33.0 | 8.0 / 33.0 | 8.0 / 33.0 | 8.0 / 33.0 | 8.0 / 33.0 | 8.0 / 33.0 |
| 2020-id | 4.7 / 36.3 | 4.7 / 36.3 | 4.7 / 36.3 | 4.7 / 36.3 | 4.7 / 36.3 | 4.7 / 36.3 |
| 2020-pl | 3.7 / 37.3 | 3.7 / 37.3 | 3.7 / 37.3 | 3.7 / 37.3 | 3.7 / 37.3 | 3.7 / 37.3 |
| 2013-i | 4.4 / 36.6 | 4.4 / 36.6 | 4.4 / 36.6 | 4.4 / 36.6 | 4.4 / 36.6 | 4.4 / 36.6 |
| 2019 | 5.8 / 35.2 | 5.8 / 35.2 | 5.8 / 35.2 | 5.8 / 35.2 | 6.0 / 35.0 | 5.8 / 35.2 |
| 2017 | 13.5 / 27.5 | 13.5 / 27.5 | 13.5 / 27.5 | 13.5 / 27.5 | 13.5 / 27.5 | 13.5 / 27.5 |
