| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.983 | 0.989 | 0.977 | 0.913 | 0.413 | 91.53 | 91.67 | 39.6 | 95 % | 95 % | 95 % |
|  | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.984 | 0.990 | 0.981 | 0.926 | 0.420 | 91.49 | 91.75 | 27.3 | 95 % | 95 % | 91 % |
|  | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) | 22 | 0.984 | 0.990 | 0.978 | 0.932 | 0.415 | 91.59 | 91.92 | 28.4 | 95 % | 95 % | 82 % |
|  | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L | 22 | 0.983 | 0.989 | 0.977 | 0.933 | 0.421 | 91.51 | 91.93 | 26.7 | 86 % | 86 % | 86 % |
|  | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L | 22 | 0.986 | 0.990 | 0.983 | 0.933 | 0.419 | 91.70 | 92.06 | 29.8 | 100 % | 100 % | 100 % |
| BPIC15_2f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.980 | 0.992 | 0.968 | 0.910 | 0.394 | 91.47 | 91.12 | 50.5 | 95 % | 95 % | 95 % |
|  | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.982 | 0.994 | 0.970 | 0.930 | 0.395 | 91.55 | 91.18 | 33.5 | 100 % | 100 % | 100 % |
|  | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) | 22 | 0.979 | 0.993 | 0.967 | 0.930 | 0.387 | 91.47 | 92.16 | 39.2 | 100 % | 100 % | 100 % |
|  | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L | 22 | 0.987 | 0.992 | 0.982 | 0.930 | 0.400 | 91.73 | 92.08 | 37.3 | 95 % | 91 % | 91 % |
|  | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L | 22 | 0.980 | 0.994 | 0.968 | 0.930 | 0.392 | 91.53 | 91.32 | 34.0 | 100 % | 95 % | 91 % |
| BPIC15_4f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.908 | 0.994 | 0.836 | 0.938 | 0.404 | 87.69 | 87.78 | 31.8 | 100 % | 50 % | 45 % |
|  | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.972 | 0.995 | 0.950 | 0.938 | 0.416 | 91.11 | 91.43 | 21.4 | 95 % | 95 % | 95 % |
|  | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) | 22 | 0.972 | 0.994 | 0.950 | 0.952 | 0.416 | 91.14 | 91.44 | 25.3 | 100 % | 100 % | 100 % |
|  | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L | 22 | 0.972 | 0.994 | 0.950 | 0.948 | 0.415 | 91.12 | 91.42 | 24.4 | 100 % | 100 % | 100 % |
|  | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L | 22 | 0.972 | 0.995 | 0.950 | 0.951 | 0.416 | 91.12 | 91.43 | 20.1 | 95 % | 95 % | 95 % |
| BPIC15_5f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.996 | 0.992 | 0.999 | 0.914 | 0.404 | 92.38 | 92.15 | 35.6 | 91 % | 91 % | 91 % |
|  | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.988 | 0.993 | 0.983 | 0.929 | 0.407 | 91.79 | 92.01 | 29.8 | 100 % | 100 % | 95 % |
|  | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) | 22 | 0.995 | 0.993 | 1.000 | 0.934 | 0.392 | 92.27 | 92.28 | 30.1 | 100 % | 100 % | 95 % |
|  | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L | 22 | 0.994 | 0.993 | 0.999 | 0.929 | 0.392 | 92.28 | 92.26 | 33.7 | 95 % | 95 % | 95 % |
|  | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L | 22 | 0.981 | 0.993 | 0.969 | 0.936 | 0.404 | 91.59 | 92.00 | 33.1 | 100 % | 91 % | 91 % |
| Receipt | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.957 | 0.949 | 0.974 | 0.834 | 0.697 | 89.89 | 89.50 | 16.0 | 100 % | 100 % | 64 % |
|  | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.968 | 0.958 | 0.979 | 0.830 | 0.679 | 91.19 | 92.22 | 10.5 | 100 % | 100 % | 91 % |
|  | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) | 22 | 0.966 | 0.955 | 0.977 | 0.773 | 0.631 | 90.60 | 91.45 | 13.2 | 95 % | 91 % | 73 % |
|  | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L | 22 | 0.970 | 0.966 | 0.991 | 0.802 | 0.666 | 91.22 | 91.01 | 10.5 | 95 % | 91 % | 86 % |
|  | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L | 22 | 0.987 | 0.976 | 0.998 | 0.832 | 0.677 | 92.68 | 92.30 | 10.7 | 100 % | 100 % | 86 % |
| HospBilling | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.989 | 0.979 | 1.000 | 0.955 | 0.680 | 93.52 | 93.61 | 9.4 | 100 % | 100 % | 95 % |
|  | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.989 | 0.978 | 1.000 | 0.953 | 0.699 | 93.65 | 93.70 | 8.8 | 100 % | 100 % | 100 % |
|  | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) | 22 | 0.989 | 0.978 | 1.000 | 0.948 | 0.689 | 93.72 | 93.79 | 8.8 | 100 % | 100 % | 100 % |
|  | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L | 22 | 0.989 | 0.978 | 1.000 | 0.952 | 0.705 | 93.68 | 93.76 | 9.6 | 100 % | 100 % | 100 % |
|  | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L | 22 | 0.990 | 0.979 | 1.000 | 0.952 | 0.692 | 93.64 | 93.69 | 8.4 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) |  | 0.969 | 0.982 | 0.959 | 0.911 | 0.499 | 91.08 | 90.97 | 30.5 | 97 % | 89 % | 81 % |
|  | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 |  | 0.980 | 0.985 | 0.977 | 0.917 | 0.503 | 91.80 | 92.05 | 21.9 | 98 % | 98 % | 95 % |
|  | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) |  | 0.981 | 0.984 | 0.979 | 0.912 | 0.488 | 91.80 | 92.17 | 24.2 | 98 % | 98 % | 92 % |
|  | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L |  | 0.983 | 0.985 | 0.983 | 0.915 | 0.500 | 91.92 | 92.08 | 23.7 | 95 % | 94 % | 93 % |
|  | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L |  | 0.983 | 0.988 | 0.978 | 0.922 | 0.500 | 92.04 | 92.13 | 22.7 | 99 % | 97 % | 94 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
