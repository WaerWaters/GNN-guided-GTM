# Offline evaluation of v3d_tree

Validation logs: BPIC15_1f, BPIC15_2f, BPIC15_4f, BPIC15_5f, HospBilling, Receipt (24 runs). Training data: v3dl (324 runs). An action's improve chance = the share of its tries that improved the tree by more than 0.05. Top-1 = the improve chance of the top-scored action; random = of a uniformly random action; GTM = of GTM's random choice (a random type, then a random action); sampled = of an action drawn as the GNN chooser will (tau 1.0, eps 0.2); lift = top-1 / random. Found = of the trees with an improving action, the share where the top-scored action improves.

## all densely labelled trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v3d_tree | 336 | 6.43 % | 2.07 % | 2.69 % | 2.74 % | 3.11 | 21.9 % | 0.198 | 0.449 |
| v1d_tree | 336 | 4.42 % | 2.07 % | 2.69 % | 2.59 % | 2.14 | 14.3 % | 0.141 | 0.442 |
| type_prior | 336 | 4.75 % | 2.07 % | 2.69 % | 2.08 % | 2.29 | 9.5 % | 0.113 | 0.351 |
| boosting | 336 | 8.22 % | 2.07 % | 2.69 % | 3.18 % | 3.97 | 25.7 % | 0.186 | 0.268 |

## best trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v3d_tree | 336 | 6.43 % | 2.07 % | 2.69 % | 2.74 % | 3.11 | 21.9 % | 0.198 | 0.449 |
| v1d_tree | 336 | 4.42 % | 2.07 % | 2.69 % | 2.59 % | 2.14 | 14.3 % | 0.141 | 0.442 |
| type_prior | 336 | 4.75 % | 2.07 % | 2.69 % | 2.08 % | 2.29 | 9.5 % | 0.113 | 0.351 |
| boosting | 336 | 8.22 % | 2.07 % | 2.69 % | 3.18 % | 3.97 | 25.7 % | 0.186 | 0.268 |

## middle trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|

## worst trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|

## Trajectory mutations (the actions GTM took): AUC of the score for beating the parent

| Scorer | Best parent | Crossover child | Together |
|---|---|---|---|
| v3d_tree | nan | nan | nan |
| v1d_tree | nan | nan | nan |
| type_prior | nan | nan | nan |
| boosting | nan | nan | nan |

## Per validation log (v3d_tree)

| Log | Dense trees | Top-1 | Random | Lift | Best trees: top-1 | random | lift | AUC trajectory |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 48 | 15.21 % | 2.36 % | 6.43 | 15.21 % | 2.36 % | 6.43 | nan |
| BPIC15_2f | 54 | 6.30 % | 2.07 % | 3.04 | 6.30 % | 2.07 % | 3.04 | nan |
| BPIC15_4f | 54 | 1.67 % | 1.65 % | 1.01 | 1.67 % | 1.65 % | 1.01 | nan |
| BPIC15_5f | 51 | 7.84 % | 0.71 % | 11.06 | 7.84 % | 0.71 % | 11.06 | nan |
| HospBilling | 72 | 8.33 % | 4.20 % | 1.98 | 8.33 % | 4.20 % | 1.98 | nan |
| Receipt | 57 | 0.00 % | 0.75 % | 0.00 | 0.00 % | 0.75 % | 0.00 | nan |

Calibration of v3d_tree (dense actions): expected calibration error 0.041; mean predicted improve chance 0.060, observed 0.019. Type prior (improve share per type in the training data's dense trees): {'operator_swap': 0.0173, 'subtree_removal': 0.0405, 'leaf_addition': 0.037, 'loop_addition': 0.0248}.

## Gate

- all trees: lift 3.11 (at least 2); beats type_prior yes, boosting NO, v1d_tree yes -> FAIL
- best trees: lift 3.11 (at least 2); beats type_prior yes, boosting NO, v1d_tree yes -> FAIL

(7 s)
