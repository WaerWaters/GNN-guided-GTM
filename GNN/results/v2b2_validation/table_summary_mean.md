| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.977 | 0.987 | 0.969 | 0.899 | 0.418 | 91.14 | 91.44 | 37.3 | 100 % | 95 % | 95 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.974 | 0.990 | 0.958 | 0.929 | 0.411 | 91.09 | 91.32 | 26.1 | 100 % | 100 % | 77 % |
|  | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals | 22 | 0.982 | 0.988 | 0.977 | 0.931 | 0.423 | 91.44 | 91.82 | 27.2 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals | 22 | 0.983 | 0.989 | 0.977 | 0.931 | 0.423 | 91.54 | 91.80 | 25.9 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals | 22 | 0.981 | 0.988 | 0.974 | 0.930 | 0.422 | 91.36 | 91.73 | 23.5 | 100 % | 100 % | 95 % |
|  | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.981 | 0.989 | 0.973 | 0.926 | 0.420 | 91.39 | 91.59 | 25.8 | 100 % | 100 % | 91 % |
|  | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals | 22 | 0.945 | 0.989 | 0.936 | 0.926 | 0.422 | 90.32 | 91.77 | 24.0 | 95 % | 95 % | 95 % |
| BPIC15_2f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.967 | 0.981 | 0.957 | 0.907 | 0.487 | 88.32 | 88.33 | 51.6 | 95 % | 95 % | 95 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.979 | 0.993 | 0.965 | 0.929 | 0.396 | 91.36 | 91.88 | 37.8 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals | 22 | 0.981 | 0.993 | 0.970 | 0.929 | 0.397 | 91.49 | 91.84 | 38.4 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals | 22 | 0.987 | 0.993 | 0.981 | 0.929 | 0.397 | 91.86 | 91.79 | 39.5 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals | 22 | 0.981 | 0.993 | 0.970 | 0.928 | 0.397 | 91.50 | 91.89 | 36.0 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.945 | 0.993 | 0.931 | 0.928 | 0.392 | 90.40 | 91.62 | 30.8 | 95 % | 95 % | 95 % |
|  | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals | 22 | 0.951 | 0.993 | 0.936 | 0.926 | 0.395 | 90.50 | 91.62 | 29.6 | 95 % | 95 % | 95 % |
| BPIC15_4f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.943 | 0.993 | 0.899 | 0.929 | 0.410 | 89.52 | 89.64 | 34.9 | 100 % | 64 % | 64 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.975 | 0.993 | 0.957 | 0.951 | 0.413 | 91.28 | 91.36 | 23.3 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals | 22 | 0.962 | 0.994 | 0.939 | 0.947 | 0.416 | 90.75 | 91.41 | 22.7 | 95 % | 95 % | 95 % |
|  | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals | 22 | 0.976 | 0.994 | 0.959 | 0.946 | 0.415 | 91.37 | 91.49 | 22.6 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals | 22 | 0.973 | 0.994 | 0.954 | 0.944 | 0.418 | 91.21 | 91.41 | 25.2 | 100 % | 95 % | 95 % |
|  | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.972 | 0.994 | 0.951 | 0.938 | 0.412 | 91.14 | 91.44 | 22.4 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals | 22 | 0.974 | 0.994 | 0.955 | 0.937 | 0.415 | 91.24 | 91.48 | 21.8 | 100 % | 100 % | 100 % |
| BPIC15_5f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.961 | 0.993 | 0.939 | 0.918 | 0.402 | 90.62 | 90.35 | 33.5 | 86 % | 82 % | 82 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.979 | 0.992 | 0.970 | 0.935 | 0.407 | 91.51 | 91.78 | 30.2 | 95 % | 95 % | 95 % |
|  | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals | 22 | 0.987 | 0.993 | 0.981 | 0.935 | 0.411 | 91.84 | 91.60 | 31.1 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals | 22 | 0.954 | 0.993 | 0.928 | 0.933 | 0.410 | 90.27 | 91.82 | 29.9 | 86 % | 86 % | 86 % |
|  | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals | 22 | 0.988 | 0.992 | 0.984 | 0.935 | 0.405 | 91.96 | 92.06 | 35.2 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.986 | 0.992 | 0.982 | 0.929 | 0.408 | 91.82 | 91.90 | 31.8 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals | 22 | 0.978 | 0.992 | 0.969 | 0.930 | 0.408 | 91.48 | 92.02 | 28.4 | 95 % | 95 % | 95 % |
| Receipt | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.957 | 0.954 | 0.961 | 0.799 | 0.692 | 90.36 | 89.45 | 14.2 | 100 % | 100 % | 55 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.964 | 0.951 | 0.977 | 0.790 | 0.700 | 90.80 | 90.80 | 13.7 | 100 % | 100 % | 77 % |
|  | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals | 22 | 0.958 | 0.952 | 0.964 | 0.785 | 0.675 | 90.31 | 90.80 | 15.9 | 100 % | 100 % | 73 % |
|  | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals | 22 | 0.948 | 0.958 | 0.941 | 0.789 | 0.662 | 89.97 | 91.01 | 13.0 | 100 % | 100 % | 64 % |
|  | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals | 22 | 0.961 | 0.949 | 0.975 | 0.773 | 0.687 | 90.55 | 91.00 | 12.4 | 100 % | 100 % | 86 % |
|  | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.971 | 0.960 | 0.984 | 0.805 | 0.691 | 91.50 | 91.62 | 12.2 | 100 % | 100 % | 91 % |
|  | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals | 22 | 0.964 | 0.955 | 0.975 | 0.804 | 0.705 | 91.13 | 91.39 | 11.1 | 100 % | 100 % | 77 % |
| HospBilling | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.989 | 0.980 | 0.999 | 0.955 | 0.698 | 93.60 | 93.55 | 8.7 | 100 % | 100 % | 100 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.990 | 0.979 | 1.000 | 0.946 | 0.687 | 93.56 | 93.59 | 9.0 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals | 22 | 0.989 | 0.979 | 1.000 | 0.954 | 0.695 | 93.58 | 93.55 | 8.4 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals | 22 | 0.989 | 0.979 | 1.000 | 0.943 | 0.686 | 93.57 | 93.59 | 7.6 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals | 22 | 0.989 | 0.978 | 1.000 | 0.931 | 0.686 | 93.60 | 93.44 | 7.5 | 100 % | 100 % | 100 % |
|  | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.985 | 0.977 | 0.993 | 0.946 | 0.693 | 93.35 | 93.52 | 7.9 | 100 % | 100 % | 91 % |
|  | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals | 22 | 0.989 | 0.978 | 1.000 | 0.929 | 0.699 | 93.64 | 93.62 | 9.1 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) |  | 0.966 | 0.981 | 0.954 | 0.901 | 0.518 | 90.59 | 90.46 | 30.0 | 97 % | 89 % | 82 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal |  | 0.976 | 0.983 | 0.971 | 0.913 | 0.502 | 91.60 | 91.79 | 23.4 | 99 % | 99 % | 92 % |
|  | gnn_v2b2_s30: baseline hyperparameters + GNN v1's actions, details by v2b2, 30 % moves/removals |  | 0.977 | 0.983 | 0.972 | 0.913 | 0.503 | 91.57 | 91.84 | 23.9 | 99 % | 99 % | 95 % |
|  | gnn_v2b2_s50: baseline hyperparameters + GNN v1's actions, details by v2b2, 50 % moves/removals |  | 0.973 | 0.984 | 0.964 | 0.912 | 0.499 | 91.43 | 91.92 | 23.1 | 98 % | 98 % | 92 % |
|  | gnn_v2b2_s70: baseline hyperparameters + GNN v1's actions, details by v2b2, 70 % moves/removals |  | 0.979 | 0.982 | 0.976 | 0.907 | 0.503 | 91.70 | 91.92 | 23.3 | 100 % | 99 % | 96 % |
|  | gnn_v2b2_head: baseline hyperparameters + action model v1d_tree, details by v2b2 |  | 0.973 | 0.984 | 0.969 | 0.912 | 0.503 | 91.60 | 91.95 | 21.8 | 99 % | 99 % | 95 % |
|  | gnn_v2b2_head_s30: baseline hyperparameters + action model v1d_tree, details by v2b2, 30 % moves/removals |  | 0.967 | 0.983 | 0.962 | 0.909 | 0.507 | 91.38 | 91.98 | 20.7 | 98 % | 98 % | 94 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
