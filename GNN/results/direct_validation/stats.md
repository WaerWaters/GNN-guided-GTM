# Validation of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | gnn_detail_joint | final_selection | mutation_count | gnn_step_model | gnn_step_detail_model | evaluation | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline_full | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  | full |  |  |  |  |  |  |  |  |  |
| baseline_full_direct | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  | full |  |  |  | direct |  |  |  |  |  |
| gnn_v3 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v1d_tree/weights.npz | GNN/models/v3d/weights.npz |  |  |  |  |  |  |
| gnn_v3_direct | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v1d_tree/weights.npz | GNN/models/v3d/weights.npz | direct |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| baseline_full_direct | baseline_full | f1 | -0.0015 | 132 | 0.002 |
| baseline_full_direct | baseline_full | precision | -0.0040 | 132 | 0.477 |
| baseline_full_direct | baseline_full | fitness | +0.0024 | 132 | 0.000 |
| baseline_full_direct | baseline_full | simplicity | -0.0002 | 132 | 0.776 |
| baseline_full_direct | baseline_full | generalization | +0.0016 | 132 | 0.053 |
| baseline_full_direct | baseline_full | full_objective | +0.0987 | 132 | 0.000 |
| gnn_v3 | baseline_full | f1 | +0.0372 | 132 | 0.000 |
| gnn_v3 | baseline_full | precision | +0.0524 | 132 | 0.000 |
| gnn_v3 | baseline_full | fitness | +0.0127 | 132 | 0.000 |
| gnn_v3 | baseline_full | simplicity | -0.0448 | 132 | 0.000 |
| gnn_v3 | baseline_full | generalization | +0.0128 | 132 | 0.000 |
| gnn_v3 | baseline_full | full_objective | +3.0001 | 132 | 0.000 |
| gnn_v3_direct | baseline_full | f1 | +0.0382 | 132 | 0.000 |
| gnn_v3_direct | baseline_full | precision | +0.0541 | 132 | 0.000 |
| gnn_v3_direct | baseline_full | fitness | +0.0130 | 132 | 0.000 |
| gnn_v3_direct | baseline_full | simplicity | -0.0452 | 132 | 0.000 |
| gnn_v3_direct | baseline_full | generalization | +0.0135 | 132 | 0.000 |
| gnn_v3_direct | baseline_full | full_objective | +3.0091 | 132 | 0.000 |
| gnn_v3_direct | gnn_v3 | f1 | +0.0010 | 132 | 0.674 |
| gnn_v3_direct | gnn_v3 | precision | +0.0016 | 132 | 0.655 |
| gnn_v3_direct | gnn_v3 | fitness | +0.0002 | 132 | 0.327 |
| gnn_v3_direct | gnn_v3 | simplicity | -0.0004 | 132 | 0.612 |
| gnn_v3_direct | gnn_v3 | generalization | +0.0006 | 132 | 0.208 |
| gnn_v3_direct | gnn_v3 | full_objective | +0.0090 | 132 | 0.263 |

### baseline_full_direct against baseline_full, per log (same seed; wins / losses = pairs where baseline_full_direct is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0006 | 10 / 7 | 0.943 | -0.0542 | 13 / 4 | 0.287 |
| BPIC15_2f | 22 | -0.0087 | 18 / 4 | 0.033 | +0.4077 | 18 / 4 | 0.003 |
| BPIC15_4f | 22 | -0.0002 | 9 / 2 | 0.182 | +0.1260 | 9 / 2 | 0.050 |
| BPIC15_5f | 22 | +0.0003 | 11 / 4 | 0.256 | +0.1104 | 13 / 2 | 0.012 |
| Receipt | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| HospBilling | 22 | +0.0001 | 2 / 0 | 0.180 | +0.0024 | 2 / 0 | 0.180 |

