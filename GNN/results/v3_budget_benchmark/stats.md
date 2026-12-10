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
| gnn_v3_reserve | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full_reserve | 2 | GNN/models/v1d_tree/weights.npz | GNN/models/v3d/weights.npz |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| baseline_full | baseline | f1 | +0.0037 | 219 | 0.001 |
| baseline_full | baseline | precision | +0.0015 | 219 | 0.100 |
| baseline_full | baseline | fitness | +0.0056 | 219 | 0.000 |
| baseline_full | baseline | simplicity | +0.0024 | 219 | 0.176 |
| baseline_full | baseline | generalization | +0.0125 | 219 | 0.021 |
| baseline_full | baseline | full_objective | +0.3450 | 219 | 0.003 |
| gnn_v2 | baseline | f1 | +0.0021 | 220 | 0.549 |
| gnn_v2 | baseline | precision | +0.0037 | 220 | 0.133 |
| gnn_v2 | baseline | fitness | +0.0001 | 220 | 0.790 |
| gnn_v2 | baseline | simplicity | +0.0035 | 220 | 0.378 |
| gnn_v2 | baseline | generalization | -0.0113 | 220 | 0.000 |
| gnn_v2 | baseline | full_objective | +0.1431 | 220 | 0.115 |
| gnn_v2_full | baseline | f1 | +0.0074 | 220 | 0.000 |
| gnn_v2_full | baseline | precision | +0.0083 | 220 | 0.000 |
| gnn_v2_full | baseline | fitness | +0.0058 | 220 | 0.001 |
| gnn_v2_full | baseline | simplicity | +0.0038 | 220 | 0.514 |
| gnn_v2_full | baseline | generalization | -0.0005 | 220 | 0.006 |
| gnn_v2_full | baseline | full_objective | +0.5941 | 220 | 0.000 |
| gnn_v3c_k2 | baseline | f1 | +0.0070 | 220 | 0.000 |
| gnn_v3c_k2 | baseline | precision | +0.0064 | 220 | 0.000 |
| gnn_v3c_k2 | baseline | fitness | +0.0069 | 220 | 0.000 |
| gnn_v3c_k2 | baseline | simplicity | +0.0135 | 220 | 0.003 |
| gnn_v3c_k2 | baseline | generalization | +0.0047 | 220 | 0.336 |
| gnn_v3c_k2 | baseline | full_objective | +0.6343 | 220 | 0.000 |
| gnn_v3 | baseline | f1 | +0.0085 | 218 | 0.000 |
| gnn_v3 | baseline | precision | +0.0091 | 218 | 0.000 |
| gnn_v3 | baseline | fitness | +0.0070 | 218 | 0.000 |
| gnn_v3 | baseline | simplicity | +0.0171 | 218 | 0.000 |
| gnn_v3 | baseline | generalization | +0.0056 | 218 | 0.147 |
| gnn_v3 | baseline | full_objective | +0.7416 | 218 | 0.000 |
| gnn_v3_reserve | baseline | f1 | +0.0086 | 220 | 0.000 |
| gnn_v3_reserve | baseline | precision | +0.0093 | 220 | 0.000 |
| gnn_v3_reserve | baseline | fitness | +0.0070 | 220 | 0.000 |
| gnn_v3_reserve | baseline | simplicity | +0.0158 | 220 | 0.000 |
| gnn_v3_reserve | baseline | generalization | +0.0051 | 220 | 0.127 |
| gnn_v3_reserve | baseline | full_objective | +0.7509 | 220 | 0.000 |
| gnn_v3 | gnn_v3_reserve | f1 | -0.0002 | 218 | 0.949 |
| gnn_v3 | gnn_v3_reserve | precision | -0.0003 | 218 | 0.968 |
| gnn_v3 | gnn_v3_reserve | fitness | +0.0000 | 218 | 0.740 |
| gnn_v3 | gnn_v3_reserve | simplicity | +0.0015 | 218 | 0.454 |
| gnn_v3 | gnn_v3_reserve | generalization | +0.0005 | 218 | 0.679 |
| gnn_v3 | gnn_v3_reserve | full_objective | -0.0143 | 218 | 0.836 |
| gnn_v3 | gnn_v2 | f1 | +0.0063 | 218 | 0.000 |
| gnn_v3 | gnn_v2 | precision | +0.0054 | 218 | 0.000 |
| gnn_v3 | gnn_v2 | fitness | +0.0068 | 218 | 0.000 |
| gnn_v3 | gnn_v2 | simplicity | +0.0137 | 218 | 0.003 |
| gnn_v3 | gnn_v2 | generalization | +0.0171 | 218 | 0.001 |
| gnn_v3 | gnn_v2 | full_objective | +0.5926 | 218 | 0.000 |
| gnn_v2_full | gnn_v2 | f1 | +0.0053 | 220 | 0.000 |
| gnn_v2_full | gnn_v2 | precision | +0.0046 | 220 | 0.001 |
| gnn_v2_full | gnn_v2 | fitness | +0.0056 | 220 | 0.002 |
| gnn_v2_full | gnn_v2 | simplicity | +0.0003 | 220 | 0.957 |
| gnn_v2_full | gnn_v2 | generalization | +0.0108 | 220 | 0.096 |
| gnn_v2_full | gnn_v2 | full_objective | +0.4510 | 220 | 0.000 |
| gnn_v3c_k2 | gnn_v2_full | f1 | -0.0004 | 220 | 0.584 |
| gnn_v3c_k2 | gnn_v2_full | precision | -0.0019 | 220 | 0.496 |
| gnn_v3c_k2 | gnn_v2_full | fitness | +0.0011 | 220 | 0.006 |
| gnn_v3c_k2 | gnn_v2_full | simplicity | +0.0097 | 220 | 0.026 |
| gnn_v3c_k2 | gnn_v2_full | generalization | +0.0052 | 220 | 0.030 |
| gnn_v3c_k2 | gnn_v2_full | full_objective | +0.0402 | 220 | 0.124 |
| gnn_v3 | gnn_v3c_k2 | f1 | +0.0014 | 218 | 0.152 |
| gnn_v3 | gnn_v3c_k2 | precision | +0.0027 | 218 | 0.056 |
| gnn_v3 | gnn_v3c_k2 | fitness | +0.0001 | 218 | 0.855 |
| gnn_v3 | gnn_v3c_k2 | simplicity | +0.0036 | 218 | 0.430 |
| gnn_v3 | gnn_v3c_k2 | generalization | +0.0004 | 218 | 0.714 |
| gnn_v3 | gnn_v3c_k2 | full_objective | +0.1029 | 218 | 0.015 |
| gnn_v3 | baseline_full | f1 | +0.0044 | 217 | 0.004 |
| gnn_v3 | baseline_full | precision | +0.0069 | 217 | 0.000 |
| gnn_v3 | baseline_full | fitness | +0.0014 | 217 | 0.228 |
| gnn_v3 | baseline_full | simplicity | +0.0144 | 217 | 0.002 |
| gnn_v3 | baseline_full | generalization | -0.0069 | 217 | 0.000 |
| gnn_v3 | baseline_full | full_objective | +0.3717 | 217 | 0.000 |

