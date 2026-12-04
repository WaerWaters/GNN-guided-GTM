# GNN training data: how often a random mutation improves the tree

498 runs. A mutation improves the tree when objective(child) - objective(tree before) > 0.05 on L_f, and beats the parent when objective(child) - objective(the tournament's best parent) > 0.05. For a mutation of the best parent itself (crossover child: no) the two are the same; for a crossover child the parent is the tree it started from, so improving the crossover child is not yet progress. Only mutations with both objectives known are counted (0 were not labelled in time). The parent's objective was recorded for 1,509,589 of 1,509,589 mutations; for the others it is the best objective among the generation's mutated best parents. Pooled = over all mutations; mean of runs = the mean of each run's own rate (runs with at least 20 such mutations), so that every run counts once.

Left out: 2 stalled runs (more than 500 mutations per generation: the first population was one tree repeated, and no new population could be filled until the time limit): synthetic/syn_00_0165 seed 3000 (705,788 mutations in 2 generations), synthetic/syn_00_0206 seed 3000 (709,563 mutations in 2 generations).

| Logs | Mutation type | Crossover child | Mutations | Improves the tree (pooled / mean of runs) | Beats the parent (pooled / mean of runs) |
|---|---|---|---|---|---|
| all | all | no | 650,235 | 2.63 % / 3.05 % | 2.63 % / 3.05 % |
| all | all |  | 1,509,589 | 13.13 % / 13.85 % | 2.00 % / 2.39 % |
| all | all | yes | 859,354 | 21.08 % / 22.02 % | 1.53 % / 1.89 % |
| all | leaf_addition | no | 90,057 | 1.84 % / 1.94 % | 1.84 % / 1.94 % |
| all | leaf_addition | yes | 91,077 | 10.99 % / 11.48 % | 0.97 % / 0.98 % |
| all | loop_addition | no | 195,656 | 1.22 % / 1.32 % | 1.22 % / 1.32 % |
| all | loop_addition | yes | 189,135 | 33.11 % / 34.17 % | 0.68 % / 0.71 % |
| all | operator_swap | no | 300,846 | 4.02 % / 4.81 % | 4.02 % / 4.81 % |
| all | operator_swap | yes | 385,505 | 21.62 % / 22.92 % | 2.44 % / 3.21 % |
| all | subtree_removal | no | 63,676 | 1.54 % / 1.71 % | 1.54 % / 1.71 % |
| all | subtree_removal | yes | 193,637 | 13.01 % / 13.23 % | 0.81 % / 0.96 % |
| pdc | all | no | 187,419 | 2.68 % / 2.69 % | 2.68 % / 2.69 % |
| pdc | all |  | 435,593 | 14.49 % / 14.98 % | 2.02 % / 2.04 % |
| pdc | all | yes | 248,174 | 23.40 % / 24.26 % | 1.52 % / 1.55 % |
| pdc | leaf_addition | no | 26,787 | 1.72 % / 1.69 % | 1.72 % / 1.69 % |
| pdc | leaf_addition | yes | 25,595 | 12.17 % / 12.54 % | 1.04 % / 1.00 % |
| pdc | loop_addition | no | 57,822 | 1.27 % / 1.27 % | 1.27 % / 1.27 % |
| pdc | loop_addition | yes | 56,401 | 39.26 % / 40.19 % | 0.64 % / 0.63 % |
| pdc | operator_swap | no | 83,831 | 4.22 % / 4.41 % | 4.22 % / 4.41 % |
| pdc | operator_swap | yes | 111,675 | 23.20 % / 23.68 % | 2.41 % / 2.70 % |
| pdc | subtree_removal | no | 18,979 | 1.52 % / 1.69 % | 1.52 % / 1.69 % |
| pdc | subtree_removal | yes | 54,503 | 12.68 % / 12.46 % | 0.86 % / 0.91 % |
| real | all | no | 14,992 | 3.57 % / 12.78 % | 3.57 % / 12.78 % |
| real | all |  | 34,609 | 9.20 % / 23.23 % | 3.04 % / 11.76 % |
| real | all | yes | 19,617 | 13.50 % / 31.23 % | 2.64 % / 10.94 % |
| real | leaf_addition | no | 1,692 | 1.83 % / 5.38 % | 1.83 % / 5.38 % |
| real | leaf_addition | yes | 1,260 | 4.92 % / 2.09 % | 2.30 % / 0.57 % |
| real | loop_addition | no | 3,175 | 2.83 % / 4.10 % | 2.83 % / 4.10 % |
| real | loop_addition | yes | 5,011 | 15.09 % / 15.54 % | 1.16 % / 1.02 % |
| real | operator_swap | no | 8,360 | 4.40 % / 15.55 % | 4.40 % / 15.55 % |
| real | operator_swap | yes | 11,031 | 13.87 % / 35.80 % | 3.48 % / 14.93 % |
| real | subtree_removal | no | 1,765 | 2.61 % / 4.26 % | 2.61 % / 4.26 % |
| real | subtree_removal | yes | 2,315 | 13.00 % / 22.61 % | 1.99 % / 3.69 % |
| synthetic | all | no | 392,200 | 2.57 % / 2.72 % | 2.57 % / 2.72 % |
| synthetic | all |  | 911,561 | 13.00 % / 13.26 % | 1.95 % / 2.07 % |
| synthetic | all | yes | 519,361 | 20.88 % / 21.22 % | 1.48 % / 1.58 % |
| synthetic | leaf_addition | no | 53,635 | 1.85 % / 1.98 % | 1.85 % / 1.98 % |
| synthetic | leaf_addition | yes | 55,003 | 10.66 % / 11.57 % | 0.92 % / 1.01 % |
| synthetic | loop_addition | no | 118,455 | 1.21 % / 1.31 % | 1.21 % / 1.31 % |
| synthetic | loop_addition | yes | 110,442 | 32.05 % / 33.48 % | 0.70 % / 0.73 % |
| synthetic | operator_swap | no | 183,314 | 3.89 % / 4.18 % | 3.89 % / 4.18 % |
| synthetic | operator_swap | yes | 230,125 | 21.95 % / 22.09 % | 2.40 % / 2.67 % |
| synthetic | subtree_removal | no | 36,796 | 1.47 % / 1.54 % | 1.47 % / 1.54 % |
| synthetic | subtree_removal | yes | 123,791 | 13.46 % / 13.67 % | 0.71 % / 0.80 % |
| tuning | all | no | 55,624 | 2.59 % / 2.84 % | 2.59 % / 2.84 % |
| tuning | all |  | 127,826 | 10.53 % / 10.42 % | 2.05 % / 2.27 % |
| tuning | all | yes | 72,202 | 16.64 % / 16.25 % | 1.64 % / 1.84 % |
| tuning | leaf_addition | no | 7,943 | 2.12 % / 1.58 % | 2.12 % / 1.58 % |
| tuning | leaf_addition | yes | 9,219 | 10.48 % / 8.91 % | 0.90 % / 0.68 % |
| tuning | loop_addition | no | 16,204 | 0.77 % / 0.76 % | 0.77 % / 0.76 % |
| tuning | loop_addition | yes | 17,281 | 25.00 % / 22.30 % | 0.57 % / 0.71 % |
| tuning | operator_swap | no | 25,341 | 4.14 % / 6.59 % | 4.14 % / 6.59 % |
| tuning | operator_swap | yes | 32,674 | 16.57 % / 21.11 % | 2.53 % / 4.38 % |
| tuning | subtree_removal | no | 6,136 | 1.65 % / 2.46 % | 1.65 % / 2.46 % |
| tuning | subtree_removal | yes | 13,028 | 10.09 % / 8.99 % | 1.34 % / 1.17 % |

Where the crossover children start (before their mutation), against their best parent:

| Logs | Crossover children | Worse than the parent | Within 0.05 | Better than the parent | Median difference |
|---|---|---|---|---|---|
| all | 859,354 | 61.1 % | 38.3 % | 0.5 % | -0.72 |
| pdc | 248,174 | 62.4 % | 37.1 % | 0.5 % | -1.24 |
| real | 19,617 | 45.9 % | 53.5 % | 0.6 % | -0.02 |
| synthetic | 519,361 | 62.4 % | 37.1 % | 0.5 % | -0.90 |
| tuning | 72,202 | 51.8 % | 47.6 % | 0.6 % | -0.07 |

Densely labelled trees: every allowed action tried (gain = mean over its repeats) on the best, the middle and the worst tree of a population. Share of improving actions = the chance that a uniformly random action improves the tree; trees with an improving action = what a perfect chooser could reach.

| Logs | Tree | Trees | Actions per tree (mean) | Share of improving actions (mean) | Trees with an improving action | Best action's gain (median) |
|---|---|---|---|---|---|---|
| all | all | 20,361 | 101 | 14.61 % | 60.7 % | +0.213 |
| all | best | 10,047 | 107 | 1.67 % | 23.7 % | +0.000 |
| all | middle | 5,161 | 107 | 7.75 % | 93.7 % | +0.615 |
| all | worst | 5,153 | 84 | 46.72 % | 99.6 % | +11.973 |
| pdc | best | 2,963 | 122 | 1.69 % | 26.3 % | +0.000 |
| pdc | middle | 1,524 | 122 | 6.75 % | 93.2 % | +0.519 |
| pdc | worst | 1,524 | 93 | 46.30 % | 99.4 % | +11.485 |
| real | best | 204 | 84 | 2.08 % | 21.1 % | +0.000 |
| real | middle | 107 | 82 | 6.10 % | 94.4 % | +0.644 |
| real | worst | 99 | 74 | 30.91 % | 100.0 % | +12.193 |
| synthetic | best | 6,098 | 102 | 1.67 % | 23.1 % | +0.000 |
| synthetic | middle | 3,129 | 102 | 8.11 % | 93.6 % | +0.636 |
| synthetic | worst | 3,129 | 80 | 47.97 % | 99.6 % | +11.832 |
| tuning | best | 782 | 91 | 1.43 % | 19.2 % | +0.000 |
| tuning | middle | 401 | 91 | 9.15 % | 96.5 % | +0.776 |
| tuning | worst | 401 | 78 | 42.46 % | 100.0 % | +14.709 |
