# GNN v2b data: the details of GNN v1's moves and removals

A detail improves the tree when the child's objective on L_f is more than 0.05 above the reference (the tree's own, or for a crossover child its best parent's). Best = some evaluated candidate improves; uniform = the share of the candidates that improve (a uniformly random detail); today = the share of today's random tries that improve. Means over the mutations.

| Logs | Kind | Tree | Mutations | Candidates (median) | Best detail improves | Uniform detail improves | Today's details improve | Gain: best (median) | Gain: uniform (mean) | Gain: today (mean) |
|---|---|---|---|---|---|---|---|---|---|---|
| all | all | all | 7,139 | 81 | 13.7 % | 1.8 % | 2.0 % | +0.000 | -9.106 | -6.585 |
| all | all | best parent | 2,305 | 67 | 20.7 % | 2.8 % | 3.0 % | +0.000 | -6.695 | -4.192 |
| all | all | crossover child | 4,834 | 87 | 10.4 % | 1.4 % | 1.5 % | -0.036 | -10.256 | -7.727 |
| all | move | all | 3,195 | 46 | 10.2 % | 1.7 % | 2.2 % | +0.000 | -6.747 | -3.735 |
| all | move | best parent | 1,471 | 49 | 13.4 % | 2.4 % | 3.0 % | +0.000 | -5.153 | -2.242 |
| all | move | crossover child | 1,724 | 43 | 7.4 % | 1.2 % | 1.5 % | -0.008 | -8.108 | -5.008 |
| all | removal | all | 3,944 | 123 | 16.6 % | 1.9 % | 1.8 % | -0.007 | -11.017 | -8.895 |
| all | removal | best parent | 834 | 163 | 33.5 % | 3.7 % | 2.8 % | +0.004 | -9.416 | -7.632 |
| all | removal | crossover child | 3,110 | 115 | 12.1 % | 1.5 % | 1.5 % | -0.102 | -11.447 | -9.234 |
| validation | all | all | 7,139 | 81 | 13.7 % | 1.8 % | 2.0 % | +0.000 | -9.106 | -6.585 |
