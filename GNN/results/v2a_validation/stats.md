# Validation of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gnn_v1_fast | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all |  |  |  |  |  |
| gnn_v2a | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v2a/weights.npz | 0.1 | 0.1 | all |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| gnn_v2a | gnn_v1_fast | f1 | +0.0009 | 132 | 0.221 |
| gnn_v2a | gnn_v1_fast | precision | +0.0027 | 132 | 0.477 |
| gnn_v2a | gnn_v1_fast | fitness | -0.0018 | 132 | 0.050 |
| gnn_v2a | gnn_v1_fast | simplicity | +0.0157 | 132 | 0.003 |
| gnn_v2a | gnn_v1_fast | generalization | +0.0031 | 132 | 0.291 |
| gnn_v2a | gnn_v1_fast | full_objective | -0.2814 | 132 | 0.706 |

### gnn_v2a against gnn_v1_fast, per log (same seed; wins / losses = pairs where gnn_v2a is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0041 | 5 / 17 | 0.030 | -0.3932 | 7 / 15 | 0.036 |
| BPIC15_2f | 22 | -0.0231 | 8 / 14 | 0.105 | -3.0125 | 10 / 12 | 0.166 |
| BPIC15_4f | 22 | +0.0167 | 12 / 10 | 0.321 | +0.8384 | 15 / 7 | 0.198 |
| BPIC15_5f | 22 | +0.0123 | 7 / 15 | 0.633 | +0.5512 | 7 / 15 | 0.588 |
| Receipt | 22 | +0.0031 | 11 / 11 | 0.750 | +0.1319 | 12 / 10 | 0.799 |
| HospBilling | 22 | +0.0006 | 10 / 12 | 0.899 | +0.1961 | 14 / 8 | 0.054 |

## Mean rank on mean F1 over 6 logs (1 = best)

- gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba): 1.67
- gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels): 1.33

## Variants kept per log

| Log | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) |
|---|---|---|
| BPIC15_1f | 33 | 33 |
| BPIC15_2f | 27 | 27 |
| BPIC15_4f | 33 | 33 |
| BPIC15_5f | 31 | 31 |
| Receipt | 20 | 20 |
| HospBilling | 18 | 18 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) |
|---|---|---|
| BPIC15_1f | 12.0 / 29.0 | 12.0 / 29.0 |
| BPIC15_2f | 13.8 / 27.2 | 13.8 / 27.2 |
| BPIC15_4f | 20.8 / 20.2 | 20.8 / 20.2 |
| BPIC15_5f | 15.3 / 25.7 | 15.3 / 25.7 |
| Receipt | 4.5 / 36.5 | 4.5 / 36.5 |
| HospBilling | 6.4 / 34.6 | 6.4 / 34.6 |
