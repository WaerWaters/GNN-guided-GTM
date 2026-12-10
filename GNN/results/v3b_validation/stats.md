# Validation of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | gnn_detail_joint | final_selection | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gnn_v2_full | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full |  |  |  |  |  |
| gnn_v3b | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v3b_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v3b/weights.npz | 0.1 | 0.1 | 0.0 |  | full |  |  |  |  |  |
| gnn_v3b_action | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v3b_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full |  |  |  |  |  |
| gnn_v3b_detail | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v3b/weights.npz | 0.1 | 0.1 | 0.0 |  | full |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| gnn_v3b | gnn_v2_full | f1 | -0.0006 | 132 | 0.783 |
| gnn_v3b | gnn_v2_full | precision | +0.0020 | 132 | 0.100 |
| gnn_v3b | gnn_v2_full | fitness | -0.0029 | 132 | 0.002 |
| gnn_v3b | gnn_v2_full | simplicity | +0.0103 | 132 | 0.028 |
| gnn_v3b | gnn_v2_full | generalization | +0.0035 | 132 | 0.001 |
| gnn_v3b | gnn_v2_full | full_objective | -0.0560 | 132 | 0.820 |
| gnn_v3b_action | gnn_v2_full | f1 | -0.0032 | 132 | 0.283 |
| gnn_v3b_action | gnn_v2_full | precision | -0.0046 | 132 | 0.428 |
| gnn_v3b_action | gnn_v2_full | fitness | -0.0012 | 132 | 0.503 |
| gnn_v3b_action | gnn_v2_full | simplicity | -0.0051 | 132 | 0.974 |
| gnn_v3b_action | gnn_v2_full | generalization | +0.0044 | 132 | 0.078 |
| gnn_v3b_action | gnn_v2_full | full_objective | -0.2286 | 132 | 0.476 |
| gnn_v3b_detail | gnn_v2_full | f1 | +0.0028 | 132 | 0.008 |
| gnn_v3b_detail | gnn_v2_full | precision | +0.0067 | 132 | 0.001 |
| gnn_v3b_detail | gnn_v2_full | fitness | -0.0012 | 132 | 0.044 |
| gnn_v3b_detail | gnn_v2_full | simplicity | +0.0022 | 132 | 0.840 |
| gnn_v3b_detail | gnn_v2_full | generalization | +0.0045 | 132 | 0.005 |
| gnn_v3b_detail | gnn_v2_full | full_objective | +0.1604 | 132 | 0.006 |

### gnn_v3b against gnn_v2_full, per log (same seed; wins / losses = pairs where gnn_v3b is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0064 | 17 / 5 | 0.005 | +0.3295 | 13 / 9 | 0.054 |
| BPIC15_2f | 22 | +0.0011 | 14 / 8 | 0.262 | -0.0054 | 10 / 12 | 0.874 |
| BPIC15_4f | 22 | -0.0077 | 7 / 15 | 0.337 | -0.3691 | 9 / 13 | 0.610 |
| BPIC15_5f | 22 | +0.0139 | 15 / 7 | 0.001 | +0.7453 | 15 / 7 | 0.001 |
| Receipt | 22 | -0.0162 | 4 / 18 | 0.000 | -0.9500 | 4 / 18 | 0.010 |
| HospBilling | 22 | -0.0009 | 6 / 16 | 0.039 | -0.0864 | 11 / 11 | 0.443 |

### gnn_v3b_action against gnn_v2_full, per log (same seed; wins / losses = pairs where gnn_v3b_action is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0017 | 11 / 11 | 0.849 | +0.0768 | 14 / 8 | 0.874 |
| BPIC15_2f | 22 | -0.0096 | 11 / 11 | 0.750 | -0.5093 | 10 / 12 | 1.000 |
| BPIC15_4f | 22 | +0.0038 | 13 / 9 | 0.305 | +0.2393 | 13 / 9 | 0.198 |
| BPIC15_5f | 22 | +0.0015 | 11 / 11 | 0.679 | +0.1061 | 13 / 9 | 0.610 |
| Receipt | 22 | -0.0161 | 5 / 17 | 0.003 | -1.2922 | 5 / 17 | 0.002 |
| HospBilling | 22 | -0.0007 | 8 / 14 | 0.463 | +0.0077 | 13 / 9 | 0.849 |

### gnn_v3b_detail against gnn_v2_full, per log (same seed; wins / losses = pairs where gnn_v3b_detail is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0124 | 21 / 1 | 0.000 | +0.7527 | 20 / 2 | 0.000 |
| BPIC15_2f | 22 | +0.0033 | 16 / 6 | 0.017 | +0.0908 | 16 / 6 | 0.098 |
| BPIC15_4f | 22 | +0.0013 | 8 / 14 | 0.750 | +0.0893 | 13 / 9 | 0.588 |
| BPIC15_5f | 22 | +0.0058 | 15 / 7 | 0.121 | +0.3710 | 15 / 7 | 0.129 |
| Receipt | 22 | -0.0057 | 9 / 13 | 0.222 | -0.2995 | 9 / 13 | 0.262 |
| HospBilling | 22 | -0.0002 | 11 / 11 | 0.566 | -0.0422 | 12 / 10 | 0.899 |

## Mean rank on mean F1 over 6 logs (1 = best)

- gnn_v2_full: GNN v2 + final choice on the full log: 2.67
- gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log): 2.83
- gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice): 2.83
- gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice): 1.67
- Friedman test over the logs: p = 0.334

## Variants kept per log

| Log | gnn_v2_full: GNN v2 + final choice on the full log | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) |
|---|---|---|---|---|
| BPIC15_1f | 33 | 33 | 33 | 33 |
| BPIC15_2f | 27 | 27 | 27 | 27 |
| BPIC15_4f | 33 | 33 | 33 | 33 |
| BPIC15_5f | 31 | 31 | 31 | 31 |
| Receipt | 20 | 20 | 20 | 20 |
| HospBilling | 18 | 18 | 18 | 18 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | gnn_v2_full: GNN v2 + final choice on the full log | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) |
|---|---|---|---|---|
| BPIC15_1f | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 |
| BPIC15_2f | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 |
| BPIC15_4f | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 |
| BPIC15_5f | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 |
| Receipt | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 |
| HospBilling | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 |
