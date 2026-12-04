# Offline evaluation of v1dc_tree

Validation logs: BPIC15_1f, BPIC15_2f, BPIC15_4f, BPIC15_5f, HospBilling, Receipt (48 runs). Training data: v1dl (470 runs). An action's improve chance = the share of its tries that improved the tree by more than 0.05. Top-1 = the improve chance of the top-scored action; random = of a uniformly random action; GTM = of GTM's random choice (a random type, then a random action); sampled = of an action drawn as the GNN chooser will (tau 1.0, eps 0.2); lift = top-1 / random. Found = of the trees with an improving action, the share where the top-scored action improves.

## all densely labelled trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v1dc_tree | 3364 | 51.04 % | 18.80 % | 21.03 % | 31.34 % | 2.71 | 58.2 % | 0.365 | 0.445 |
| v1d_tree | 3364 | 51.29 % | 18.80 % | 21.03 % | 30.41 % | 2.73 | 58.7 % | 0.380 | 0.433 |
| type_prior | 3364 | 24.71 % | 18.80 % | 21.03 % | 18.95 % | 1.31 | 19.6 % | 0.084 | 0.283 |
| boosting | 3364 | 47.74 % | 18.80 % | 21.03 % | 27.53 % | 2.54 | 54.0 % | 0.216 | 0.240 |

## best trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v1dc_tree | 1131 | 31.45 % | 6.60 % | 8.37 % | 14.09 % | 4.76 | 44.8 % | 0.256 | 0.522 |
| v1d_tree | 1131 | 32.10 % | 6.60 % | 8.37 % | 13.71 % | 4.86 | 45.4 % | 0.293 | 0.521 |
| type_prior | 1131 | 10.06 % | 6.60 % | 8.37 % | 6.71 % | 1.52 | 5.4 % | 0.075 | 0.367 |
| boosting | 1131 | 27.29 % | 6.60 % | 8.37 % | 12.26 % | 4.13 | 38.9 % | 0.164 | 0.207 |

## middle trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v1dc_tree | 1123 | 51.74 % | 10.99 % | 13.35 % | 23.08 % | 4.71 | 54.9 % | 0.371 | 0.490 |
| v1d_tree | 1123 | 50.25 % | 10.99 % | 13.35 % | 23.01 % | 4.57 | 53.8 % | 0.381 | 0.491 |
| type_prior | 1123 | 16.37 % | 10.99 % | 13.35 % | 11.13 % | 1.49 | 5.8 % | 0.045 | 0.336 |
| boosting | 1123 | 45.22 % | 10.99 % | 13.35 % | 20.81 % | 4.12 | 47.8 % | 0.235 | 0.238 |

## worst trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v1dc_tree | 1110 | 70.30 % | 39.13 % | 41.69 % | 57.27 % | 1.80 | 71.6 % | 0.463 | 0.321 |
| v1d_tree | 1110 | 71.89 % | 39.13 % | 41.69 % | 54.93 % | 1.84 | 73.6 % | 0.461 | 0.286 |
| type_prior | 1110 | 48.08 % | 39.13 % | 41.69 % | 39.33 % | 1.23 | 44.2 % | 0.133 | 0.145 |
| boosting | 1110 | 71.11 % | 39.13 % | 41.69 % | 49.90 % | 1.82 | 71.5 % | 0.246 | 0.275 |

## Trajectory mutations (the actions GTM took): AUC of the score for beating the parent

| Scorer | Best parent | Crossover child | Together |
|---|---|---|---|
| v1dc_tree | 0.844 | 0.843 | 0.843 |
| v1d_tree | 0.835 | 0.814 | 0.829 |
| type_prior | 0.470 | 0.463 | 0.468 |
| boosting | 0.841 | 0.778 | 0.823 |

## Per validation log (v1dc_tree)

| Log | Dense trees | Top-1 | Random | Lift | Best trees: top-1 | random | lift | AUC trajectory |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 639 | 55.76 % | 16.55 % | 3.37 | 50.23 % | 8.06 % | 6.23 | 0.890 |
| BPIC15_2f | 267 | 56.18 % | 23.58 % | 2.38 | 43.73 % | 13.37 % | 3.27 | 0.722 |
| BPIC15_4f | 635 | 59.63 % | 18.79 % | 3.17 | 46.17 % | 7.94 % | 5.82 | 0.866 |
| BPIC15_5f | 458 | 53.06 % | 20.47 % | 2.59 | 43.23 % | 11.11 % | 3.89 | 0.800 |
| HospBilling | 591 | 48.90 % | 19.76 % | 2.47 | 10.15 % | 2.81 % | 3.62 | 0.877 |
| Receipt | 774 | 38.76 % | 17.29 % | 2.24 | 8.40 % | 2.05 % | 4.10 | 0.882 |

Calibration of v1dc_tree (dense actions): expected calibration error 0.268; mean predicted improve chance 0.451, observed 0.183. Type prior (improve share per type in the training data's dense trees): {'operator_swap': 0.1592, 'subtree_removal': 0.2561, 'leaf_addition': 0.2679, 'loop_addition': 0.2344}.

## Gate

- all trees: lift 2.71 (at least 2); beats type_prior yes, boosting yes, v1d_tree NO -> FAIL
- best trees: lift 4.76 (at least 2); beats type_prior yes, boosting yes, v1d_tree NO -> FAIL

(174 s)