### baseline_full against baseline, per log (same seed; wins / losses = pairs where baseline_full is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0003 | 9 / 13 | 0.949 | +0.0482 | 10 / 12 | 0.935 |
| 2020-dd | 22 | +0.0010 | 12 / 10 | 0.248 | +0.0880 | 11 / 11 | 0.633 |
| 2013-op | 22 | +0.0016 | 21 / 0 | 0.000 | +0.2167 | 21 / 0 | 0.000 |
| 2020-ptc | 22 | -0.0003 | 14 / 8 | 0.610 | -0.0262 | 8 / 14 | 0.656 |
| RTF | 22 | -0.0015 | 6 / 5 | 0.722 | -0.1950 | 5 / 6 | 0.328 |
| 2020-id | 22 | -0.0149 | 9 / 13 | 0.105 | -0.9416 | 10 / 12 | 0.042 |
| 2020-pl | 22 | -0.0000 | 12 / 10 | 0.899 | -0.0092 | 13 / 9 | 0.824 |
| 2013-i | 22 | +0.0333 | 22 / 0 | 0.000 | +3.2375 | 22 / 0 | 0.000 |
| 2019 | 22 | +0.0031 | 12 / 10 | 0.899 | +0.0106 | 10 / 12 | 0.799 |
| 2017 | 21 | +0.0152 | 9 / 12 | 0.585 | +1.0533 | 12 / 9 | 0.089 |

