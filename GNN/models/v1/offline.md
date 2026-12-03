# Offline evaluation of v1

Validation logs: BPIC15_1f, BPIC15_2f, BPIC15_4f, BPIC15_5f, HospBilling, Receipt (48 runs). Training data: v1 (470 runs). An action's improve chance = the share of its tries that improved the tree by more than 0.05. Top-1 = the improve chance of the top-scored action; random = of a uniformly random action; GTM = of GTM's random choice (a random type, then a random action); sampled = of an action drawn as the GNN chooser will (tau 1.0, eps 0.2); lift = top-1 / random. Found = of the trees with an improving action, the share where the top-scored action improves.

## all densely labelled trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v1 | 3850 | 52.14 % | 14.08 % | 14.23 % | 26.25 % | 3.70 | 60.8 % | 0.439 | 0.564 |
| v1_tree | 3850 | 50.87 % | 14.08 % | 14.23 % | 26.46 % | 3.61 | 59.6 % | 0.423 | 0.568 |
| type_prior | 3850 | 13.53 % | 14.08 % | 14.23 % | 14.07 % | 0.96 | 7.2 % | 0.043 | 0.309 |
| boosting | 3850 | 46.93 % | 14.08 % | 14.23 % | 22.20 % | 3.33 | 54.5 % | 0.244 | 0.140 |

## best trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v1 | 1289 | 24.44 % | 3.44 % | 3.18 % | 6.51 % | 7.10 | 40.7 % | 0.280 | 0.673 |
| v1_tree | 1289 | 23.20 % | 3.44 % | 3.18 % | 5.77 % | 6.74 | 38.3 % | 0.254 | 0.682 |
| type_prior | 1289 | 2.32 % | 3.44 % | 3.18 % | 3.43 % | 0.68 | 0.1 % | 0.004 | 0.378 |
| boosting | 1289 | 20.09 % | 3.44 % | 3.18 % | 7.07 % | 5.84 | 33.2 % | 0.200 | 0.049 |

## middle trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v1 | 1284 | 54.23 % | 6.75 % | 6.40 % | 13.97 % | 8.04 | 55.6 % | 0.438 | 0.654 |
| v1_tree | 1284 | 51.74 % | 6.75 % | 6.40 % | 13.59 % | 7.67 | 53.4 % | 0.422 | 0.664 |
| type_prior | 1284 | 5.18 % | 6.75 % | 6.40 % | 6.73 % | 0.77 | 0.6 % | 0.005 | 0.366 |
| boosting | 1284 | 43.83 % | 6.75 % | 6.40 % | 15.67 % | 6.50 | 44.6 % | 0.290 | 0.110 |

## worst trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v1 | 1277 | 78.00 % | 32.20 % | 33.27 % | 58.54 % | 2.42 | 78.2 % | 0.564 | 0.364 |
| v1_tree | 1277 | 77.94 % | 32.20 % | 33.27 % | 60.29 % | 2.42 | 78.5 % | 0.553 | 0.356 |
| type_prior | 1277 | 33.24 % | 32.20 % | 33.27 % | 32.21 % | 1.03 | 17.9 % | 0.111 | 0.184 |
| boosting | 1277 | 77.13 % | 32.20 % | 33.27 % | 44.04 % | 2.40 | 77.2 % | 0.232 | 0.263 |

## Trajectory mutations (the actions GTM took): AUC of the score for beating the parent

| Scorer | Best parent | Crossover child | Together |
|---|---|---|---|
| v1 | 0.835 | 0.821 | 0.833 |
| v1_tree | 0.851 | 0.827 | 0.847 |
| type_prior | 0.514 | 0.546 | 0.519 |
| boosting | 0.827 | 0.752 | 0.808 |

## Per validation log (v1)

| Log | Dense trees | Top-1 | Random | Lift | Best trees: top-1 | random | lift | AUC trajectory |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 702 | 56.22 % | 12.33 % | 4.56 | 29.50 % | 3.30 % | 8.95 | 0.826 |
| BPIC15_2f | 356 | 56.55 % | 15.93 % | 3.55 | 33.06 % | 7.45 % | 4.44 | 0.786 |
| BPIC15_4f | 732 | 51.14 % | 12.13 % | 4.21 | 25.44 % | 4.04 % | 6.30 | 0.837 |
| BPIC15_5f | 593 | 61.72 % | 12.79 % | 4.83 | 49.00 % | 4.57 % | 10.72 | 0.785 |
| HospBilling | 693 | 47.67 % | 18.26 % | 2.61 | 7.65 % | 1.78 % | 4.30 | 0.881 |
| Receipt | 774 | 44.01 % | 13.91 % | 3.16 | 10.85 % | 1.75 % | 6.22 | 0.809 |

Calibration of v1 (dense actions): expected calibration error 0.185; mean predicted improve chance 0.312, observed 0.128. Type prior (improve share per type in the training data's dense trees): {'operator_swap': 0.1656000018119812, 'subtree_removal': 0.13910000026226044, 'leaf_addition': 0.1746000051498413, 'loop_addition': 0.23720000684261322}.

## Gate

- all trees: lift 3.70 (at least 2); beats type_prior yes, boosting yes, v1_tree yes -> PASS
- best trees: lift 7.10 (at least 2); beats type_prior yes, boosting yes, v1_tree yes -> PASS

(224 s)
