# Benchmark of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope | gnn_detail_model | gnn_detail_tau | gnn_detail_eps | gnn_detail_share | algorithm | random_creation_rate | elite_rate | generator | tournament_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| gnn_v1 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all |  |  |  |  |  |  |  |  |  |
| gnn_v2 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1d_tree/weights.npz | 0.1 | 0.1 | all | GNN/models/v2b2/weights.npz | 0.1 | 0.1 | 0.0 |  |  |  |  |  |

## Paired tests (version minus the one it is tested against; same log and seed, 60 s runs)

| Version | Against | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|---|
| gnn_v1 | baseline | f1 | +0.0040 | 220 | 0.020 |
| gnn_v1 | baseline | precision | +0.0021 | 220 | 0.717 |
| gnn_v1 | baseline | fitness | +0.0017 | 220 | 0.000 |
| gnn_v1 | baseline | simplicity | -0.0115 | 220 | 0.027 |
| gnn_v1 | baseline | generalization | +0.0001 | 220 | 0.861 |
| gnn_v1 | baseline | full_objective | +0.0270 | 220 | 0.510 |
| gnn_v2 | baseline | f1 | +0.0073 | 220 | 0.052 |
| gnn_v2 | baseline | precision | +0.0104 | 220 | 0.018 |
| gnn_v2 | baseline | fitness | -0.0002 | 220 | 0.614 |
| gnn_v2 | baseline | simplicity | +0.0034 | 220 | 0.612 |
| gnn_v2 | baseline | generalization | -0.0121 | 220 | 0.000 |
| gnn_v2 | baseline | full_objective | +0.2803 | 220 | 0.005 |
| gnn_v2 | gnn_v1 | f1 | +0.0033 | 220 | 0.817 |
| gnn_v2 | gnn_v1 | precision | +0.0084 | 220 | 0.003 |
| gnn_v2 | gnn_v1 | fitness | -0.0019 | 220 | 0.001 |
| gnn_v2 | gnn_v1 | simplicity | +0.0149 | 220 | 0.004 |
| gnn_v2 | gnn_v1 | generalization | -0.0122 | 220 | 0.000 |
| gnn_v2 | gnn_v1 | full_objective | +0.2534 | 220 | 0.009 |

### gnn_v1 against baseline, per log (same seed; wins / losses = pairs where gnn_v1 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0015 | 13 / 9 | 0.063 | +0.2263 | 14 / 8 | 0.054 |
| 2020-dd | 22 | +0.0025 | 14 / 8 | 0.010 | +0.1618 | 15 / 7 | 0.166 |
| 2013-op | 22 | +0.0039 | 21 / 0 | 0.000 | +0.3732 | 21 / 0 | 0.000 |
| 2020-ptc | 22 | +0.0013 | 12 / 10 | 0.113 | +0.0649 | 12 / 10 | 0.305 |
| RTF | 22 | -0.0095 | 9 / 13 | 0.113 | -0.8853 | 7 / 15 | 0.028 |
| 2020-id | 22 | +0.0476 | 13 / 9 | 0.949 | +0.8208 | 10 / 12 | 0.702 |
| 2020-pl | 22 | +0.0017 | 12 / 10 | 0.503 | +0.1235 | 13 / 9 | 0.353 |
| 2013-i | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| 2019 | 22 | +0.0042 | 11 / 11 | 0.503 | +0.2423 | 13 / 9 | 0.610 |
| 2017 | 22 | -0.0134 | 11 / 11 | 0.610 | -0.8580 | 5 / 17 | 0.068 |

