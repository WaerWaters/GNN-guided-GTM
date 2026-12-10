# Offline evaluation of v3b_tree

Validation logs: BPIC15_1f, BPIC15_2f, BPIC15_4f, BPIC15_5f, HospBilling, Receipt (24 runs). Training data: v1e, v3bl (794 runs). An action's improve chance = the share of its tries that improved the tree by more than 0.05. Top-1 = the improve chance of the top-scored action; random = of a uniformly random action; GTM = of GTM's random choice (a random type, then a random action); sampled = of an action drawn as the GNN chooser will (tau 1.0, eps 0.2); lift = top-1 / random. Found = of the trees with an improving action, the share where the top-scored action improves.

## all densely labelled trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v3b_tree | 115 | 10.87 % | 3.70 % | 4.84 % | 4.97 % | 2.94 | 20.0 % | 0.183 | 0.515 |
| v1d_tree | 115 | 7.65 % | 3.70 % | 4.84 % | 4.47 % | 2.07 | 13.8 % | 0.123 | 0.426 |
| type_prior | 115 | 5.72 % | 3.70 % | 4.84 % | 3.72 % | 1.55 | 1.5 % | 0.050 | 0.367 |
| boosting | 115 | 14.03 % | 3.70 % | 4.84 % | 5.75 % | 3.79 | 24.6 % | 0.096 | 0.184 |

## best trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|
| v3b_tree | 115 | 10.87 % | 3.70 % | 4.84 % | 4.97 % | 2.94 | 20.0 % | 0.183 | 0.515 |
| v1d_tree | 115 | 7.65 % | 3.70 % | 4.84 % | 4.47 % | 2.07 | 13.8 % | 0.123 | 0.426 |
| type_prior | 115 | 5.72 % | 3.70 % | 4.84 % | 3.72 % | 1.55 | 1.5 % | 0.050 | 0.367 |
| boosting | 115 | 14.03 % | 3.70 % | 4.84 % | 5.75 % | 3.79 | 24.6 % | 0.096 | 0.184 |

## middle trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|

## worst trees

| Scorer | Trees | Top-1 | Random | GTM | Sampled | Lift | Found | NDCG@5 | Spearman |
|---|---|---|---|---|---|---|---|---|---|

## Trajectory mutations (the actions GTM took): AUC of the score for beating the parent

| Scorer | Best parent | Crossover child | Together |
|---|---|---|---|
| v3b_tree | nan | nan | nan |
| v1d_tree | nan | nan | nan |
| type_prior | nan | nan | nan |
| boosting | nan | nan | nan |

## Per validation log (v3b_tree)

| Log | Dense trees | Top-1 | Random | Lift | Best trees: top-1 | random | lift | AUC trajectory |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 17 | 7.65 % | 3.02 % | 2.53 | 7.65 % | 3.02 % | 2.53 | nan |
| BPIC15_2f | 17 | 28.24 % | 3.67 % | 7.70 | 28.24 % | 3.67 % | 7.70 | nan |
| BPIC15_4f | 19 | 15.79 % | 3.24 % | 4.88 | 15.79 % | 3.24 % | 4.88 | nan |
| BPIC15_5f | 18 | 5.19 % | 3.08 % | 1.68 | 5.19 % | 3.08 % | 1.68 | nan |
| HospBilling | 21 | 3.81 % | 5.65 % | 0.67 | 3.81 % | 5.65 % | 0.67 | nan |
| Receipt | 23 | 7.25 % | 3.33 % | 2.18 | 7.25 % | 3.33 % | 2.18 | nan |

Calibration of v3b_tree (dense actions): expected calibration error 0.173; mean predicted improve chance 0.209, observed 0.036. Type prior (improve share per type in the training data's dense trees): {'operator_swap': 0.1082, 'subtree_removal': 0.1615, 'leaf_addition': 0.1811, 'loop_addition': 0.1525}.

## Gate

- all trees: lift 2.94 (at least 2); beats type_prior yes, boosting NO, v1d_tree yes -> FAIL
- best trees: lift 2.94 (at least 2); beats type_prior yes, boosting NO, v1d_tree yes -> FAIL

(21 s)