### gnn_v2 against baseline, per log (same seed; wins / losses = pairs where gnn_v2 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0006 | 9 / 13 | 0.775 | +0.1568 | 13 / 9 | 0.147 |
| 2020-dd | 22 | +0.0019 | 15 / 7 | 0.121 | +0.4279 | 17 / 5 | 0.005 |
| 2013-op | 22 | -0.0044 | 4 / 13 | 0.038 | -0.3664 | 4 / 13 | 0.023 |
| 2020-ptc | 22 | +0.0011 | 10 / 12 | 0.633 | +0.0901 | 13 / 9 | 0.113 |
| RTF | 22 | +0.0009 | 14 / 8 | 0.137 | -0.2680 | 14 / 8 | 0.849 |
| 2020-id | 22 | +0.0024 | 12 / 10 | 0.775 | +0.1265 | 11 / 11 | 0.849 |
| 2020-pl | 22 | -0.0031 | 8 / 14 | 0.016 | -0.2846 | 6 / 16 | 0.014 |
| 2013-i | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| 2019 | 22 | +0.0093 | 15 / 7 | 0.092 | +0.5334 | 16 / 6 | 0.105 |
| 2017 | 22 | +0.0124 | 11 / 11 | 0.443 | +1.0149 | 16 / 6 | 0.137 |

### gnn_v2_full against baseline, per log (same seed; wins / losses = pairs where gnn_v2_full is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0005 | 10 / 12 | 1.000 | +0.2531 | 15 / 7 | 0.098 |
| 2020-dd | 22 | +0.0011 | 13 / 9 | 0.276 | +0.3856 | 16 / 6 | 0.014 |
| 2013-op | 22 | -0.0008 | 11 / 10 | 0.740 | +0.0406 | 11 / 10 | 0.930 |
| 2020-ptc | 22 | +0.0013 | 15 / 7 | 0.156 | +0.0580 | 13 / 9 | 0.290 |
| RTF | 22 | +0.0032 | 15 / 7 | 0.059 | -0.0767 | 15 / 7 | 0.321 |
| 2020-id | 22 | +0.0086 | 13 / 9 | 0.248 | +0.4517 | 11 / 11 | 0.503 |
| 2020-pl | 22 | -0.0021 | 6 / 16 | 0.023 | -0.2583 | 8 / 14 | 0.021 |
| 2013-i | 22 | +0.0333 | 22 / 0 | 0.000 | +3.0440 | 22 / 0 | 0.000 |
| 2019 | 22 | +0.0095 | 12 / 10 | 0.198 | +0.5566 | 14 / 8 | 0.235 |
| 2017 | 22 | +0.0192 | 12 / 10 | 0.210 | +1.4860 | 18 / 4 | 0.003 |

