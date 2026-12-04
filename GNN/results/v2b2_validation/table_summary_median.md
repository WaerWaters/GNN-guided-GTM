| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.982 | 0.988 | 0.977 | 0.893 | 0.419 | 91.43 | 91.65 | 34.6 | 100 % | 95 % | 95 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.975 | 0.991 | 0.960 | 0.932 | 0.411 | 91.20 | 91.43 | 23.7 | 100 % | 100 % | 77 % |
|  | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals | 22 | 0.983 | 0.988 | 0.977 | 0.933 | 0.424 | 91.48 | 91.86 | 25.6 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals | 22 | 0.984 | 0.989 | 0.977 | 0.933 | 0.422 | 91.55 | 91.92 | 23.4 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals | 22 | 0.984 | 0.988 | 0.977 | 0.933 | 0.422 | 91.51 | 91.89 | 23.5 | 100 % | 100 % | 95 % |
|  | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.984 | 0.989 | 0.981 | 0.932 | 0.421 | 91.47 | 91.67 | 24.1 | 100 % | 100 % | 91 % |
|  | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals | 22 | 0.985 | 0.990 | 0.981 | 0.932 | 0.419 | 91.59 | 91.80 | 23.3 | 95 % | 95 % | 95 % |
| BPIC15_2f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.979 | 0.990 | 0.968 | 0.909 | 0.392 | 91.46 | 91.08 | 56.7 | 95 % | 95 % | 95 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.973 | 0.994 | 0.954 | 0.930 | 0.395 | 91.16 | 92.03 | 38.8 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals | 22 | 0.981 | 0.994 | 0.968 | 0.930 | 0.397 | 91.54 | 91.96 | 36.5 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals | 22 | 0.983 | 0.994 | 0.972 | 0.930 | 0.397 | 91.61 | 91.78 | 39.1 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals | 22 | 0.980 | 0.993 | 0.967 | 0.930 | 0.398 | 91.51 | 92.07 | 34.1 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.981 | 0.994 | 0.968 | 0.930 | 0.392 | 91.52 | 91.18 | 28.3 | 95 % | 95 % | 95 % |
|  | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals | 22 | 0.982 | 0.994 | 0.970 | 0.930 | 0.397 | 91.57 | 91.47 | 28.6 | 95 % | 95 % | 95 % |
| BPIC15_4f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.970 | 0.994 | 0.947 | 0.928 | 0.409 | 91.03 | 90.96 | 31.3 | 100 % | 64 % | 64 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.970 | 0.994 | 0.947 | 0.953 | 0.410 | 91.08 | 91.37 | 21.6 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals | 22 | 0.972 | 0.994 | 0.950 | 0.952 | 0.412 | 91.14 | 91.42 | 21.2 | 95 % | 95 % | 95 % |
|  | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals | 22 | 0.972 | 0.995 | 0.950 | 0.952 | 0.415 | 91.13 | 91.43 | 22.0 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals | 22 | 0.972 | 0.995 | 0.950 | 0.952 | 0.416 | 91.13 | 91.44 | 25.3 | 100 % | 95 % | 95 % |
|  | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.971 | 0.995 | 0.950 | 0.938 | 0.410 | 91.12 | 91.43 | 21.4 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals | 22 | 0.972 | 0.995 | 0.950 | 0.932 | 0.416 | 91.12 | 91.43 | 21.0 | 100 % | 100 % | 100 % |
| BPIC15_5f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.996 | 0.993 | 0.999 | 0.919 | 0.403 | 92.38 | 92.14 | 33.8 | 86 % | 82 % | 82 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.994 | 0.993 | 0.998 | 0.936 | 0.404 | 92.16 | 92.13 | 29.3 | 95 % | 95 % | 95 % |
|  | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals | 22 | 0.986 | 0.993 | 0.980 | 0.936 | 0.409 | 91.72 | 92.02 | 30.1 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals | 22 | 0.982 | 0.993 | 0.971 | 0.935 | 0.408 | 91.59 | 92.17 | 29.4 | 86 % | 86 % | 86 % |
|  | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals | 22 | 0.995 | 0.993 | 0.999 | 0.936 | 0.404 | 92.34 | 92.19 | 32.6 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.995 | 0.992 | 0.999 | 0.934 | 0.408 | 92.29 | 92.11 | 29.6 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals | 22 | 0.994 | 0.993 | 0.998 | 0.935 | 0.404 | 92.22 | 92.17 | 26.5 | 95 % | 95 % | 95 % |
| Receipt | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.957 | 0.953 | 0.966 | 0.836 | 0.692 | 90.28 | 89.76 | 11.7 | 100 % | 100 % | 55 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.966 | 0.952 | 0.976 | 0.783 | 0.707 | 90.58 | 91.53 | 12.5 | 100 % | 100 % | 77 % |
|  | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals | 22 | 0.965 | 0.955 | 0.976 | 0.770 | 0.653 | 90.48 | 91.14 | 16.2 | 100 % | 100 % | 73 % |
|  | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals | 22 | 0.955 | 0.957 | 0.973 | 0.790 | 0.658 | 90.19 | 91.21 | 12.5 | 100 % | 100 % | 64 % |
|  | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals | 22 | 0.965 | 0.952 | 0.977 | 0.761 | 0.653 | 90.49 | 91.58 | 11.8 | 100 % | 100 % | 86 % |
|  | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.968 | 0.957 | 0.985 | 0.806 | 0.685 | 91.10 | 92.22 | 11.4 | 100 % | 100 % | 91 % |
|  | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals | 22 | 0.965 | 0.955 | 0.982 | 0.822 | 0.705 | 90.72 | 91.97 | 10.5 | 100 % | 100 % | 77 % |
| HospBilling | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.990 | 0.980 | 1.000 | 0.955 | 0.697 | 93.57 | 93.63 | 8.5 | 100 % | 100 % | 100 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.990 | 0.981 | 1.000 | 0.955 | 0.684 | 93.61 | 93.65 | 8.2 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals | 22 | 0.990 | 0.980 | 1.000 | 0.956 | 0.688 | 93.62 | 93.72 | 8.4 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals | 22 | 0.990 | 0.981 | 1.000 | 0.954 | 0.683 | 93.58 | 93.68 | 7.2 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals | 22 | 0.989 | 0.978 | 1.000 | 0.952 | 0.691 | 93.63 | 93.42 | 7.2 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.989 | 0.979 | 1.000 | 0.953 | 0.677 | 93.56 | 93.65 | 7.4 | 100 % | 100 % | 91 % |
|  | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals | 22 | 0.989 | 0.978 | 1.000 | 0.951 | 0.714 | 93.78 | 93.79 | 8.0 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) |  | 0.979 | 0.983 | 0.976 | 0.907 | 0.502 | 91.69 | 91.54 | 29.4 | 97 % | 89 % | 82 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal |  | 0.978 | 0.984 | 0.973 | 0.915 | 0.502 | 91.63 | 92.02 | 22.4 | 99 % | 99 % | 92 % |
|  | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals |  | 0.980 | 0.984 | 0.975 | 0.913 | 0.497 | 91.66 | 92.02 | 23.0 | 99 % | 99 % | 95 % |
|  | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals |  | 0.978 | 0.985 | 0.974 | 0.916 | 0.497 | 91.61 | 92.03 | 22.3 | 98 % | 98 % | 92 % |
|  | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals |  | 0.981 | 0.983 | 0.978 | 0.911 | 0.497 | 91.77 | 92.10 | 22.4 | 100 % | 99 % | 96 % |
|  | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 |  | 0.981 | 0.984 | 0.980 | 0.916 | 0.499 | 91.84 | 92.04 | 20.4 | 99 % | 99 % | 95 % |
|  | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals |  | 0.981 | 0.984 | 0.980 | 0.917 | 0.509 | 91.83 | 92.11 | 19.7 | 98 % | 98 % | 94 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
