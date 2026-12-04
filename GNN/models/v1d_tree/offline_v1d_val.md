# Offline evaluation of v1d_tree

Validation logs: BPIC15_1f, BPIC15_2f, BPIC15_4f, BPIC15_5f, HospBilling, Receipt (48 runs). Training data: v1d (470 runs). An action's improve chance = the share of its tries that improved the tree by more than 0.05. Top-1 = the improve chance of the top-scored action; random = of a uniformly random action; GTM = of GTM's random choice (a random type, then a random action); sampled = of an action drawn as the GNN chooser will (tau 1.0, eps 0.2); lift = top-1 / random. Found = of the trees with an improving action, the share where the top-scored action improves.

## all densely labelled trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v1d_tree | 3364 | 56.13 % | 19.48 % | 22.03 % | 32.27 % | 2.88 | 63.6 % | 0.414 | 0.449 |
| v1_tree | 3364 | 51.60 % | 19.48 % | 22.03 % | 30.37 % | 2.65 | 56.3 % | 0.266 | 0.408 |
| type_prior | 3364 | 32.55 % | 19.48 % | 22.03 % | 19.68 % | 1.67 | 25.5 % | 0.169 | 0.285 |
| boosting | 3364 | 51.15 % | 19.48 % | 22.03 % | 28.73 % | 2.63 | 56.9 % | 0.239 | 0.249 |

## best trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v1d_tree | 1131 | 37.55 % | 7.12 % | 9.14 % | 15.25 % | 5.27 | 51.1 % | 0.330 | 0.534 |
| v1_tree | 1131 | 24.55 % | 7.12 % | 9.14 % | 8.96 % | 3.45 | 31.5 % | 0.113 | 0.452 |
| type_prior | 1131 | 18.71 % | 7.12 % | 9.14 % | 7.28 % | 2.63 | 11.4 % | 0.107 | 0.362 |
| boosting | 1131 | 32.12 % | 7.12 % | 9.14 % | 13.46 % | 4.51 | 43.3 % | 0.204 | 0.219 |

## middle trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v1d_tree | 1123 | 56.43 % | 11.79 % | 14.54 % | 25.23 % | 4.79 | 59.9 % | 0.416 | 0.506 |
| v1_tree | 1123 | 50.67 % | 11.79 % | 14.54 % | 18.66 % | 4.30 | 51.6 % | 0.237 | 0.451 |
| type_prior | 1123 | 26.38 % | 11.79 % | 14.54 % | 12.00 % | 2.24 | 11.6 % | 0.106 | 0.335 |
| boosting | 1123 | 48.44 % | 11.79 % | 14.54 % | 22.02 % | 4.11 | 50.5 % | 0.256 | 0.245 |

## worst trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v1d_tree | 1110 | 74.77 % | 39.84 % | 42.74 % | 56.73 % | 1.88 | 77.3 % | 0.487 | 0.304 |
| v1_tree | 1110 | 80.09 % | 39.84 % | 42.74 % | 64.03 % | 2.01 | 80.6 % | 0.431 | 0.319 |
| type_prior | 1110 | 52.89 % | 39.84 % | 42.74 % | 40.09 % | 1.33 | 50.5 % | 0.286 | 0.155 |
| boosting | 1110 | 73.29 % | 39.84 % | 42.74 % | 51.08 % | 1.84 | 74.1 % | 0.254 | 0.283 |

## Trajectory mutations (the actions GTM took): AUC of the score for beating the parent

| Scorer | Best parent | Crossover child | Together |
|---|---|---|---|
| v1d_tree | 0.841 | 0.804 | 0.825 |
| v1_tree | 0.852 | 0.794 | 0.830 |
| type_prior | 0.470 | 0.474 | 0.470 |
| boosting | 0.847 | 0.767 | 0.823 |

## Per validation log (v1d_tree)

| Log | Dense trees | Top-1 | Random | Lift | Best trees: top-1 | random | lift | AUC trajectory |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 639 | 61.71 % | 16.95 % | 3.64 | 56.90 % | 8.48 % | 6.71 | 0.847 |
| BPIC15_2f | 267 | 48.94 % | 23.95 % | 2.04 | 32.97 % | 13.74 % | 2.40 | 0.707 |
| BPIC15_4f | 635 | 67.40 % | 19.05 % | 3.54 | 57.90 % | 8.15 % | 7.11 | 0.829 |
| BPIC15_5f | 458 | 60.55 % | 20.83 % | 2.91 | 56.34 % | 11.38 % | 4.95 | 0.786 |
| HospBilling | 591 | 54.48 % | 21.13 % | 2.58 | 15.06 % | 3.83 % | 3.93 | 0.868 |
| Receipt | 774 | 43.41 % | 18.31 % | 2.37 | 12.14 % | 2.73 % | 4.45 | 0.854 |

Calibration of v1d_tree (dense actions): expected calibration error 0.238; mean predicted improve chance 0.426, observed 0.188. Type prior (improve share per type in the training data's dense trees): {'operator_swap': 0.166, 'subtree_removal': 0.2885, 'leaf_addition': 0.2841, 'loop_addition': 0.2371}.

## Gate

- all trees: lift 2.88 (at least 2); beats type_prior yes, boosting yes, v1_tree yes -> PASS
- best trees: lift 5.27 (at least 2); beats type_prior yes, boosting yes, v1_tree yes -> PASS

(165 s)