### gnn_v3c_k2 against baseline, per log (same seed; wins / losses = pairs where gnn_v3c_k2 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0007 | 13 / 9 | 0.503 | +0.4548 | 18 / 4 | 0.001 |
| 2020-dd | 22 | +0.0033 | 16 / 6 | 0.005 | +0.6781 | 22 / 0 | 0.000 |
| 2013-op | 22 | +0.0006 | 6 / 6 | 0.344 | +0.2670 | 8 / 4 | 0.098 |
| 2020-ptc | 22 | +0.0014 | 14 / 8 | 0.050 | +0.1767 | 15 / 7 | 0.011 |
| RTF | 22 | +0.0032 | 14 / 8 | 0.166 | -0.2119 | 10 / 12 | 0.137 |
| 2020-id | 22 | -0.0036 | 9 / 13 | 0.463 | -0.1842 | 11 / 11 | 0.750 |
| 2020-pl | 22 | -0.0019 | 8 / 14 | 0.025 | -0.2072 | 6 / 16 | 0.013 |
| 2013-i | 22 | +0.0333 | 22 / 0 | 0.000 | +3.0279 | 22 / 0 | 0.000 |
| 2019 | 22 | +0.0075 | 16 / 6 | 0.039 | +0.4791 | 16 / 6 | 0.050 |
| 2017 | 22 | +0.0255 | 14 / 8 | 0.092 | +1.8625 | 19 / 3 | 0.003 |

### gnn_v3 against baseline, per log (same seed; wins / losses = pairs where gnn_v3 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0004 | 9 / 13 | 0.656 | +0.5299 | 18 / 4 | 0.000 |
| 2020-dd | 22 | +0.0036 | 19 / 3 | 0.000 | +0.8114 | 22 / 0 | 0.000 |
| 2013-op | 22 | +0.0015 | 10 / 5 | 0.201 | +0.2841 | 11 / 4 | 0.029 |
| 2020-ptc | 22 | +0.0011 | 11 / 11 | 0.799 | +0.2391 | 18 / 4 | 0.002 |
| RTF | 22 | +0.0047 | 16 / 6 | 0.023 | -0.1844 | 9 / 13 | 0.483 |
| 2020-id | 22 | +0.0100 | 15 / 7 | 0.025 | +0.5645 | 15 / 7 | 0.030 |
| 2020-pl | 22 | -0.0092 | 4 / 18 | 0.005 | -0.5842 | 7 / 15 | 0.028 |
| 2013-i | 22 | +0.0333 | 22 / 0 | 0.000 | +3.0279 | 22 / 0 | 0.000 |
| 2019 | 20 | +0.0100 | 17 / 3 | 0.006 | +0.6019 | 18 / 2 | 0.002 |
| 2017 | 22 | +0.0294 | 15 / 7 | 0.019 | +2.1134 | 19 / 3 | 0.001 |

### gnn_v3_reserve against baseline, per log (same seed; wins / losses = pairs where gnn_v3_reserve is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0002 | 5 / 17 | 0.290 | +0.4811 | 17 / 5 | 0.000 |
| 2020-dd | 22 | +0.0034 | 17 / 5 | 0.005 | +0.7457 | 21 / 1 | 0.000 |
| 2013-op | 22 | +0.0019 | 9 / 3 | 0.099 | +0.2727 | 10 / 2 | 0.023 |
| 2020-ptc | 22 | +0.0012 | 9 / 13 | 0.799 | +0.2905 | 20 / 2 | 0.000 |
| RTF | 22 | +0.0054 | 16 / 6 | 0.016 | -0.1084 | 12 / 10 | 0.750 |
| 2020-id | 22 | +0.0059 | 13 / 9 | 0.524 | +0.3159 | 13 / 9 | 0.483 |
| 2020-pl | 22 | -0.0031 | 13 / 9 | 0.424 | -0.2276 | 11 / 11 | 0.276 |
| 2013-i | 22 | +0.0333 | 22 / 0 | 0.000 | +3.0279 | 22 / 0 | 0.000 |
| 2019 | 22 | +0.0105 | 17 / 5 | 0.039 | +0.6429 | 17 / 5 | 0.011 |
| 2017 | 22 | +0.0273 | 14 / 8 | 0.028 | +2.0686 | 20 / 2 | 0.000 |

