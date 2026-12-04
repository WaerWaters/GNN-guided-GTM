| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.984 | 0.989 | 0.977 | 0.904 | 0.417 | 91.54 | 91.86 | 35.1 | 100 % | 95 % | 95 % |
|  | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) | 22 | 0.981 | 0.986 | 0.977 | 0.901 | 0.421 | 91.27 | 91.56 | 41.4 | 100 % | 95 % | 91 % |
| BPIC15_2f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.975 | 0.982 | 0.968 | 0.908 | 0.456 | 89.62 | 89.31 | 60.0 | 95 % | 95 % | 95 % |
|  | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) | 22 | 0.960 | 0.957 | 0.968 | 0.895 | 0.659 | 83.70 | 84.32 | 60.0 | 95 % | 77 % | 77 % |
| BPIC15_4f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.969 | 0.994 | 0.947 | 0.927 | 0.405 | 90.95 | 91.02 | 34.9 | 100 % | 68 % | 68 % |
|  | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) | 22 | 0.970 | 0.994 | 0.947 | 0.940 | 0.408 | 91.06 | 91.32 | 42.3 | 100 % | 91 % | 91 % |
| BPIC15_5f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.996 | 0.993 | 0.999 | 0.922 | 0.406 | 92.39 | 92.15 | 33.6 | 95 % | 91 % | 91 % |
|  | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) | 22 | 0.994 | 0.992 | 0.997 | 0.914 | 0.418 | 92.15 | 92.11 | 42.3 | 100 % | 100 % | 100 % |
| Receipt | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.963 | 0.957 | 0.974 | 0.837 | 0.666 | 90.79 | 89.34 | 13.2 | 100 % | 100 % | 59 % |
|  | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) | 22 | 0.960 | 0.960 | 0.970 | 0.841 | 0.641 | 90.55 | 91.60 | 16.3 | 100 % | 100 % | 73 % |
| HospBilling | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.990 | 0.980 | 1.000 | 0.954 | 0.672 | 93.55 | 93.64 | 9.0 | 100 % | 100 % | 100 % |
|  | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) | 22 | 0.990 | 0.980 | 1.000 | 0.955 | 0.689 | 93.58 | 93.64 | 8.8 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) |  | 0.979 | 0.983 | 0.978 | 0.909 | 0.504 | 91.47 | 91.22 | 31.0 | 98 % | 92 % | 85 % |
|  | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) |  | 0.976 | 0.978 | 0.977 | 0.908 | 0.539 | 90.39 | 90.76 | 35.2 | 99 % | 94 % | 89 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
