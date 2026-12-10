# Validation of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | gnn_detail_joint | final_selection | mutation_count | gnn_step_model | gnn_step_detail_model | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gnn_v3_reserve | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full_reserve | 2 | GNN/models/v1d_tree/weights.npz | GNN/models/v3d/weights.npz |  |  |  |  |  |
| gnn_v3 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v1d_tree/weights.npz | GNN/models/v3d/weights.npz |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| gnn_v3 | gnn_v3_reserve | f1 | +0.0007 | 132 | 0.234 |
| gnn_v3 | gnn_v3_reserve | precision | +0.0008 | 132 | 0.211 |
| gnn_v3 | gnn_v3_reserve | fitness | -0.0002 | 132 | 0.865 |
| gnn_v3 | gnn_v3_reserve | simplicity | +0.0012 | 132 | 0.284 |
| gnn_v3 | gnn_v3_reserve | generalization | -0.0025 | 132 | 0.278 |
| gnn_v3 | gnn_v3_reserve | full_objective | -0.0597 | 132 | 0.413 |

### gnn_v3 against gnn_v3_reserve, per log (same seed; wins / losses = pairs where gnn_v3 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 22 | -0.0005 | 12 / 10 | 0.949 | -0.0369 | 10 / 12 | 0.656 |
| BPIC15_2f | 22 | -0.0002 | 10 / 12 | 0.975 | -0.0002 | 10 / 12 | 0.849 |
| BPIC15_4f | 22 | -0.0016 | 9 / 12 | 0.664 | -0.0781 | 11 / 10 | 0.715 |
| BPIC15_5f | 22 | -0.0033 | 8 / 14 | 0.176 | -0.1850 | 7 / 14 | 0.251 |
| Receipt | 22 | +0.0100 | 10 / 12 | 0.483 | -0.1117 | 9 / 13 | 0.388 |
| HospBilling | 22 | -0.0002 | 12 / 10 | 0.443 | +0.0536 | 13 / 9 | 0.353 |

## Mean rank on mean F1 over 6 logs (1 = best)

- gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve): 1.17
- gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model: 1.83

## Variants kept per log

| Log | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model |
|---|---|---|
| BPIC15_1f | 33 | 33 |
| BPIC15_2f | 27 | 27 |
| BPIC15_4f | 33 | 33 |
| BPIC15_5f | 31 | 31 |
| Receipt | 20 | 20 |
| HospBilling | 18 | 18 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model |
|---|---|---|
| BPIC15_1f | 12.0 / 29.0 | 12.0 / 29.0 |
| BPIC15_2f | 13.8 / 27.2 | 13.8 / 27.2 |
| BPIC15_4f | 20.8 / 20.2 | 20.8 / 20.2 |
| BPIC15_5f | 15.3 / 25.7 | 15.3 / 25.7 |
| Receipt | 4.5 / 36.5 | 4.5 / 36.5 |
| HospBilling | 6.4 / 34.6 | 6.4 / 34.6 |