### gnn_v3 against gnn_v3_reserve, per log (same seed; wins / losses = pairs where gnn_v3 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0002 | 13 / 9 | 0.443 | +0.0488 | 12 / 10 | 0.337 |
| 2020-dd | 22 | +0.0002 | 10 / 12 | 0.588 | +0.0657 | 13 / 9 | 0.256 |
| 2013-op | 22 | -0.0004 | 5 / 8 | 0.484 | +0.0114 | 5 / 8 | 0.726 |
| 2020-ptc | 22 | -0.0001 | 12 / 10 | 0.483 | -0.0513 | 10 / 12 | 0.566 |
| RTF | 22 | -0.0007 | 10 / 6 | 0.836 | -0.0760 | 8 / 8 | 0.877 |
| 2020-id | 22 | +0.0042 | 12 / 10 | 0.388 | +0.2486 | 14 / 8 | 0.337 |
| 2020-pl | 22 | -0.0061 | 7 / 15 | 0.156 | -0.3566 | 10 / 12 | 0.290 |
| 2013-i | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| 2019 | 20 | -0.0012 | 11 / 9 | 0.898 | -0.0845 | 10 / 10 | 0.701 |
| 2017 | 22 | +0.0021 | 9 / 13 | 0.824 | +0.0449 | 11 / 11 | 0.775 |

### gnn_v3 against gnn_v2, per log (same seed; wins / losses = pairs where gnn_v3 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0001 | 10 / 12 | 0.610 | +0.3731 | 17 / 5 | 0.000 |
| 2020-dd | 22 | +0.0017 | 12 / 10 | 0.222 | +0.3835 | 18 / 4 | 0.000 |
| 2013-op | 22 | +0.0059 | 16 / 5 | 0.006 | +0.6505 | 19 / 2 | 0.000 |
| 2020-ptc | 22 | -0.0000 | 11 / 11 | 0.899 | +0.1490 | 14 / 8 | 0.036 |
| RTF | 22 | +0.0038 | 16 / 6 | 0.079 | +0.0836 | 13 / 9 | 0.588 |
| 2020-id | 22 | +0.0076 | 14 / 8 | 0.085 | +0.4380 | 16 / 6 | 0.085 |
| 2020-pl | 22 | -0.0061 | 10 / 12 | 0.702 | -0.2996 | 13 / 9 | 0.899 |
| 2013-i | 22 | +0.0333 | 22 / 0 | 0.000 | +3.0279 | 22 / 0 | 0.000 |
| 2019 | 20 | -0.0006 | 12 / 8 | 0.784 | -0.0357 | 10 / 10 | 0.956 |
| 2017 | 22 | +0.0170 | 13 / 9 | 0.166 | +1.0985 | 17 / 5 | 0.008 |

### gnn_v2_full against gnn_v2, per log (same seed; wins / losses = pairs where gnn_v2_full is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0000 | 10 / 12 | 0.924 | +0.0963 | 14 / 8 | 0.443 |
| 2020-dd | 22 | -0.0008 | 11 / 11 | 0.290 | -0.0424 | 12 / 10 | 0.949 |
| 2013-op | 22 | +0.0036 | 19 / 3 | 0.004 | +0.4070 | 21 / 1 | 0.000 |
| 2020-ptc | 22 | +0.0002 | 13 / 9 | 0.424 | -0.0321 | 11 / 11 | 0.750 |
| RTF | 22 | +0.0023 | 11 / 4 | 0.156 | +0.1913 | 13 / 2 | 0.031 |
| 2020-id | 22 | +0.0062 | 12 / 10 | 0.321 | +0.3252 | 13 / 9 | 0.235 |
| 2020-pl | 22 | +0.0010 | 11 / 10 | 0.639 | +0.0262 | 10 / 11 | 0.848 |
| 2013-i | 22 | +0.0333 | 22 / 0 | 0.000 | +3.0440 | 22 / 0 | 0.000 |
| 2019 | 22 | +0.0003 | 11 / 11 | 0.610 | +0.0232 | 12 / 10 | 0.702 |
| 2017 | 22 | +0.0067 | 13 / 9 | 0.524 | +0.4710 | 13 / 9 | 0.337 |

