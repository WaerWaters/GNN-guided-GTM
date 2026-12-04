# GNN v2b data: the details of GNN v1's moves and removals

A detail improves the tree when the child's objective on L_f is more than 0.05 above the reference (the tree's own, or for a crossover child its best parent's). Best = some evaluated candidate improves; uniform = the share of the candidates that improve (a uniformly random detail); today = the share of today's random tries that improve. Means over the mutations.

| Logs | Kind | Tree | Mutations | Candidates (median) | Best detail improves | Uniform detail improves | Today's details improve | Gain: best (median) | Gain: uniform (mean) | Gain: today (mean) |
|---|---|---|---|---|---|---|---|---|---|---|
| all | all | all | 73,736 | 39 | 6.4 % | 0.7 % | 0.8 % | -0.164 | -15.394 | -11.829 |
| all | all | best parent | 25,615 | 35 | 10.3 % | 1.1 % | 1.2 % | +0.000 | -10.729 | -6.815 |
| all | all | crossover child | 48,121 | 42 | 4.3 % | 0.5 % | 0.5 % | -1.577 | -17.877 | -14.498 |
| all | move | all | 37,821 | 28 | 5.9 % | 0.7 % | 0.8 % | -0.030 | -13.599 | -9.309 |
| all | move | best parent | 16,789 | 30 | 8.7 % | 1.0 % | 1.3 % | +0.000 | -8.502 | -3.861 |
| all | move | crossover child | 21,032 | 25 | 3.7 % | 0.4 % | 0.5 % | -0.968 | -17.668 | -13.658 |
| all | removal | all | 35,915 | 67 | 6.9 % | 0.7 % | 0.7 % | -0.596 | -17.284 | -14.483 |
| all | removal | best parent | 8,826 | 75 | 13.3 % | 1.2 % | 1.1 % | +0.000 | -14.963 | -12.435 |
| all | removal | crossover child | 27,089 | 65 | 4.8 % | 0.5 % | 0.6 % | -2.028 | -18.040 | -15.150 |
| pdc | all | all | 21,592 | 42 | 6.0 % | 0.6 % | 0.8 % | -0.114 | -15.190 | -11.580 |
| real | all | all | 1,252 | 69 | 14.5 % | 1.7 % | 1.4 % | +0.000 | -9.031 | -8.000 |
| synthetic | all | all | 44,892 | 38 | 6.1 % | 0.6 % | 0.7 % | -0.216 | -15.941 | -12.345 |
| tuning | all | all | 6,000 | 31 | 8.3 % | 1.0 % | 0.9 % | -0.153 | -13.361 | -9.657 |
