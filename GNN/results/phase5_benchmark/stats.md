# Benchmark of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | chooser | gnn_model | gnn_tau | gnn_eps | gnn_scope |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 |  |  |  |  |  |
| gnn_tree_t01 | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | gnn | GNN/models/v1_tree/weights.npz | 0.1 | 0.1 | all |

## Paired tests against baseline (same log and seed, 60 s runs)

| Version | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|
| gnn_tree_t01 | f1 | +0.0019 | 219 | 0.589 |
| gnn_tree_t01 | precision | +0.0017 | 219 | 0.470 |
| gnn_tree_t01 | fitness | +0.0008 | 219 | 0.046 |
| gnn_tree_t01 | simplicity | -0.0090 | 219 | 0.058 |
| gnn_tree_t01 | generalization | -0.0018 | 219 | 0.174 |
| gnn_tree_t01 | full_objective | +0.0035 | 219 | 0.917 |

### gnn_tree_t01 against baseline, per log (same seed; wins / losses = pairs where gnn_tree_t01 is higher / lower)

| Log | Pairs | F1: difference | F1: wins / losses | F1: p | Full objective: difference | Full objective: wins / losses | Full objective: p |
|---|---|---|---|---|---|---|---|
| 2020-rfp | 22 | +0.0048 | 14 / 8 | 0.187 | +0.3088 | 17 / 5 | 0.017 |
| 2020-dd | 22 | +0.0003 | 13 / 9 | 0.353 | +0.1690 | 14 / 8 | 0.036 |
| 2013-op | 22 | +0.0031 | 20 / 1 | 0.000 | +0.3031 | 20 / 1 | 0.000 |
| 2020-ptc | 22 | +0.0015 | 15 / 7 | 0.054 | +0.0315 | 10 / 12 | 0.858 |
| RTF | 22 | -0.0114 | 7 / 15 | 0.137 | -0.9785 | 6 / 16 | 0.008 |
| 2020-id | 22 | -0.0009 | 11 / 11 | 0.353 | -0.2277 | 11 / 11 | 0.330 |
| 2020-pl | 22 | -0.0031 | 7 / 15 | 0.030 | -0.2552 | 8 / 14 | 0.033 |
| 2013-i | 22 | +0.0000 | 0 / 0 | 1.000 | +0.0000 | 0 / 0 | 1.000 |
| 2019 | 22 | +0.0163 | 10 / 12 | 0.610 | +0.3293 | 9 / 13 | 0.566 |
| 2017 | 21 | +0.0082 | 11 / 10 | 0.658 | +0.3712 | 8 / 13 | 0.812 |

## Mean rank on mean F1 over 10 logs (1 = best)

- baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 1.60
- gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1): 1.40

## Variants kept per log

| Log | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) |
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

| Log | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) |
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
| 2017 | 13.4 / 27.6 | 13.5 / 27.5 |