### gnn_v3c_k2 against gnn_v2_full, per log (same seed; wins / losses = pairs where gnn_v3c_k2 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0002 | 13 / 9 | 0.588 | +0.2016 | 15 / 7 | 0.042 |
| 2020-dd | 22 | +0.0021 | 13 / 9 | 0.248 | +0.2926 | 17 / 5 | 0.013 |
| 2013-op | 22 | +0.0014 | 11 / 9 | 0.369 | +0.2263 | 13 / 7 | 0.006 |
| 2020-ptc | 22 | +0.0001 | 11 / 11 | 0.610 | +0.1187 | 15 / 7 | 0.050 |
| RTF | 22 | +0.0000 | 12 / 10 | 0.899 | -0.1352 | 7 / 15 | 0.210 |
| 2020-id | 22 | -0.0122 | 8 / 14 | 0.025 | -0.6359 | 8 / 14 | 0.042 |
| 2020-pl | 22 | +0.0002 | 12 / 10 | 0.874 | +0.0512 | 12 / 10 | 0.775 |
| 2013-i | 22 | +0.0000 | 0 / 0 | 1.000 | -0.0161 | 0 / 1 | 0.317 |
| 2019 | 22 | -0.0020 | 13 / 9 | 0.775 | -0.0775 | 14 / 8 | 0.726 |
| 2017 | 22 | +0.0064 | 15 / 7 | 0.353 | +0.3765 | 12 / 10 | 0.656 |

### gnn_v3 against gnn_v3c_k2, per log (same seed; wins / losses = pairs where gnn_v3 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0003 | 10 / 12 | 0.321 | +0.0752 | 14 / 8 | 0.321 |
| 2020-dd | 22 | +0.0003 | 14 / 8 | 0.235 | +0.1333 | 12 / 10 | 0.276 |
| 2013-op | 22 | +0.0009 | 10 / 5 | 0.410 | +0.0171 | 9 / 6 | 0.589 |
| 2020-ptc | 22 | -0.0003 | 10 / 12 | 0.248 | +0.0624 | 15 / 7 | 0.338 |
| RTF | 22 | +0.0014 | 10 / 12 | 0.874 | +0.0275 | 12 / 10 | 0.874 |
| 2020-id | 22 | +0.0136 | 18 / 4 | 0.001 | +0.7486 | 17 / 5 | 0.002 |
| 2020-pl | 22 | -0.0073 | 9 / 13 | 0.321 | -0.3771 | 10 / 12 | 0.656 |
| 2013-i | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| 2019 | 20 | +0.0020 | 11 / 9 | 0.784 | +0.0895 | 10 / 10 | 0.927 |
| 2017 | 22 | +0.0039 | 12 / 10 | 0.702 | +0.2510 | 14 / 8 | 0.424 |

### gnn_v3 against baseline_full, per log (same seed; wins / losses = pairs where gnn_v3 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0001 | 11 / 11 | 0.702 | +0.4817 | 21 / 1 | 0.000 |
| 2020-dd | 22 | +0.0027 | 18 / 4 | 0.001 | +0.7234 | 22 / 0 | 0.000 |
| 2013-op | 22 | -0.0001 | 8 / 13 | 0.663 | +0.0674 | 8 / 13 | 0.475 |
| 2020-ptc | 22 | +0.0014 | 9 / 13 | 0.726 | +0.2654 | 16 / 6 | 0.014 |
| RTF | 22 | +0.0062 | 16 / 6 | 0.079 | +0.0106 | 11 / 11 | 0.874 |
| 2020-id | 22 | +0.0249 | 16 / 6 | 0.002 | +1.5061 | 16 / 6 | 0.001 |
| 2020-pl | 22 | -0.0092 | 7 / 15 | 0.023 | -0.5751 | 8 / 14 | 0.042 |
| 2013-i | 22 | -0.0000 | 0 / 1 | 0.317 | -0.2096 | 0 / 14 | 0.000 |
| 2019 | 20 | +0.0067 | 13 / 7 | 0.064 | +0.5856 | 12 / 8 | 0.076 |
| 2017 | 21 | +0.0117 | 9 / 12 | 0.946 | +0.9056 | 17 / 4 | 0.016 |

