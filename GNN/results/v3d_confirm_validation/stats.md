# Validation of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | gnn_detail_joint | final_selection | mutation_count | gnn_step_model | gnn_step_detail_model | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gnn_v3c_k2 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 |  |  |  |  |  |  |  |
| gnn_v3d_detail | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  | full | 2 | GNN/models/v1d_tree/weights.npz | GNN/models/v3d/weights.npz |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| gnn_v3d_detail | gnn_v3c_k2 | f1 | +0.0023 | 264 | 0.017 |
| gnn_v3d_detail | gnn_v3c_k2 | precision | +0.0031 | 264 | 0.001 |
| gnn_v3d_detail | gnn_v3c_k2 | fitness | +0.0014 | 264 | 0.226 |
| gnn_v3d_detail | gnn_v3c_k2 | simplicity | +0.0033 | 264 | 0.201 |
| gnn_v3d_detail | gnn_v3c_k2 | generalization | +0.0047 | 264 | 0.046 |
| gnn_v3d_detail | gnn_v3c_k2 | full_objective | +0.2143 | 264 | 0.000 |

### gnn_v3d_detail against gnn_v3c_k2, per log (same seed; wins / losses = pairs where gnn_v3d_detail is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| BPIC15_1f | 44 | +0.0048 | 31 / 13 | 0.001 | +0.3204 | 29 / 15 | 0.001 |
| BPIC15_2f | 44 | +0.0013 | 26 / 18 | 0.120 | +0.0959 | 25 / 19 | 0.135 |
| BPIC15_4f | 44 | +0.0009 | 23 / 21 | 0.583 | +0.0459 | 22 / 22 | 0.768 |
| BPIC15_5f | 44 | +0.0014 | 25 / 18 | 0.491 | +0.1253 | 28 / 15 | 0.272 |
| Receipt | 44 | +0.0067 | 26 / 18 | 0.011 | +0.6094 | 28 / 16 | 0.008 |
| HospBilling | 44 | -0.0014 | 13 / 31 | 0.000 | +0.0890 | 29 / 15 | 0.151 |

## Mean rank on mean F1 over 6 logs (1 = best)

- gnn_v3c_k2: GNN v2 + A, always two mutations: 1.83
- gnn_v3d_detail: GNN v3d, only the second-step detail model: 1.17

## Variants kept per log

| Log | gnn_v3c_k2: GNN v2 + A, always two mutations | gnn_v3d_detail: GNN v3d, only the second-step detail model |
|---|---|---|
| BPIC15_1f | 33 | 33 |
| BPIC15_2f | 27 | 27 |
| BPIC15_4f | 33 | 33 |
| BPIC15_5f | 31 | 31 |
| Receipt | 20 | 20 |
| HospBilling | 18 | 18 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | gnn_v3c_k2: GNN v2 + A, always two mutations | gnn_v3d_detail: GNN v3d, only the second-step detail model |
|---|---|---|
| BPIC15_1f | 12.6 / 28.4 | 12.6 / 28.4 |
| BPIC15_2f | 14.2 / 26.8 | 14.2 / 26.8 |
| BPIC15_4f | 21.5 / 19.5 | 21.5 / 19.5 |
| BPIC15_5f | 15.7 / 25.3 | 15.7 / 25.3 |
| Receipt | 4.6 / 36.4 | 4.6 / 36.4 |
| HospBilling | 6.5 / 34.5 | 6.5 / 34.5 |