### gnn_v2 against baseline, per log (same seed; wins / losses = pairs where gnn_v2 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0005 | 11 / 11 | 0.849 | +0.2607 | 16 / 6 | 0.019 |
| 2020-dd | 22 | +0.0021 | 14 / 8 | 0.105 | +0.3074 | 15 / 7 | 0.059 |
| 2013-op | 22 | -0.0047 | 3 / 13 | 0.029 | -0.3379 | 3 / 13 | 0.026 |
| 2020-ptc | 22 | +0.0008 | 10 / 12 | 0.750 | +0.1088 | 14 / 8 | 0.198 |
| RTF | 22 | +0.0006 | 12 / 10 | 0.758 | -0.2863 | 12 / 10 | 0.709 |
| 2020-id | 22 | +0.0625 | 16 / 6 | 0.016 | +1.9536 | 15 / 7 | 0.017 |
| 2020-pl | 22 | +0.0003 | 15 / 7 | 0.524 | -0.0048 | 13 / 9 | 0.799 |
| 2013-i | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| 2019 | 22 | +0.0032 | 15 / 7 | 0.353 | +0.2720 | 14 / 8 | 0.198 |
| 2017 | 22 | +0.0073 | 14 / 8 | 0.085 | +0.5300 | 16 / 6 | 0.030 |

### gnn_v2 against gnn_v1, per log (same seed; wins / losses = pairs where gnn_v2 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | -0.0009 | 5 / 17 | 0.006 | +0.0344 | 13 / 9 | 0.566 |
| 2020-dd | 22 | -0.0004 | 10 / 12 | 0.679 | +0.1456 | 14 / 8 | 0.068 |
| 2013-op | 22 | -0.0086 | 2 / 20 | 0.000 | -0.7111 | 0 / 22 | 0.000 |
| 2020-ptc | 22 | -0.0004 | 8 / 14 | 0.054 | +0.0439 | 13 / 9 | 0.656 |
| RTF | 22 | +0.0101 | 16 / 6 | 0.036 | +0.5990 | 16 / 6 | 0.074 |
| 2020-id | 22 | +0.0148 | 17 / 5 | 0.003 | +1.1328 | 19 / 3 | 0.001 |
| 2020-pl | 22 | -0.0013 | 12 / 10 | 0.483 | -0.1284 | 12 / 10 | 0.463 |
| 2013-i | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| 2019 | 22 | -0.0010 | 14 / 8 | 0.949 | +0.0298 | 14 / 8 | 0.483 |
| 2017 | 22 | +0.0207 | 12 / 10 | 0.222 | +1.3880 | 16 / 6 | 0.017 |

## Mean rank on mean F1 over 10 logs (1 = best)

- baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 2.50
- gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba): 1.60
- gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2): 1.90
- Friedman test over the logs: p = 0.045

## Variants kept per log

| Log | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) |
|---|---|---|---|
| 2020-rfp | 16 | 16 | 16 |
| 2020-dd | 15 | 15 | 15 |
| 2013-op | 22 | 22 | 22 |
| 2020-ptc | 30 | 30 | 30 |
| RTF | 11 | 11 | 11 |
| 2020-id | 40 | 40 | 40 |
| 2020-pl | 48 | 48 | 48 |
| 2013-i | 23 | 23 | 23 |
| 2019 | 53 | 53 | 53 |
| 2017 | 84 | 84 | 84 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) |
|---|---|---|---|
| 2020-rfp | 2.0 / 39.0 | 2.0 / 39.0 | 2.0 / 39.0 |
| 2020-dd | 4.9 / 36.1 | 4.9 / 36.1 | 4.9 / 36.1 |
| 2013-op | 10.8 / 30.2 | 10.8 / 30.2 | 10.8 / 30.2 |
| 2020-ptc | 5.4 / 35.6 | 5.4 / 35.6 | 5.4 / 35.6 |
| RTF | 8.0 / 33.0 | 8.0 / 33.0 | 8.0 / 33.0 |
| 2020-id | 4.7 / 36.3 | 4.7 / 36.3 | 4.7 / 36.3 |
| 2020-pl | 3.7 / 37.3 | 3.7 / 37.3 | 3.7 / 37.3 |
| 2013-i | 4.4 / 36.6 | 4.4 / 36.6 | 4.4 / 36.6 |
| 2019 | 5.8 / 35.2 | 5.8 / 35.2 | 5.8 / 35.2 |
| 2017 | 13.5 / 27.5 | 13.5 / 27.5 | 13.5 / 27.5 |
