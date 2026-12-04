| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.980 | 0.988 | 0.972 | 0.900 | 0.417 | 91.30 | 91.56 | 37.6 | 100 % | 95 % | 95 % |
|  | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) | 22 | 0.975 | 0.985 | 0.967 | 0.900 | 0.426 | 90.90 | 91.23 | 42.5 | 100 % | 95 % | 91 % |
| BPIC15_2f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.964 | 0.975 | 0.956 | 0.901 | 0.518 | 87.32 | 87.41 | 51.2 | 95 % | 95 % | 95 % |
|  | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) | 22 | 0.941 | 0.964 | 0.923 | 0.898 | 0.590 | 84.31 | 84.75 | 56.9 | 95 % | 77 % | 77 % |
| BPIC15_4f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.947 | 0.993 | 0.908 | 0.926 | 0.408 | 89.80 | 89.89 | 35.9 | 100 % | 68 % | 68 % |
|  | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) | 22 | 0.964 | 0.993 | 0.938 | 0.931 | 0.412 | 90.64 | 90.65 | 42.5 | 100 % | 91 % | 91 % |
| BPIC15_5f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.979 | 0.992 | 0.970 | 0.918 | 0.404 | 91.48 | 91.16 | 35.5 | 95 % | 91 % | 91 % |
|  | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) | 22 | 0.991 | 0.992 | 0.990 | 0.917 | 0.414 | 92.03 | 91.93 | 42.9 | 100 % | 100 % | 100 % |
| Receipt | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.958 | 0.955 | 0.963 | 0.810 | 0.683 | 90.50 | 89.43 | 13.7 | 100 % | 100 % | 59 % |
|  | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) | 22 | 0.962 | 0.957 | 0.967 | 0.821 | 0.659 | 90.63 | 91.01 | 17.2 | 100 % | 100 % | 73 % |
| HospBilling | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.989 | 0.978 | 1.000 | 0.948 | 0.678 | 93.46 | 93.43 | 9.2 | 100 % | 100 % | 100 % |
|  | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) | 22 | 0.990 | 0.979 | 1.000 | 0.955 | 0.701 | 93.66 | 93.65 | 9.2 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) |  | 0.969 | 0.980 | 0.961 | 0.901 | 0.518 | 90.64 | 90.48 | 30.5 | 98 % | 92 % | 85 % |
|  | gnn_v2a: baseline hyperparameters + GNN v2a (on-policy data, no-op swaps out of the labels) |  | 0.970 | 0.978 | 0.964 | 0.904 | 0.534 | 90.36 | 90.54 | 35.2 | 99 % | 94 % | 89 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