## Mean rank on mean F1 over 10 logs (1 = best)

- baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 5.70
- baseline_full: baseline + final choice on the full log: 4.80
- gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2): 4.70
- gnn_v2_full: GNN v2 + final choice on the full log: 3.40
- gnn_v3c_k2: GNN v2 + A, always two mutations: 3.20
- gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model: 3.20
- gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve): 3.00
- Friedman test over the logs: p = 0.019

## Variants kept per log

| Log | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | baseline_full: baseline + final choice on the full log | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | gnn_v2_full: GNN v2 + final choice on the full log | gnn_v3c_k2: GNN v2 + A, always two mutations | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 16 | 16 | 16 | 16 | 16 | 16 | 16 |
| 2020-dd | 15 | 15 | 15 | 15 | 15 | 15 | 15 |
| 2013-op | 22 | 22 | 22 | 22 | 22 | 22 | 22 |
| 2020-ptc | 30 | 30 | 30 | 30 | 30 | 30 | 30 |
| RTF | 11 | 11 | 11 | 11 | 11 | 11 | 11 |
| 2020-id | 40 | 40 | 40 | 40 | 40 | 40 | 40 |
| 2020-pl | 48 | 48 | 48 | 48 | 48 | 48 | 48 |
| 2013-i | 23 | 23 | 23 | 23 | 23 | 23 | 23 |
| 2019 | 53 | 53 | 53 | 53 | 53 | 53 | 53 |
| 2017 | 84 | 84 | 84 | 84 | 84 | 84 | 84 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | baseline_full: baseline + final choice on the full log | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | gnn_v2_full: GNN v2 + final choice on the full log | gnn_v3c_k2: GNN v2 + A, always two mutations | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 2.0 / 39.0 | 2.0 / 39.0 | 2.0 / 39.0 | 2.0 / 39.0 | 2.0 / 39.0 | 2.0 / 39.0 | 2.0 / 39.0 |
| 2020-dd | 4.9 / 36.1 | 4.9 / 36.1 | 4.9 / 36.1 | 4.9 / 36.1 | 4.9 / 36.1 | 4.9 / 36.1 | 4.9 / 36.1 |
| 2013-op | 10.8 / 30.2 | 10.8 / 30.2 | 10.8 / 30.2 | 10.8 / 30.2 | 10.8 / 30.2 | 10.8 / 30.2 | 10.8 / 30.2 |
| 2020-ptc | 5.4 / 35.6 | 5.4 / 35.6 | 5.4 / 35.6 | 5.4 / 35.6 | 5.4 / 35.6 | 5.4 / 35.6 | 5.4 / 35.6 |
| RTF | 8.0 / 33.0 | 8.0 / 33.0 | 8.0 / 33.0 | 8.0 / 33.0 | 8.0 / 33.0 | 8.0 / 33.0 | 8.0 / 33.0 |
| 2020-id | 4.7 / 36.3 | 4.7 / 36.3 | 4.7 / 36.3 | 4.7 / 36.3 | 4.7 / 36.3 | 4.7 / 36.3 | 4.7 / 36.3 |
| 2020-pl | 3.7 / 37.3 | 3.7 / 37.3 | 3.7 / 37.3 | 3.7 / 37.3 | 3.7 / 37.3 | 3.7 / 37.3 | 3.7 / 37.3 |
| 2013-i | 4.4 / 36.6 | 4.4 / 36.6 | 4.4 / 36.6 | 4.4 / 36.6 | 4.4 / 36.6 | 4.4 / 36.6 | 4.4 / 36.6 |
| 2019 | 5.8 / 35.2 | 5.8 / 35.2 | 5.8 / 35.2 | 5.8 / 35.2 | 5.8 / 35.2 | 6.0 / 35.0 | 5.8 / 35.2 |
| 2017 | 13.5 / 27.5 | 13.6 / 27.4 | 13.5 / 27.5 | 13.5 / 27.5 | 13.5 / 27.5 | 13.5 / 27.5 | 13.5 / 27.5 |
