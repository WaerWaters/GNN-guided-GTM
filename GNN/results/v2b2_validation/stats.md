# Validation of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gnn_v1_fast | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all |  |  |  |  |  |  |  |  |  |
| gnn_v2b_share30 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b/weights.npz | 0.1 | 0.1 | 0.3 |  |  |  |  |  |
| gnn_v2b2_s30 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.3 |  |  |  |  |  |
| gnn_v2b2_s50 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.5 |  |  |  |  |  |
| gnn_v2b2_s70 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.7 |  |  |  |  |  |
| gnn_v2b2_head | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  |  |  |  |  |
| gnn_v2b2_head_s30 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.3 |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| gnn_v2b_share30 | gnn_v1_fast | f1 | +0.0107 | 132 | 0.039 |
| gnn_v2b_share30 | gnn_v1_fast | precision | +0.0169 | 132 | 0.156 |
| gnn_v2b_share30 | gnn_v1_fast | fitness | +0.0021 | 132 | 0.038 |
| gnn_v2b_share30 | gnn_v1_fast | simplicity | -0.0154 | 132 | 0.345 |
| gnn_v2b_share30 | gnn_v1_fast | generalization | +0.0121 | 132 | 0.000 |
| gnn_v2b_share30 | gnn_v1_fast | full_objective | +1.0053 | 132 | 0.027 |
| gnn_v2b2_s30 | gnn_v1_fast | f1 | +0.0108 | 132 | 0.002 |
| gnn_v2b2_s30 | gnn_v1_fast | precision | +0.0177 | 132 | 0.014 |
| gnn_v2b2_s30 | gnn_v1_fast | fitness | +0.0019 | 132 | 0.183 |
| gnn_v2b2_s30 | gnn_v1_fast | simplicity | -0.0149 | 132 | 0.758 |
| gnn_v2b2_s30 | gnn_v1_fast | generalization | +0.0123 | 132 | 0.000 |
| gnn_v2b2_s30 | gnn_v1_fast | full_objective | +0.9757 | 132 | 0.002 |
| gnn_v2b2_s50 | gnn_v1_fast | f1 | +0.0071 | 132 | 0.007 |
| gnn_v2b2_s50 | gnn_v1_fast | precision | +0.0104 | 132 | 0.042 |
| gnn_v2b2_s50 | gnn_v1_fast | fitness | +0.0032 | 132 | 0.000 |
| gnn_v2b2_s50 | gnn_v1_fast | simplicity | -0.0190 | 132 | 0.709 |
| gnn_v2b2_s50 | gnn_v1_fast | generalization | +0.0108 | 132 | 0.000 |
| gnn_v2b2_s50 | gnn_v1_fast | full_objective | +0.8363 | 132 | 0.004 |
| gnn_v2b2_s70 | gnn_v1_fast | f1 | +0.0132 | 132 | 0.005 |
| gnn_v2b2_s70 | gnn_v1_fast | precision | +0.0221 | 132 | 0.003 |
| gnn_v2b2_s70 | gnn_v1_fast | fitness | +0.0013 | 132 | 0.181 |
| gnn_v2b2_s70 | gnn_v1_fast | simplicity | -0.0152 | 132 | 0.796 |
| gnn_v2b2_s70 | gnn_v1_fast | generalization | +0.0058 | 132 | 0.001 |
| gnn_v2b2_s70 | gnn_v1_fast | full_objective | +1.1045 | 132 | 0.000 |
| gnn_v2b2_head | gnn_v1_fast | f1 | +0.0076 | 132 | 0.001 |
| gnn_v2b2_head | gnn_v1_fast | precision | +0.0149 | 132 | 0.004 |
| gnn_v2b2_head | gnn_v1_fast | fitness | +0.0029 | 132 | 0.030 |
| gnn_v2b2_head | gnn_v1_fast | simplicity | -0.0149 | 132 | 0.806 |
| gnn_v2b2_head | gnn_v1_fast | generalization | +0.0107 | 132 | 0.000 |
| gnn_v2b2_head | gnn_v1_fast | full_objective | +1.0092 | 132 | 0.000 |
| gnn_v2b2_head_s30 | gnn_v1_fast | f1 | +0.0011 | 132 | 0.000 |
| gnn_v2b2_head_s30 | gnn_v1_fast | precision | +0.0078 | 132 | 0.000 |
| gnn_v2b2_head_s30 | gnn_v1_fast | fitness | +0.0023 | 132 | 0.033 |
| gnn_v2b2_head_s30 | gnn_v1_fast | simplicity | -0.0105 | 132 | 0.431 |
| gnn_v2b2_head_s30 | gnn_v1_fast | generalization | +0.0077 | 132 | 0.002 |
| gnn_v2b2_head_s30 | gnn_v1_fast | full_objective | +0.7906 | 132 | 0.000 |

### gnn_v2b_share30 against gnn_v1_fast, per log (same seed; wins / losses = pairs where gnn_v2b_share30 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0038 | 9 / 13 | 0.305 | -0.0519 | 11 / 11 | 0.566 |
| BPIC15_2f | 22 | +0.0112 | 11 / 11 | 0.166 | +3.0414 | 11 / 11 | 0.085 |
| BPIC15_4f | 22 | +0.0320 | 14 / 8 | 0.009 | +1.7582 | 15 / 7 | 0.009 |
| BPIC15_5f | 22 | +0.0177 | 8 / 14 | 0.799 | +0.8856 | 11 / 11 | 0.849 |
| Receipt | 22 | +0.0065 | 14 / 8 | 0.198 | +0.4394 | 14 / 8 | 0.321 |
| HospBilling | 22 | +0.0004 | 15 / 7 | 0.147 | -0.0410 | 9 / 13 | 0.610 |

