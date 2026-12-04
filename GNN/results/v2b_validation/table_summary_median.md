| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.979 | 0.989 | 0.970 | 0.897 | 0.410 | 91.24 | 91.64 | 40.7 | 100 % | 86 % | 86 % |
|  | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) | 22 | 0.984 | 0.989 | 0.981 | 0.932 | 0.418 | 91.56 | 91.68 | 39.0 | 95 % | 95 % | 77 % |
|  | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) | 22 | 0.983 | 0.989 | 0.977 | 0.914 | 0.413 | 91.50 | 91.66 | 39.9 | 100 % | 100 % | 95 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.978 | 0.990 | 0.970 | 0.931 | 0.413 | 91.32 | 91.63 | 32.0 | 95 % | 95 % | 77 % |
| BPIC15_2f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.980 | 0.991 | 0.968 | 0.900 | 0.391 | 91.45 | 91.11 | 60.0 | 95 % | 95 % | 86 % |
|  | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) | 22 | 0.976 | 0.994 | 0.966 | 0.930 | 0.396 | 91.22 | 91.17 | 59.6 | 100 % | 100 % | 100 % |
|  | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) | 22 | 0.980 | 0.993 | 0.968 | 0.900 | 0.391 | 91.50 | 91.12 | 60.0 | 100 % | 100 % | 100 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.974 | 0.994 | 0.954 | 0.930 | 0.389 | 91.18 | 92.01 | 41.5 | 100 % | 100 % | 100 % |
| BPIC15_4f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.970 | 0.994 | 0.947 | 0.939 | 0.405 | 91.09 | 91.36 | 44.8 | 100 % | 95 % | 95 % |
|  | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) | 22 | 0.971 | 0.994 | 0.947 | 0.952 | 0.406 | 91.10 | 91.41 | 31.6 | 100 % | 95 % | 91 % |
|  | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) | 22 | 0.970 | 0.994 | 0.947 | 0.951 | 0.406 | 91.09 | 91.39 | 40.0 | 100 % | 86 % | 86 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.971 | 0.994 | 0.950 | 0.952 | 0.412 | 91.13 | 91.43 | 26.8 | 95 % | 91 % | 91 % |
| BPIC15_5f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.996 | 0.993 | 0.999 | 0.924 | 0.404 | 92.39 | 92.14 | 36.7 | 86 % | 86 % | 82 % |
|  | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) | 22 | 0.996 | 0.993 | 0.999 | 0.935 | 0.409 | 92.40 | 92.17 | 40.3 | 100 % | 100 % | 95 % |
|  | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) | 22 | 0.995 | 0.992 | 0.999 | 0.924 | 0.408 | 92.31 | 92.14 | 39.9 | 100 % | 100 % | 100 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.995 | 0.993 | 0.998 | 0.935 | 0.404 | 92.27 | 92.17 | 37.0 | 100 % | 100 % | 100 % |
| Receipt | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.967 | 0.951 | 0.992 | 0.835 | 0.736 | 91.09 | 88.72 | 15.1 | 100 % | 95 % | 68 % |
|  | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) | 22 | 0.954 | 0.957 | 0.961 | 0.829 | 0.645 | 90.21 | 91.97 | 18.0 | 100 % | 100 % | 82 % |
|  | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) | 22 | 0.965 | 0.948 | 0.985 | 0.807 | 0.726 | 90.80 | 90.52 | 16.8 | 100 % | 100 % | 73 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.962 | 0.948 | 0.977 | 0.811 | 0.708 | 90.55 | 90.18 | 12.6 | 100 % | 95 % | 73 % |
| HospBilling | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.990 | 0.980 | 1.000 | 0.955 | 0.677 | 93.51 | 93.63 | 11.0 | 100 % | 100 % | 100 % |
|  | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) | 22 | 0.990 | 0.980 | 1.000 | 0.954 | 0.702 | 93.71 | 93.70 | 10.5 | 100 % | 100 % | 100 % |
|  | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) | 22 | 0.990 | 0.979 | 1.000 | 0.955 | 0.711 | 93.64 | 93.64 | 9.7 | 100 % | 100 % | 100 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.990 | 0.980 | 1.000 | 0.954 | 0.684 | 93.62 | 93.69 | 9.8 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) |  | 0.980 | 0.983 | 0.979 | 0.908 | 0.504 | 91.79 | 91.43 | 34.7 | 97 % | 93 % | 86 % |
|  | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) |  | 0.978 | 0.985 | 0.976 | 0.922 | 0.496 | 91.70 | 92.02 | 33.1 | 99 % | 98 % | 91 % |
|  | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) |  | 0.981 | 0.983 | 0.979 | 0.909 | 0.509 | 91.81 | 91.75 | 34.4 | 100 % | 98 % | 92 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal |  | 0.978 | 0.983 | 0.975 | 0.919 | 0.502 | 91.68 | 91.85 | 26.6 | 98 % | 97 % | 90 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
