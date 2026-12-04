# Benchmark of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gnn_v1 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all |  |  |  |  |  |
| gnn_v1_fast | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| gnn_v1_fast | gnn_v1 | f1 | +0.0031 | 220 | 0.842 |
| gnn_v1_fast | gnn_v1 | precision | +0.0043 | 220 | 0.333 |
| gnn_v1_fast | gnn_v1 | fitness | -0.0005 | 220 | 0.851 |
| gnn_v1_fast | gnn_v1 | simplicity | -0.0015 | 220 | 0.606 |
| gnn_v1_fast | gnn_v1 | generalization | +0.0019 | 220 | 0.105 |
| gnn_v1_fast | gnn_v1 | full_objective | +0.1189 | 220 | 0.798 |

### gnn_v1_fast against gnn_v1, per log (same seed; wins / losses = pairs where gnn_v1_fast is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0005 | 10 / 12 | 0.750 | -0.1030 | 8 / 14 | 0.046 |
| 2020-dd | 22 | +0.0017 | 12 / 10 | 0.899 | +0.2072 | 17 / 5 | 0.030 |
| 2013-op | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| 2020-ptc | 22 | +0.0001 | 12 / 10 | 0.656 | -0.0216 | 9 / 13 | 0.610 |
| RTF | 22 | -0.0007 | 5 / 16 | 0.149 | +0.0487 | 10 / 11 | 0.931 |
| 2020-id | 22 | +0.0263 | 10 / 12 | 0.750 | +0.9053 | 10 / 12 | 0.775 |
| 2020-pl | 22 | +0.0018 | 14 / 8 | 0.321 | +0.1520 | 11 / 11 | 0.465 |
| 2013-i | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| 2019 | 22 | -0.0027 | 15 / 7 | 0.337 | -0.1066 | 12 / 10 | 0.290 |
| 2017 | 22 | +0.0049 | 12 / 10 | 0.588 | +0.1070 | 9 / 13 | 0.924 |

## Mean rank on mean F1 over 10 logs (1 = best)

- gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1): 1.50
- gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba): 1.50

## Variants kept per log

| Log | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) |
|---|---|---|
| 2020-rfp | 16 | 16 |
| 2020-dd | 15 | 15 |
| 2013-op | 22 | 22 |
| 2020-ptc | 30 | 30 |
| RTF | 11 | 11 |
| 2020-id | 40 | 40 |
| 2020-pl | 48 | 48 |
| 2013-i | 23 | 23 |
| 2019 | 53 | 53 |
| 2017 | 84 | 84 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) |
|---|---|---|
| 2020-rfp | 2.0 / 39.0 | 2.0 / 39.0 |
| 2020-dd | 4.9 / 36.1 | 4.9 / 36.1 |
| 2013-op | 10.8 / 30.2 | 10.8 / 30.2 |
| 2020-ptc | 5.4 / 35.6 | 5.4 / 35.6 |
| RTF | 8.0 / 33.0 | 8.0 / 33.0 |
| 2020-id | 4.7 / 36.3 | 4.7 / 36.3 |
| 2020-pl | 3.7 / 37.3 | 3.7 / 37.3 |
| 2013-i | 4.4 / 36.6 | 4.4 / 36.6 |
| 2019 | 5.8 / 35.2 | 5.8 / 35.2 |
| 2017 | 13.5 / 27.5 | 13.5 / 27.5 |
