# GNN training data: how often a random mutation improves the tree

470 runs. A mutation improves the tree when objective(child) - objective(tree before) > 0.05 on L_f, and beats the parent when objective(child) - objective(the tournament's best parent) > 0.05. For a mutation of the best parent itself (crossover child: no) the two are the same; for a crossover child the parent is the tree it started from, so improving the crossover child is not yet progress. Only mutations with both objectives known are counted (0 were not labelled in time). The parent's objective was recorded for 0 of 1,886,084 mutations; for the others it is the best objective among the generation's mutated best parents. Pooled = over all mutations; mean of runs = the mean of each run's own rate (runs with at least 20 such mutations), so that every run counts once.

Left out: 2 stalled runs (more than 500 mutations per generation: the first population was one tree repeated, and no new population could be filled until the time limit): synthetic/syn_00_0165 seed 1000 (899,097 mutations in 2 generations), synthetic/syn_00_0206 seed 1000 (757,615 mutations in 2 generations).

| Logs | Mutation type | Crossover child | Mutations | Improves the tree (pooled / mean of runs) | Beats the parent (pooled / mean of runs) |
|---|---|---|---|---|---|
| all | all | no | 811,610 | 1.90 % / 2.06 % | 1.90 % / 2.06 % |
| all | all |  | 1,886,084 | 7.90 % / 8.12 % | 1.34 % / 1.50 % |
| all | all | yes | 1,074,474 | 12.43 % / 12.69 % | 0.92 % / 1.07 % |
| all | leaf_addition | no | 200,323 | 1.87 % / 1.89 % | 1.87 % / 1.89 % |
| all | leaf_addition | yes | 267,682 | 12.30 % / 12.26 % | 0.98 % / 1.00 % |
| all | loop_addition | no | 207,995 | 1.65 % / 1.70 % | 1.65 % / 1.70 % |
| all | loop_addition | yes | 266,871 | 20.28 % / 20.61 % | 0.81 % / 0.87 % |
| all | operator_swap | no | 200,282 | 2.84 % / 2.92 % | 2.84 % / 2.92 % |
| all | operator_swap | yes | 270,114 | 9.55 % / 9.70 % | 1.21 % / 1.24 % |
| all | subtree_removal | no | 203,010 | 1.26 % / 1.28 % | 1.26 % / 1.28 % |
| all | subtree_removal | yes | 269,807 | 7.68 % / 7.86 % | 0.69 % / 0.72 % |
| pdc | all | no | 257,487 | 1.97 % / 2.01 % | 1.97 % / 2.01 % |
| pdc | all |  | 597,173 | 8.01 % / 8.36 % | 1.35 % / 1.38 % |
| pdc | all | yes | 339,686 | 12.59 % / 13.17 % | 0.88 % / 0.90 % |
| pdc | leaf_addition | no | 63,517 | 1.78 % / 1.83 % | 1.78 % / 1.83 % |
| pdc | leaf_addition | yes | 84,307 | 12.47 % / 12.80 % | 0.87 % / 0.89 % |
| pdc | loop_addition | no | 66,166 | 1.79 % / 1.79 % | 1.79 % / 1.79 % |
| pdc | loop_addition | yes | 84,444 | 20.47 % / 21.69 % | 0.78 % / 0.80 % |
| pdc | operator_swap | no | 63,637 | 3.01 % / 3.08 % | 3.01 % / 3.08 % |
| pdc | operator_swap | yes | 85,446 | 9.56 % / 9.82 % | 1.20 % / 1.21 % |
| pdc | subtree_removal | no | 64,167 | 1.33 % / 1.35 % | 1.33 % / 1.35 % |
| pdc | subtree_removal | yes | 85,489 | 7.97 % / 8.46 % | 0.68 % / 0.69 % |
| real | all | no | 8,310 | 1.79 % / 8.47 % | 1.79 % / 8.47 % |
| real | all |  | 19,188 | 4.44 % / 12.74 % | 1.48 % / 8.09 % |
| real | all | yes | 10,878 | 6.45 % / 15.70 % | 1.24 % / 7.59 % |
| real | leaf_addition | no | 2,059 | 1.60 % / 1.65 % | 1.60 % / 1.65 % |
| real | leaf_addition | yes | 2,714 | 6.48 % / 6.86 % | 1.14 % / 0.81 % |
| real | loop_addition | no | 2,118 | 1.56 % / 1.69 % | 1.56 % / 1.69 % |
| real | loop_addition | yes | 2,754 | 9.04 % / 9.82 % | 1.09 % / 1.20 % |
| real | operator_swap | no | 2,029 | 3.30 % / 3.26 % | 3.30 % / 3.26 % |
| real | operator_swap | yes | 2,739 | 7.52 % / 7.80 % | 1.97 % / 2.08 % |
| real | subtree_removal | no | 2,104 | 0.76 % / 0.61 % | 0.76 % / 0.61 % |
| real | subtree_removal | yes | 2,671 | 2.66 % / 2.86 % | 0.75 % / 0.68 % |
| synthetic | all | no | 514,711 | 1.88 % / 1.93 % | 1.88 % / 1.93 % |
| synthetic | all |  | 1,197,392 | 8.01 % / 8.02 % | 1.34 % / 1.38 % |
| synthetic | all | yes | 682,681 | 12.64 % / 12.61 % | 0.93 % / 0.98 % |
| synthetic | leaf_addition | no | 126,930 | 1.92 % / 1.93 % | 1.92 % / 1.93 % |
| synthetic | leaf_addition | yes | 170,202 | 12.48 % / 12.27 % | 1.02 % / 1.05 % |
| synthetic | loop_addition | no | 131,801 | 1.58 % / 1.64 % | 1.58 % / 1.64 % |
| synthetic | loop_addition | yes | 169,280 | 20.86 % / 20.79 % | 0.80 % / 0.87 % |
| synthetic | operator_swap | no | 126,840 | 2.79 % / 2.88 % | 2.79 % / 2.88 % |
| synthetic | operator_swap | yes | 171,703 | 9.62 % / 9.73 % | 1.19 % / 1.24 % |
| synthetic | subtree_removal | no | 129,140 | 1.25 % / 1.27 % | 1.25 % / 1.27 % |
| synthetic | subtree_removal | yes | 171,496 | 7.71 % / 7.77 % | 0.69 % / 0.73 % |
| tuning | all | no | 31,102 | 1.74 % / 1.82 % | 1.74 % / 1.82 % |
| tuning | all |  | 72,331 | 6.00 % / 6.02 % | 1.35 % / 1.38 % |
| tuning | all | yes | 41,229 | 9.21 % / 9.20 % | 1.05 % / 1.04 % |
| tuning | leaf_addition | no | 7,817 | 1.85 % / 1.86 % | 1.85 % / 1.86 % |
| tuning | leaf_addition | yes | 10,459 | 9.58 % / 9.47 % | 1.09 % / 1.10 % |
| tuning | loop_addition | no | 7,910 | 1.78 % / 2.05 % | 1.78 % / 2.05 % |
| tuning | loop_addition | yes | 10,393 | 12.19 % / 12.36 % | 1.11 % / 1.19 % |
| tuning | operator_swap | no | 7,776 | 2.24 % / 2.32 % | 2.24 % / 2.32 % |
| tuning | operator_swap | yes | 10,226 | 8.79 % / 8.80 % | 1.33 % / 1.22 % |
| tuning | subtree_removal | no | 7,599 | 1.08 % / 1.01 % | 1.08 % / 1.01 % |
| tuning | subtree_removal | yes | 10,151 | 6.21 % / 5.97 % | 0.65 % / 0.62 % |

Where the crossover children start (before their mutation), against their best parent:

| Logs | Crossover children | Worse than the parent | Within 0.05 | Better than the parent | Median difference |
|---|---|---|---|---|---|
| all | 1,074,474 | 61.8 % | 37.6 % | 0.5 % | -0.64 |
| pdc | 339,686 | 62.0 % | 37.5 % | 0.5 % | -0.86 |
| real | 10,878 | 40.0 % | 59.5 % | 0.5 % | -0.00 |
| synthetic | 682,681 | 62.5 % | 36.9 % | 0.6 % | -0.68 |
| tuning | 41,229 | 55.2 % | 44.1 % | 0.7 % | -0.11 |

Densely labelled trees: every allowed action tried (gain = mean over its repeats) on the best, the middle and the worst tree of a population. Share of improving actions = the chance that a uniformly random action improves the tree; trees with an improving action = what a perfect chooser could reach.

| Logs | Tree | Trees | Actions per tree (mean) | Share of improving actions (mean) | Trees with an improving action | Best action's gain (median) |
|---|---|---|---|---|---|---|
| all | all | 16,820 | 101 | 20.22 % | 77.1 % | +1.417 |
| all | best | 5,612 | 109 | 2.73 % | 36.2 % | +0.001 |
| all | middle | 5,607 | 109 | 9.30 % | 95.5 % | +1.069 |
| all | worst | 5,601 | 86 | 48.68 % | 99.7 % | +11.514 |
| pdc | best | 1,809 | 124 | 2.71 % | 40.6 % | +0.008 |
| pdc | middle | 1,809 | 124 | 8.78 % | 95.5 % | +1.060 |
| pdc | worst | 1,805 | 95 | 46.97 % | 99.8 % | +10.618 |
| real | best | 51 | 90 | 3.77 % | 39.2 % | +0.000 |
| real | middle | 49 | 75 | 5.45 % | 89.8 % | +0.239 |
| real | worst | 47 | 73 | 33.35 % | 100.0 % | +12.628 |
| synthetic | best | 3,548 | 102 | 2.73 % | 33.9 % | +0.000 |
| synthetic | middle | 3,545 | 102 | 9.67 % | 95.7 % | +1.093 |
| synthetic | worst | 3,545 | 82 | 50.15 % | 99.7 % | +11.782 |
| tuning | best | 204 | 101 | 2.65 % | 35.3 % | +0.000 |
| tuning | middle | 204 | 103 | 8.50 % | 94.6 % | +1.053 |
| tuning | worst | 204 | 88 | 41.75 % | 99.0 % | +13.457 |
