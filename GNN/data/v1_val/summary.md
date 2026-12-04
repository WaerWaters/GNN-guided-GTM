# GNN training data: how often a random mutation improves the tree

48 runs. A mutation improves the tree when objective(child) - objective(tree before) > 0.05 on L_f, and beats the parent when objective(child) - objective(the tournament's best parent) > 0.05. For a mutation of the best parent itself (crossover child: no) the two are the same; for a crossover child the parent is the tree it started from, so improving the crossover child is not yet progress. Only mutations with both objectives known are counted (0 were not labelled in time). The parent's objective was recorded for 206,919 of 206,919 mutations; for the others it is the best objective among the generation's mutated best parents. Pooled = over all mutations; mean of runs = the mean of each run's own rate (runs with at least 20 such mutations), so that every run counts once.

| Logs | Mutation type | Crossover child | Mutations | Improves the tree (pooled / mean of runs) | Beats the parent (pooled / mean of runs) |
|---|---|---|---|---|---|
| all | all | no | 89,450 | 2.66 % / 3.02 % | 2.66 % / 3.02 % |
| all | all |  | 206,919 | 6.19 % / 6.49 % | 1.90 % / 2.15 % |
| all | all | yes | 117,469 | 8.88 % / 9.13 % | 1.32 % / 1.50 % |
| all | leaf_addition | no | 22,444 | 2.91 % / 3.08 % | 2.91 % / 3.08 % |
| all | leaf_addition | yes | 29,529 | 10.28 % / 10.26 % | 1.40 % / 1.49 % |
| all | loop_addition | no | 22,268 | 2.74 % / 3.82 % | 2.74 % / 3.82 % |
| all | loop_addition | yes | 29,573 | 11.13 % / 11.92 % | 1.28 % / 1.68 % |
| all | operator_swap | no | 22,235 | 3.13 % / 3.28 % | 3.13 % / 3.28 % |
| all | operator_swap | yes | 29,134 | 7.61 % / 7.83 % | 1.62 % / 1.74 % |
| all | subtree_removal | no | 22,503 | 1.85 % / 1.93 % | 1.85 % / 1.93 % |
| all | subtree_removal | yes | 29,233 | 6.44 % / 6.44 % | 1.00 % / 1.08 % |
| validation | all | no | 89,450 | 2.66 % / 3.02 % | 2.66 % / 3.02 % |
| validation | all |  | 206,919 | 6.19 % / 6.49 % | 1.90 % / 2.15 % |
| validation | all | yes | 117,469 | 8.88 % / 9.13 % | 1.32 % / 1.50 % |
| validation | leaf_addition | no | 22,444 | 2.91 % / 3.08 % | 2.91 % / 3.08 % |
| validation | leaf_addition | yes | 29,529 | 10.28 % / 10.26 % | 1.40 % / 1.49 % |
| validation | loop_addition | no | 22,268 | 2.74 % / 3.82 % | 2.74 % / 3.82 % |
| validation | loop_addition | yes | 29,573 | 11.13 % / 11.92 % | 1.28 % / 1.68 % |
| validation | operator_swap | no | 22,235 | 3.13 % / 3.28 % | 3.13 % / 3.28 % |
| validation | operator_swap | yes | 29,134 | 7.61 % / 7.83 % | 1.62 % / 1.74 % |
| validation | subtree_removal | no | 22,503 | 1.85 % / 1.93 % | 1.85 % / 1.93 % |
| validation | subtree_removal | yes | 29,233 | 6.44 % / 6.44 % | 1.00 % / 1.08 % |

Where the crossover children start (before their mutation), against their best parent:

| Logs | Crossover children | Worse than the parent | Within 0.05 | Better than the parent | Median difference |
|---|---|---|---|---|---|
| all | 117,469 | 57.5 % | 41.8 % | 0.8 % | -0.20 |
| validation | 117,469 | 57.5 % | 41.8 % | 0.8 % | -0.20 |

Densely labelled trees: every allowed action tried (gain = mean over its repeats) on the best, the middle and the worst tree of a population. Share of improving actions = the chance that a uniformly random action improves the tree; trees with an improving action = what a perfect chooser could reach.

| Logs | Tree | Trees | Actions per tree (mean) | Share of improving actions (mean) | Trees with an improving action | Best action's gain (median) |
|---|---|---|---|---|---|---|
| all | all | 3,364 | 197 | 14.84 % | 86.4 % | +0.957 |
| all | best | 1,131 | 206 | 2.83 % | 62.6 % | +0.128 |
| all | middle | 1,123 | 207 | 6.09 % | 96.8 % | +0.579 |
| all | worst | 1,110 | 178 | 35.93 % | 100.0 % | +9.314 |
| validation | best | 1,131 | 206 | 2.83 % | 62.6 % | +0.128 |
| validation | middle | 1,123 | 207 | 6.09 % | 96.8 % | +0.579 |
| validation | worst | 1,110 | 178 | 35.93 % | 100.0 % | +9.314 |
