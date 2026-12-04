# GNN training data: how often a random mutation improves the tree

48 runs. A mutation improves the tree when objective(child) - objective(tree before) > 0.05 on L_f, and beats the parent when objective(child) - objective(the tournament's best parent) > 0.05. For a mutation of the best parent itself (crossover child: no) the two are the same; for a crossover child the parent is the tree it started from, so improving the crossover child is not yet progress. Only mutations with both objectives known are counted (0 were not labelled in time). The parent's objective was recorded for 158,652 of 158,652 mutations; for the others it is the best objective among the generation's mutated best parents. Pooled = over all mutations; mean of runs = the mean of each run's own rate (runs with at least 20 such mutations), so that every run counts once.

| Logs | Mutation type | Crossover child | Mutations | Improves the tree (pooled / mean of runs) | Beats the parent (pooled / mean of runs) |
|---|---|---|---|---|---|
| all | all | no | 68,820 | 3.78 % / 4.16 % | 3.78 % / 4.16 % |
| all | all |  | 158,652 | 13.88 % / 14.21 % | 3.02 % / 3.32 % |
| all | all | yes | 89,832 | 21.61 % / 21.91 % | 2.44 % / 2.69 % |
| all | leaf_addition | no | 11,476 | 2.87 % / 2.69 % | 2.87 % / 2.69 % |
| all | leaf_addition | yes | 13,173 | 16.63 % / 14.82 % | 1.68 % / 1.70 % |
| all | loop_addition | no | 21,848 | 1.31 % / 1.82 % | 1.31 % / 1.82 % |
| all | loop_addition | yes | 15,672 | 22.13 % / 19.94 % | 0.89 % / 0.99 % |
| all | operator_swap | no | 29,027 | 5.99 % / 7.63 % | 5.99 % / 7.63 % |
| all | operator_swap | yes | 39,363 | 27.84 % / 31.34 % | 3.89 % / 5.18 % |
| all | subtree_removal | no | 6,469 | 3.83 % / 4.67 % | 3.83 % / 4.67 % |
| all | subtree_removal | yes | 21,624 | 12.93 % / 12.56 % | 1.38 % / 1.66 % |
| validation | all | no | 68,820 | 3.78 % / 4.16 % | 3.78 % / 4.16 % |
| validation | all |  | 158,652 | 13.88 % / 14.21 % | 3.02 % / 3.32 % |
| validation | all | yes | 89,832 | 21.61 % / 21.91 % | 2.44 % / 2.69 % |
| validation | leaf_addition | no | 11,476 | 2.87 % / 2.69 % | 2.87 % / 2.69 % |
| validation | leaf_addition | yes | 13,173 | 16.63 % / 14.82 % | 1.68 % / 1.70 % |
| validation | loop_addition | no | 21,848 | 1.31 % / 1.82 % | 1.31 % / 1.82 % |
| validation | loop_addition | yes | 15,672 | 22.13 % / 19.94 % | 0.89 % / 0.99 % |
| validation | operator_swap | no | 29,027 | 5.99 % / 7.63 % | 5.99 % / 7.63 % |
| validation | operator_swap | yes | 39,363 | 27.84 % / 31.34 % | 3.89 % / 5.18 % |
| validation | subtree_removal | no | 6,469 | 3.83 % / 4.67 % | 3.83 % / 4.67 % |
| validation | subtree_removal | yes | 21,624 | 12.93 % / 12.56 % | 1.38 % / 1.66 % |

Where the crossover children start (before their mutation), against their best parent:

| Logs | Crossover children | Worse than the parent | Within 0.05 | Better than the parent | Median difference |
|---|---|---|---|---|---|
| all | 89,832 | 60.5 % | 38.8 % | 0.7 % | -0.45 |
| validation | 89,832 | 60.5 % | 38.8 % | 0.7 % | -0.45 |

Densely labelled trees: every allowed action tried (gain = mean over its repeats) on the best, the middle and the worst tree of a population. Share of improving actions = the chance that a uniformly random action improves the tree; trees with an improving action = what a perfect chooser could reach.

| Logs | Tree | Trees | Actions per tree (mean) | Share of improving actions (mean) | Trees with an improving action | Best action's gain (median) |
|---|---|---|---|---|---|---|
| all | all | 3,080 | 190 | 13.53 % | 77.0 % | +0.465 |
| all | best | 1,031 | 202 | 1.80 % | 36.5 % | +0.008 |
| all | middle | 1,026 | 202 | 4.08 % | 94.8 % | +0.282 |
| all | worst | 1,023 | 167 | 34.83 % | 100.0 % | +10.254 |
| validation | best | 1,031 | 202 | 1.80 % | 36.5 % | +0.008 |
| validation | middle | 1,026 | 202 | 4.08 % | 94.8 % | +0.282 |
| validation | worst | 1,023 | 167 | 34.83 % | 100.0 % | +10.254 |
