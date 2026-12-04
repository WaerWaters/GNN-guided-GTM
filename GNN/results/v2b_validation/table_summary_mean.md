| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.967 | 0.988 | 0.949 | 0.898 | 0.412 | 90.62 | 90.91 | 39.9 | 100 % | 86 % | 86 % |
|  | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) | 22 | 0.954 | 0.989 | 0.938 | 0.929 | 0.417 | 90.40 | 91.56 | 38.5 | 95 % | 95 % | 77 % |
|  | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) | 22 | 0.981 | 0.989 | 0.973 | 0.908 | 0.417 | 91.36 | 91.69 | 41.0 | 100 % | 100 % | 95 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.949 | 0.989 | 0.930 | 0.928 | 0.413 | 90.19 | 91.38 | 32.8 | 95 % | 95 % | 77 % |
| BPIC15_2f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.939 | 0.981 | 0.930 | 0.900 | 0.448 | 88.45 | 89.54 | 53.0 | 95 % | 95 % | 86 % |
|  | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) | 22 | 0.976 | 0.988 | 0.964 | 0.923 | 0.443 | 89.95 | 90.38 | 53.6 | 100 % | 100 % | 100 % |
|  | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) | 22 | 0.977 | 0.980 | 0.974 | 0.907 | 0.457 | 89.53 | 89.56 | 55.4 | 100 % | 100 % | 100 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.977 | 0.993 | 0.963 | 0.929 | 0.393 | 91.32 | 91.76 | 44.7 | 100 % | 100 % | 100 % |
| BPIC15_4f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.972 | 0.993 | 0.951 | 0.936 | 0.408 | 91.12 | 91.08 | 44.4 | 100 % | 95 % | 95 % |
|  | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) | 22 | 0.967 | 0.994 | 0.941 | 0.949 | 0.407 | 90.88 | 90.91 | 32.6 | 100 % | 95 % | 91 % |
|  | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) | 22 | 0.961 | 0.994 | 0.931 | 0.941 | 0.407 | 90.56 | 90.60 | 39.1 | 100 % | 86 % | 86 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.960 | 0.994 | 0.934 | 0.949 | 0.414 | 90.64 | 91.39 | 28.9 | 95 % | 91 % | 91 % |
| BPIC15_5f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.963 | 0.992 | 0.942 | 0.921 | 0.401 | 90.72 | 90.44 | 39.3 | 86 % | 86 % | 82 % |
|  | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) | 22 | 0.989 | 0.992 | 0.986 | 0.934 | 0.409 | 91.99 | 91.72 | 43.0 | 100 % | 100 % | 95 % |
|  | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) | 22 | 0.992 | 0.992 | 0.992 | 0.923 | 0.409 | 92.12 | 91.95 | 41.8 | 100 % | 100 % | 100 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.989 | 0.992 | 0.986 | 0.934 | 0.405 | 92.01 | 91.69 | 39.4 | 100 % | 100 % | 100 % |
| Receipt | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.960 | 0.952 | 0.970 | 0.806 | 0.710 | 90.64 | 89.00 | 17.3 | 100 % | 95 % | 68 % |
|  | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) | 22 | 0.958 | 0.953 | 0.962 | 0.804 | 0.668 | 90.30 | 91.41 | 20.0 | 100 % | 100 % | 82 % |
|  | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) | 22 | 0.966 | 0.949 | 0.983 | 0.806 | 0.718 | 91.04 | 90.40 | 18.2 | 100 % | 100 % | 73 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.959 | 0.950 | 0.968 | 0.802 | 0.708 | 90.53 | 90.36 | 15.7 | 100 % | 95 % | 73 % |
| HospBilling | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.990 | 0.980 | 1.000 | 0.950 | 0.674 | 93.52 | 93.61 | 10.8 | 100 % | 100 % | 100 % |
|  | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) | 22 | 0.990 | 0.980 | 1.000 | 0.949 | 0.703 | 93.72 | 93.69 | 11.3 | 100 % | 100 % | 100 % |
|  | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) | 22 | 0.990 | 0.979 | 1.000 | 0.952 | 0.705 | 93.67 | 93.62 | 11.2 | 100 % | 100 % | 100 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal | 22 | 0.989 | 0.979 | 1.000 | 0.941 | 0.691 | 93.58 | 93.54 | 9.9 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) |  | 0.965 | 0.981 | 0.957 | 0.902 | 0.509 | 90.85 | 90.76 | 34.1 | 97 % | 93 % | 86 % |
|  | gnn_v2b: baseline hyperparameters + GNN v2b (GNN v1's actions, details by the detail model) |  | 0.972 | 0.983 | 0.965 | 0.915 | 0.508 | 91.21 | 91.61 | 33.2 | 99 % | 98 % | 91 % |
|  | gnn_v2b_uniform: baseline hyperparameters + GNN v1's actions, details uniformly random (control) |  | 0.978 | 0.981 | 0.976 | 0.906 | 0.519 | 91.38 | 91.30 | 34.4 | 100 % | 98 % | 92 % |
|  | gnn_v2b_share30: baseline hyperparameters + GNN v2b, 30 % of the draws a move or a removal |  | 0.971 | 0.983 | 0.963 | 0.914 | 0.504 | 91.38 | 91.69 | 28.6 | 98 % | 97 % | 90 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