### gnn_v2b2_s30 against gnn_v1_fast, per log (same seed; wins / losses = pairs where gnn_v2b2_s30 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0047 | 13 / 9 | 0.483 | +0.2995 | 12 / 10 | 0.321 |
| BPIC15_2f | 22 | +0.0137 | 15 / 7 | 0.006 | +3.1698 | 18 / 4 | 0.003 |
| BPIC15_4f | 22 | +0.0198 | 17 / 5 | 0.005 | +1.2339 | 17 / 5 | 0.005 |
| BPIC15_5f | 22 | +0.0257 | 11 / 11 | 0.849 | +1.2208 | 11 / 11 | 1.000 |
| Receipt | 22 | +0.0004 | 14 / 8 | 0.899 | -0.0513 | 12 / 10 | 1.000 |
| HospBilling | 22 | +0.0002 | 11 / 11 | 0.750 | -0.0186 | 12 / 10 | 0.899 |

### gnn_v2b2_s50 against gnn_v1_fast, per log (same seed; wins / losses = pairs where gnn_v2b2_s50 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0058 | 16 / 6 | 0.085 | +0.3975 | 15 / 7 | 0.030 |
| BPIC15_2f | 22 | +0.0197 | 18 / 4 | 0.000 | +3.5442 | 19 / 3 | 0.000 |
| BPIC15_4f | 22 | +0.0335 | 17 / 5 | 0.002 | +1.8473 | 18 / 4 | 0.002 |
| BPIC15_5f | 22 | -0.0075 | 8 / 14 | 0.463 | -0.3558 | 12 / 10 | 0.750 |
| Receipt | 22 | -0.0090 | 10 / 12 | 0.147 | -0.3849 | 10 / 12 | 0.290 |
| HospBilling | 22 | +0.0001 | 12 / 10 | 0.610 | -0.0303 | 10 / 12 | 0.975 |

### gnn_v2b2_s70 against gnn_v1_fast, per log (same seed; wins / losses = pairs where gnn_v2b2_s70 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0032 | 14 / 8 | 0.305 | +0.2195 | 13 / 9 | 0.176 |
| BPIC15_2f | 22 | +0.0137 | 14 / 8 | 0.017 | +3.1842 | 17 / 5 | 0.002 |
| BPIC15_4f | 22 | +0.0307 | 18 / 4 | 0.004 | +1.6887 | 17 / 5 | 0.004 |
| BPIC15_5f | 22 | +0.0270 | 11 / 11 | 0.679 | +1.3426 | 14 / 8 | 0.371 |
| Receipt | 22 | +0.0043 | 13 / 9 | 0.463 | +0.1879 | 13 / 9 | 0.656 |
| HospBilling | 22 | -0.0001 | 10 / 12 | 0.443 | +0.0045 | 15 / 7 | 0.775 |

### gnn_v2b2_head against gnn_v1_fast, per log (same seed; wins / losses = pairs where gnn_v2b2_head is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0033 | 14 / 8 | 0.305 | +0.2493 | 12 / 10 | 0.290 |
| BPIC15_2f | 22 | -0.0224 | 13 / 9 | 0.113 | +2.0819 | 16 / 6 | 0.046 |
| BPIC15_4f | 22 | +0.0295 | 15 / 7 | 0.014 | +1.6263 | 16 / 6 | 0.016 |
| BPIC15_5f | 22 | +0.0255 | 10 / 12 | 0.949 | +1.1999 | 11 / 11 | 0.975 |
| Receipt | 22 | +0.0142 | 18 / 4 | 0.002 | +1.1439 | 18 / 4 | 0.009 |
| HospBilling | 22 | -0.0044 | 11 / 11 | 0.406 | -0.2462 | 9 / 13 | 0.588 |

### gnn_v2b2_head_s30 against gnn_v1_fast, per log (same seed; wins / losses = pairs where gnn_v2b2_head_s30 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0326 | 15 / 7 | 0.321 | -0.8285 | 15 / 7 | 0.176 |
| BPIC15_2f | 22 | -0.0164 | 16 / 6 | 0.050 | +2.1845 | 17 / 5 | 0.021 |
| BPIC15_4f | 22 | +0.0315 | 17 / 5 | 0.003 | +1.7197 | 18 / 4 | 0.002 |
| BPIC15_5f | 22 | +0.0172 | 12 / 10 | 0.588 | +0.8586 | 13 / 9 | 0.483 |
| Receipt | 22 | +0.0071 | 16 / 6 | 0.121 | +0.7676 | 16 / 6 | 0.059 |
| HospBilling | 22 | -0.0004 | 11 / 11 | 0.610 | +0.0418 | 14 / 8 | 0.656 |

## Mean rank on mean F1 over 6 logs (1 = best)

- gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba): 5.50
- gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal: 3.33
- gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals: 3.33
- gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals: 3.33
- gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals: 3.33
- gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2: 4.33
- gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals: 4.83
- Friedman test over the logs: p = 0.400

## Variants kept per log

| Log | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 33 | 33 | 33 | 33 | 33 | 33 | 33 |
| BPIC15_2f | 27 | 27 | 27 | 27 | 27 | 27 | 27 |
| BPIC15_4f | 33 | 33 | 33 | 33 | 33 | 33 | 33 |
| BPIC15_5f | 31 | 31 | 31 | 31 | 31 | 31 | 31 |
| Receipt | 20 | 20 | 20 | 20 | 20 | 20 | 20 |
| HospBilling | 18 | 18 | 18 | 18 | 18 | 18 | 18 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 |
| BPIC15_2f | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 |
| BPIC15_4f | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 |
| BPIC15_5f | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 |
| Receipt | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 |
| HospBilling | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 |
