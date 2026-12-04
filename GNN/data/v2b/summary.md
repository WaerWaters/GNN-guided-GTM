# GNN v2b data: the details of GNN v1's moves and removals

A detail improves the tree when the child's objective on L_f is more than 0.05 above the reference (the tree's own, or for a crossover child its best parent's). Best = some evaluated candidate improves; uniform = the share of the candidates that improve (a uniformly random detail); today = the share of today's random tries that improve. Means over the mutations.

| Logs | Kind | Tree | Mutations | Candidates (median) | Best detail improves | Uniform detail improves | Today's details improve | Gain: best (median) | Gain: uniform (mean) | Gain: today (mean) |
|---|---|---|---|---|---|---|---|---|---|---|
| all | all | all | 28,086 | 57 | 13.2 % | 1.8 % | 1.7 % | -0.042 | -12.557 | -9.668 |
| all | all | best parent | 10,438 | 47 | 20.2 % | 2.6 % | 2.5 % | +0.000 | -9.878 | -7.047 |
| all | all | crossover child | 17,648 | 63 | 9.0 % | 1.2 % | 1.3 % | -0.613 | -14.141 | -11.219 |
| all | move | all | 11,547 | 33 | 12.9 % | 2.1 % | 2.1 % | +0.000 | -9.285 | -5.665 |
| all | move | best parent | 6,100 | 36 | 16.2 % | 2.6 % | 2.6 % | +0.000 | -7.268 | -3.915 |
| all | move | crossover child | 5,447 | 31 | 9.3 % | 1.6 % | 1.6 % | -0.050 | -11.545 | -7.624 |
| all | removal | all | 16,539 | 87 | 13.3 % | 1.5 % | 1.4 % | -0.288 | -14.841 | -12.463 |
| all | removal | best parent | 4,338 | 99 | 25.7 % | 2.7 % | 2.4 % | +0.000 | -13.550 | -11.450 |
| all | removal | crossover child | 12,201 | 85 | 8.9 % | 1.1 % | 1.1 % | -1.413 | -15.300 | -12.823 |
| pdc | all | all | 8,639 | 66 | 14.0 % | 1.8 % | 1.8 % | -0.015 | -11.416 | -8.976 |
| real | all | all | 266 | 73 | 22.6 % | 6.3 % | 6.0 % | +0.000 | -7.659 | -5.863 |
| synthetic | all | all | 17,981 | 53 | 12.6 % | 1.6 % | 1.6 % | -0.069 | -13.200 | -10.092 |
| tuning | all | all | 1,200 | 44 | 14.0 % | 1.9 % | 2.0 % | -0.033 | -12.211 | -9.146 |
