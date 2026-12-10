# Validation of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | gnn_detail_joint | final_selection | mutation_count | gnn_step_model | gnn_step_detail_model | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gnn_v3_h48l4 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree_h48l4/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2_h48l4/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v1d_tree_h48l4/weights.npz | GNN/models/v3d_h48l4/weights.npz |  |  |  |  |  |
| gnn_v3_h16l2 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree_h16l2/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2_h16l2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v1d_tree_h16l2/weights.npz | GNN/models/v3d_h16l2/weights.npz |  |  |  |  |  |
| gnn_v3_h32l3 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree_h32l3/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2_h32l3/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v1d_tree_h32l3/weights.npz | GNN/models/v3d_h32l3/weights.npz |  |  |  |  |  |
| gnn_v3_h96l4 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree_h96l4/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2_h96l4/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v1d_tree_h96l4/weights.npz | GNN/models/v3d_h96l4/weights.npz |  |  |  |  |  |
| gnn_v3_h64l6 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree_h64l6/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2_h64l6/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v1d_tree_h64l6/weights.npz | GNN/models/v3d_h64l6/weights.npz |  |  |  |  |  |
| gnn_v3 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v1d_tree/weights.npz | GNN/models/v3d/weights.npz |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| gnn_v3_h16l2 | gnn_v3_h48l4 | f1 | -0.0057 | 132 | 0.051 |
| gnn_v3_h16l2 | gnn_v3_h48l4 | precision | -0.0085 | 132 | 0.037 |
| gnn_v3_h16l2 | gnn_v3_h48l4 | fitness | -0.0025 | 132 | 0.005 |
| gnn_v3_h16l2 | gnn_v3_h48l4 | simplicity | -0.0088 | 132 | 0.332 |
| gnn_v3_h16l2 | gnn_v3_h48l4 | generalization | -0.0007 | 132 | 0.693 |
| gnn_v3_h16l2 | gnn_v3_h48l4 | full_objective | -0.4683 | 132 | 0.001 |
| gnn_v3_h32l3 | gnn_v3_h48l4 | f1 | -0.0045 | 132 | 0.014 |
| gnn_v3_h32l3 | gnn_v3_h48l4 | precision | -0.0064 | 132 | 0.017 |
| gnn_v3_h32l3 | gnn_v3_h48l4 | fitness | -0.0024 | 132 | 0.003 |
| gnn_v3_h32l3 | gnn_v3_h48l4 | simplicity | -0.0063 | 132 | 0.058 |
| gnn_v3_h32l3 | gnn_v3_h48l4 | generalization | +0.0051 | 132 | 0.003 |
| gnn_v3_h32l3 | gnn_v3_h48l4 | full_objective | -0.3642 | 132 | 0.000 |
| gnn_v3_h96l4 | gnn_v3_h48l4 | f1 | -0.0020 | 132 | 0.535 |
| gnn_v3_h96l4 | gnn_v3_h48l4 | precision | -0.0019 | 132 | 0.714 |
| gnn_v3_h96l4 | gnn_v3_h48l4 | fitness | -0.0020 | 132 | 0.650 |
| gnn_v3_h96l4 | gnn_v3_h48l4 | simplicity | +0.0015 | 132 | 0.207 |
| gnn_v3_h96l4 | gnn_v3_h48l4 | generalization | -0.0017 | 132 | 0.854 |
| gnn_v3_h96l4 | gnn_v3_h48l4 | full_objective | -0.2063 | 132 | 0.052 |
| gnn_v3_h64l6 | gnn_v3_h48l4 | f1 | -0.0005 | 132 | 0.681 |
| gnn_v3_h64l6 | gnn_v3_h48l4 | precision | -0.0001 | 132 | 0.841 |
| gnn_v3_h64l6 | gnn_v3_h48l4 | fitness | -0.0010 | 132 | 0.621 |
| gnn_v3_h64l6 | gnn_v3_h48l4 | simplicity | -0.0066 | 132 | 0.709 |
| gnn_v3_h64l6 | gnn_v3_h48l4 | generalization | -0.0019 | 132 | 0.512 |
| gnn_v3_h64l6 | gnn_v3_h48l4 | full_objective | -0.1413 | 132 | 0.274 |
| gnn_v3 | gnn_v3_h48l4 | f1 | +0.0013 | 132 | 0.066 |
| gnn_v3 | gnn_v3_h48l4 | precision | +0.0017 | 132 | 0.517 |
| gnn_v3 | gnn_v3_h48l4 | fitness | +0.0007 | 132 | 0.061 |
| gnn_v3 | gnn_v3_h48l4 | simplicity | -0.0036 | 132 | 0.680 |
| gnn_v3 | gnn_v3_h48l4 | generalization | -0.0004 | 132 | 0.962 |
| gnn_v3 | gnn_v3_h48l4 | full_objective | +0.0288 | 132 | 0.968 |