### gnn_v3 against baseline_full, per log (same seed; wins / losses = pairs where gnn_v3 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0113 | 19 / 3 | 0.000 | +0.7555 | 19 / 3 | 0.000 |
| BPIC15_2f | 22 | +0.1446 | 21 / 1 | 0.000 | +12.1550 | 22 / 0 | 0.000 |
| BPIC15_4f | 22 | +0.0262 | 16 / 6 | 0.028 | +1.5126 | 19 / 3 | 0.000 |
| BPIC15_5f | 22 | +0.0248 | 17 / 5 | 0.004 | +1.5085 | 19 / 3 | 0.000 |
| Receipt | 22 | +0.0145 | 18 / 4 | 0.003 | +1.7219 | 20 / 2 | 0.000 |
| HospBilling | 22 | +0.0015 | 12 / 10 | 0.924 | +0.3469 | 17 / 5 | 0.005 |

### gnn_v3_direct against baseline_full, per log (same seed; wins / losses = pairs where gnn_v3_direct is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0113 | 19 / 3 | 0.000 | +0.7520 | 19 / 3 | 0.000 |
| BPIC15_2f | 22 | +0.1446 | 21 / 1 | 0.000 | +12.1550 | 22 / 0 | 0.000 |
| BPIC15_4f | 22 | +0.0262 | 16 / 6 | 0.028 | +1.5164 | 19 / 3 | 0.000 |
| BPIC15_5f | 22 | +0.0248 | 17 / 5 | 0.004 | +1.5085 | 19 / 3 | 0.000 |
| Receipt | 22 | +0.0205 | 19 / 3 | 0.000 | +1.7702 | 20 / 2 | 0.000 |
| HospBilling | 22 | +0.0015 | 11 / 11 | 0.702 | +0.3523 | 17 / 5 | 0.005 |

### gnn_v3_direct against gnn_v3, per log (same seed; wins / losses = pairs where gnn_v3_direct is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | +0.0001 | 2 / 0 | 0.180 | -0.0035 | 1 / 1 | 0.655 |
| BPIC15_2f | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| BPIC15_4f | 22 | -0.0001 | 0 / 1 | 0.317 | +0.0038 | 1 / 0 | 0.317 |
| BPIC15_5f | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| Receipt | 22 | +0.0060 | 1 / 0 | 0.317 | +0.0483 | 1 / 0 | 0.317 |
| HospBilling | 22 | -0.0001 | 2 / 2 | 0.715 | +0.0054 | 3 / 1 | 0.465 |

## Mean rank on mean F1 over 6 logs (1 = best)

- baseline_full: baseline + final choice on the full log: 3.33
- baseline_full_direct: baseline + final choice on the full log, direct evaluation: 3.67
- gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model: 1.33
- gnn_v3_direct: GNN v3, direct evaluation: 1.67
- Friedman test over the logs: p = 0.002

## Variants kept per log

| Log | baseline_full: baseline + final choice on the full log | baseline_full_direct: baseline + final choice on the full log, direct evaluation | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | gnn_v3_direct: GNN v3, direct evaluation |
|---|---|---|---|---|
| BPIC15_1f | 33 | 33 | 33 | 33 |
| BPIC15_2f | 27 | 27 | 27 | 27 |
| BPIC15_4f | 33 | 33 | 33 | 33 |
| BPIC15_5f | 31 | 31 | 31 | 31 |
| Receipt | 20 | 20 | 20 | 20 |
| HospBilling | 18 | 18 | 18 | 18 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | baseline_full: baseline + final choice on the full log | baseline_full_direct: baseline + final choice on the full log, direct evaluation | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | gnn_v3_direct: GNN v3, direct evaluation |
|---|---|---|---|---|
| BPIC15_1f | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 | 12.0 / 29.0 |
| BPIC15_2f | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 | 13.8 / 27.2 |
| BPIC15_4f | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 | 20.8 / 20.2 |
| BPIC15_5f | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 | 15.3 / 25.7 |
| Receipt | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 | 4.5 / 36.5 |
| HospBilling | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 | 6.4 / 34.6 |
