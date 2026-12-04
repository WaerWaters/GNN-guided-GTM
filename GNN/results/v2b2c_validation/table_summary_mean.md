| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.956 | 0.988 | 0.943 | 0.912 | 0.415 | 90.47 | 91.74 | 41.4 | 95 % | 95 % | 95 % |
|  | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.944 | 0.989 | 0.934 | 0.922 | 0.419 | 90.27 | 91.69 | 29.2 | 95 % | 95 % | 91 % |
|  | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) | 22 | 0.942 | 0.990 | 0.930 | 0.926 | 0.415 | 90.18 | 91.60 | 30.5 | 95 % | 95 % | 82 % |
|  | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L | 22 | 0.869 | 0.988 | 0.857 | 0.926 | 0.419 | 87.90 | 91.88 | 27.8 | 86 % | 86 % | 86 % |
|  | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L | 22 | 0.988 | 0.989 | 0.986 | 0.927 | 0.421 | 91.82 | 92.04 | 30.8 | 100 % | 100 % | 100 % |
| BPIC15_2f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.967 | 0.981 | 0.955 | 0.909 | 0.464 | 88.96 | 88.97 | 51.3 | 95 % | 95 % | 95 % |
|  | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.983 | 0.993 | 0.973 | 0.926 | 0.394 | 91.63 | 91.60 | 34.4 | 100 % | 100 % | 100 % |
|  | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) | 22 | 0.982 | 0.992 | 0.972 | 0.927 | 0.391 | 91.60 | 91.96 | 40.7 | 100 % | 100 % | 100 % |
|  | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L | 22 | 0.973 | 0.992 | 0.958 | 0.926 | 0.397 | 91.11 | 91.33 | 39.5 | 95 % | 91 % | 91 % |
|  | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L | 22 | 0.974 | 0.993 | 0.956 | 0.930 | 0.393 | 91.13 | 91.22 | 36.2 | 100 % | 95 % | 91 % |
| BPIC15_4f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.930 | 0.993 | 0.876 | 0.931 | 0.407 | 88.86 | 88.94 | 35.5 | 100 % | 50 % | 45 % |
|  | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.957 | 0.995 | 0.928 | 0.939 | 0.411 | 90.50 | 91.46 | 23.4 | 95 % | 95 % | 95 % |
|  | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) | 22 | 0.979 | 0.994 | 0.964 | 0.942 | 0.419 | 91.47 | 91.63 | 25.6 | 100 % | 100 % | 100 % |
|  | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L | 22 | 0.976 | 0.994 | 0.960 | 0.943 | 0.418 | 91.35 | 91.55 | 25.4 | 100 % | 100 % | 100 % |
|  | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L | 22 | 0.959 | 0.994 | 0.931 | 0.940 | 0.415 | 90.54 | 91.41 | 21.9 | 95 % | 95 % | 95 % |
| BPIC15_5f | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.974 | 0.991 | 0.963 | 0.917 | 0.416 | 91.01 | 91.31 | 37.3 | 91 % | 91 % | 91 % |
|  | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.983 | 0.992 | 0.976 | 0.928 | 0.409 | 91.66 | 91.63 | 33.5 | 100 % | 100 % | 95 % |
|  | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) | 22 | 0.985 | 0.992 | 0.978 | 0.931 | 0.397 | 91.82 | 92.03 | 32.5 | 100 % | 100 % | 95 % |
|  | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L | 22 | 0.974 | 0.992 | 0.961 | 0.929 | 0.399 | 91.30 | 92.24 | 34.3 | 95 % | 95 % | 95 % |
|  | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L | 22 | 0.975 | 0.993 | 0.960 | 0.932 | 0.404 | 91.24 | 91.22 | 37.3 | 100 % | 91 % | 91 % |
| Receipt | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.957 | 0.952 | 0.964 | 0.802 | 0.691 | 90.29 | 89.68 | 17.3 | 100 % | 100 % | 64 % |
|  | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.972 | 0.960 | 0.984 | 0.816 | 0.693 | 91.57 | 91.73 | 12.1 | 100 % | 100 % | 91 % |
|  | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) | 22 | 0.955 | 0.954 | 0.960 | 0.789 | 0.670 | 90.33 | 90.99 | 12.9 | 95 % | 91 % | 73 % |
|  | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L | 22 | 0.959 | 0.960 | 0.960 | 0.804 | 0.689 | 90.85 | 90.45 | 11.1 | 95 % | 91 % | 86 % |
|  | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L | 22 | 0.976 | 0.971 | 0.981 | 0.817 | 0.690 | 92.11 | 91.88 | 10.9 | 100 % | 100 % | 86 % |
| HospBilling | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.987 | 0.978 | 0.996 | 0.951 | 0.688 | 93.40 | 93.38 | 9.7 | 100 % | 100 % | 95 % |
|  | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 | 22 | 0.989 | 0.979 | 1.000 | 0.937 | 0.702 | 93.68 | 93.69 | 9.1 | 100 % | 100 % | 100 % |
|  | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) | 22 | 0.989 | 0.978 | 1.000 | 0.930 | 0.695 | 93.67 | 93.64 | 9.3 | 100 % | 100 % | 100 % |
|  | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L | 22 | 0.989 | 0.978 | 1.000 | 0.930 | 0.698 | 93.61 | 93.59 | 8.7 | 100 % | 100 % | 100 % |
|  | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L | 22 | 0.989 | 0.979 | 1.000 | 0.928 | 0.694 | 93.65 | 93.71 | 8.8 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) |  | 0.962 | 0.981 | 0.950 | 0.904 | 0.513 | 90.50 | 90.67 | 32.1 | 97 % | 89 % | 81 % |
|  | gnn_v2b2: baseline hyperparameters + action model v1d_tree, details by v2b2 |  | 0.971 | 0.985 | 0.966 | 0.911 | 0.505 | 91.55 | 91.97 | 23.6 | 98 % | 98 % | 95 % |
|  | gnn_v2b2c: baseline hyperparameters + GNN v2b2c (GNN v2b2 judged on the full log) |  | 0.972 | 0.983 | 0.968 | 0.907 | 0.498 | 91.51 | 91.98 | 25.2 | 98 % | 98 % | 92 % |
|  | gnn_v2b2c_action: baseline hyperparameters + GNN v2b2 with only the action model judged on L |  | 0.957 | 0.984 | 0.949 | 0.910 | 0.503 | 91.02 | 91.84 | 24.5 | 95 % | 94 % | 93 % |
|  | gnn_v2b2c_detail: baseline hyperparameters + GNN v2b2 with only the detail model judged on L |  | 0.977 | 0.986 | 0.969 | 0.913 | 0.503 | 91.75 | 91.91 | 24.3 | 99 % | 97 % | 94 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