### gnn_v3_h16l2 against gnn_v3_h48l4, per log (same seed; wins / losses = pairs where gnn_v3_h16l2 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0029 | 14 / 8 | 0.050 | +0.1527 | 12 / 10 | 0.156 |
| BPIC15_2f | 22 | -0.0079 | 7 / 15 | 0.033 | -0.4570 | 7 / 15 | 0.036 |
| BPIC15_4f | 22 | +0.0022 | 13 / 9 | 0.483 | +0.0828 | 16 / 6 | 0.147 |
| BPIC15_5f | 22 | -0.0053 | 9 / 13 | 0.337 | -0.3521 | 9 / 13 | 0.222 |
| Receipt | 22 | -0.0262 | 4 / 18 | 0.001 | -2.0360 | 5 / 17 | 0.001 |
| HospBilling | 22 | +0.0004 | 15 / 7 | 0.290 | -0.1999 | 4 / 18 | 0.013 |

### gnn_v3_h32l3 against gnn_v3_h48l4, per log (same seed; wins / losses = pairs where gnn_v3_h32l3 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0035 | 11 / 11 | 0.524 | -0.1590 | 10 / 12 | 0.633 |
| BPIC15_2f | 22 | -0.0022 | 9 / 13 | 0.371 | -0.1728 | 7 / 15 | 0.262 |
| BPIC15_4f | 22 | +0.0009 | 13 / 9 | 0.524 | +0.0387 | 11 / 11 | 0.679 |
| BPIC15_5f | 22 | -0.0051 | 9 / 12 | 0.159 | -0.2994 | 8 / 13 | 0.181 |
| Receipt | 22 | -0.0185 | 2 / 20 | 0.000 | -1.3964 | 1 / 21 | 0.000 |
| HospBilling | 22 | +0.0013 | 17 / 5 | 0.005 | -0.1963 | 3 / 19 | 0.005 |

### gnn_v3_h96l4 against gnn_v3_h48l4, per log (same seed; wins / losses = pairs where gnn_v3_h96l4 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0015 | 8 / 14 | 0.353 | -0.1059 | 10 / 12 | 0.248 |
| BPIC15_2f | 22 | -0.0089 | 9 / 13 | 0.085 | -0.5256 | 11 / 11 | 0.113 |
| BPIC15_4f | 22 | +0.0036 | 16 / 6 | 0.014 | +0.1306 | 10 / 12 | 0.588 |
| BPIC15_5f | 22 | +0.0018 | 11 / 11 | 0.503 | +0.0763 | 11 / 11 | 0.874 |
| Receipt | 22 | -0.0079 | 6 / 16 | 0.030 | -0.8134 | 6 / 16 | 0.021 |
| HospBilling | 22 | +0.0007 | 16 / 6 | 0.042 | +0.0002 | 10 / 12 | 0.924 |

