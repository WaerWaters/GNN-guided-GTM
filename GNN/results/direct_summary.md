# Direct evaluation against the usual path (validation logs)

Convergence test: 60 s runs; validation runs: stagnation 50 (the run time is when the run stopped). 'Gen/s' = generations per second over the 60 s run. 'Same path' = paired runs (same seed) whose best objective on the filtered log was the same after every generation both reached: the direct evaluation changed nothing but the speed (differences come from trees whose replay score depends on the order of the net's places and transitions, or for gnn_v3 from the GNN's float rounding). Differences: direct minus usual, same log and seed: mean (pairs where direct is higher / lower, Wilcoxon p).

## baseline_full_direct against baseline_full

| Log | Gen/s usual | Gen/s direct | Ratio | Same path | Objective 10 s | 30 s | 60 s | Run time (stagnation) usual | direct | F1 difference | Full objective (stagnation) difference |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 2.64 | 3.74 | 1.42x | 9 of 22 | +1.386 (21/1, p<.001) | +1.314 (18/4, p<.001) | +0.203 (16/4, p 0.048) | 56.3 s | 46.0 s | -0.0006 (10/7, p 0.963) | -0.054 (13/4, p 0.306) |
| BPIC15_2f | 0.84 | 1.09 | 1.29x | 2 of 22 | +1.589 (20/1, p<.001) | +1.743 (22/0, p<.001) | +1.035 (20/2, p<.001) | 59.8 s | 59.6 s | -0.0087 (18/4, p 0.033) | +0.408 (18/4, p 0.003) |
| BPIC15_4f | 2.84 | 4.09 | 1.44x | 13 of 22 | +2.574 (22/0, p<.001) | +1.574 (21/1, p<.001) | +0.096 (13/3, p 0.029) | 51.0 s | 42.7 s | -0.0002 (9/2, p 0.206) | +0.126 (9/2, p 0.054) |
| BPIC15_5f | 2.27 | 3.22 | 1.42x | 12 of 22 | +1.354 (22/0, p<.001) | +1.812 (22/0, p<.001) | +0.113 (20/2, p<.001) | 57.6 s | 48.9 s | +0.0003 (11/4, p 0.277) | +0.110 (13/2, p 0.010) |
| Receipt | 9.09 | 15.01 | 1.65x | 22 of 22 | +0.228 (13/4, p 0.057) | -0.035 (7/6, p 0.893) | +0.040 (8/6, p 0.761) | 17.8 s | 11.0 s | +0.0000 (0/0) | +0.000 (0/0) |
| HospBilling | 13.39 | 22.96 | 1.72x | 21 of 22 | +0.119 (20/1, p<.001) | -0.024 (9/2, p 0.175) | +0.041 (7/0, p 0.016) | 13.0 s | 8.7 s | +0.0001 (2/0, p 0.500) | +0.002 (2/0, p 0.500) |
| All logs | 5.18 | 8.35 | 1.61x | 79 of 132 | +1.208 (118/7, p<.001) | +1.064 (99/13, p<.001) | +0.255 (84/17, p<.001) | 42.6 s | 36.2 s | -0.0015 (50/17, p 0.002) | +0.099 (55/12, p<.001) |

## gnn_v3_direct against gnn_v3

| Log | Gen/s usual | Gen/s direct | Ratio | Same path | Objective 10 s | 30 s | 60 s | Run time (stagnation) usual | direct | F1 difference | Full objective (stagnation) difference |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | 2.73 | 3.36 | 1.23x | 17 of 22 | +0.047 (13/2, p 0.055) | +0.002 (8/1, p 0.129) | +0.047 (9/2, p 0.067) | 28.4 s | 23.2 s | +0.0001 (2/0, p 0.500) | -0.004 (1/1, p 1.000) |
| BPIC15_2f | 2.41 | 3.05 | 1.27x | 21 of 22 | +0.401 (18/0, p<.001) | -0.007 (7/1, p 0.195) | +0.022 (7/0, p 0.016) | 33.4 s | 28.0 s | +0.0000 (0/0) | +0.000 (0/0) |
| BPIC15_4f | 3.07 | 3.87 | 1.26x | 22 of 22 | +0.028 (7/0, p 0.016) | +0.005 (5/0, p 0.062) | +0.000 (1/0) | 22.9 s | 18.9 s | -0.0001 (0/1) | +0.004 (1/0) |
| BPIC15_5f | 2.59 | 3.23 | 1.25x | 22 of 22 | +0.207 (16/0, p<.001) | +0.073 (4/0, p 0.125) | +0.008 (6/1, p 0.156) | 31.1 s | 25.8 s | +0.0000 (0/0) | +0.000 (0/0) |
| Receipt | 8.63 | 12.84 | 1.49x | 21 of 22 | +0.027 (14/2, p 0.008) | +0.083 (14/0, p<.001) | +0.067 (11/2, p 0.021) | 12.5 s | 8.8 s | +0.0060 (1/0) | +0.048 (1/0) |
| HospBilling | 12.32 | 19.00 | 1.54x | 20 of 22 | +0.084 (14/0, p<.001) | +0.031 (12/1, p 0.017) | +0.026 (6/1, p 0.156) | 10.1 s | 7.4 s | -0.0001 (2/2, p 0.875) | +0.005 (3/1, p 0.625) |
| All logs | 5.29 | 7.56 | 1.43x | 123 of 132 | +0.132 (82/4, p<.001) | +0.031 (50/3, p<.001) | +0.028 (40/6, p<.001) | 23.1 s | 18.7 s | +0.0010 (5/3, p 0.742) | +0.009 (6/2, p 0.312) |

Details: GNN/results/direct_convergence (convergence_paired.md, convergence_summary.md) and GNN/results/direct_validation (stats.md, table_summary_mean.md, gnn_summary.md).