### gnn_v3_h64l6 against gnn_v3_h48l4, per log (same seed; wins / losses = pairs where gnn_v3_h64l6 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0037 | 16 / 6 | 0.036 | +0.2087 | 14 / 8 | 0.088 |
| BPIC15_2f | 22 | -0.0007 | 12 / 10 | 0.874 | -0.1003 | 12 / 10 | 0.463 |
| BPIC15_4f | 22 | +0.0014 | 10 / 12 | 0.924 | +0.0824 | 12 / 10 | 0.610 |
| BPIC15_5f | 22 | +0.0017 | 9 / 13 | 0.899 | +0.0744 | 9 / 13 | 1.000 |
| Receipt | 22 | -0.0102 | 10 / 12 | 0.074 | -1.0969 | 4 / 18 | 0.003 |
| HospBilling | 22 | +0.0012 | 14 / 8 | 0.023 | -0.0159 | 11 / 11 | 0.799 |

### gnn_v3 against gnn_v3_h48l4, per log (same seed; wins / losses = pairs where gnn_v3 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0033 | 16 / 6 | 0.017 | +0.1770 | 15 / 7 | 0.036 |
| BPIC15_2f | 22 | -0.0024 | 11 / 11 | 0.503 | -0.1607 | 10 / 12 | 0.371 |
| BPIC15_4f | 22 | +0.0015 | 13 / 9 | 0.463 | +0.0637 | 13 / 9 | 0.633 |
| BPIC15_5f | 22 | +0.0003 | 9 / 13 | 0.924 | -0.0254 | 8 / 14 | 0.924 |
| Receipt | 22 | +0.0040 | 15 / 7 | 0.337 | +0.1642 | 10 / 12 | 0.949 |
| HospBilling | 22 | +0.0008 | 14 / 8 | 0.063 | -0.0463 | 11 / 11 | 0.566 |

## Mean rank on mean F1 over 6 logs (1 = best)

- gnn_v3_h48l4: GNN v3, models 48 wide x 4 layers (retrained): 3.83
- gnn_v3_h16l2: GNN v3, models 16 wide x 2 layers (retrained): 4.50
- gnn_v3_h32l3: GNN v3, models 32 wide x 3 layers (retrained): 4.17
- gnn_v3_h96l4: GNN v3, models 96 wide x 4 layers (retrained): 3.33
- gnn_v3_h64l6: GNN v3, models 64 wide x 6 layers (retrained): 2.50
- gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model: 2.67
- Friedman test over the logs: p = 0.345

## Variants kept per log

| Log | gnn_v3_h48l4: GNN v3, models 48 wide x 4 layers (retrained) | gnn_v3_h16l2: GNN v3, models 16 wide x 2 layers (retrained) | gnn_v3_h32l3: GNN v3, models 32 wide x 3 layers (retrained) | gnn_v3_h96l4: GNN v3, models 96 wide x 4 layers (retrained) | gnn_v3_h64l6: GNN v3, models 64 wide x 6 layers (retrained) | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model |
|---|---|---|---|---|---|---|
| BPIC15_1f | 33 | 33 | 33 | 33 | 33 | 33 |
| BPIC15_2f | 27 | 27 | 27 | 27 | 27 | 27 |
| BPIC15_4f | 33 | 33 | 33 | 33 | 33 | 33 |
| BPIC15_5f | 31 | 31 | 31 | 31 | 31 | 31 |
| Receipt | 20 | 20 | 20 | 20 | 20 | 20 |
| HospBilling | 18 | 18 | 18 | 18 | 18 | 18 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | gnn_v3_h48l4: GNN v3, models 48 wide x 4 layers (retrained) | gnn_v3_h16l2: GNN v3, models 16 wide x 2 layers (retrained) | gnn_v3_h32l3: GNN v3, models 32 wide x 3 layers (retrained) | gnn_v3_h96l4: GNN v3, models 96 wide x 4 layers (retrained) | gnn_v3_h64l6: GNN v3, models 64 wide x 6 layers (retrained) | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model |
|---|---|---|---|---|---|---|
| BPIC15_1f | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 |
| BPIC15_2f | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 |
| BPIC15_4f | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 |
| BPIC15_5f | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 |
| Receipt | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 |
| HospBilling | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 |
