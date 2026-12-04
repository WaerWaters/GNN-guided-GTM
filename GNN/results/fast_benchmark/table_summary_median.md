| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.994 | 0.988 | 1.000 | 0.888 | 0.633 | 93.60 | 93.69 | 7.9 | 100 % | 100 % | 100 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.994 | 0.988 | 1.000 | 0.887 | 0.622 | 93.60 | 93.69 | 6.5 | 100 % | 100 % | 100 % |
| 2020-dd | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.993 | 0.988 | 0.997 | 0.898 | 0.644 | 93.68 | 93.88 | 7.0 | 100 % | 100 % | 95 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.992 | 0.987 | 0.997 | 0.896 | 0.654 | 93.73 | 93.91 | 5.9 | 100 % | 100 % | 100 % |
| 2013-op | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.983 | 0.978 | 0.988 | 0.963 | 0.818 | 95.93 | 93.59 | 1.8 | 100 % | 100 % | 100 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.983 | 0.978 | 0.988 | 0.963 | 0.818 | 95.93 | 93.59 | 1.6 | 100 % | 100 % | 100 % |
| 2020-ptc | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.995 | 0.990 | 1.000 | 0.915 | 0.540 | 93.14 | 93.15 | 13.6 | 100 % | 100 % | 100 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.995 | 0.990 | 1.000 | 0.915 | 0.540 | 93.12 | 93.11 | 10.3 | 100 % | 100 % | 100 % |
| RTF | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.973 | 0.949 | 1.000 | 0.990 | 0.825 | 93.64 | 92.63 | 5.8 | 100 % | 95 % | 77 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.972 | 0.946 | 1.000 | 0.990 | 0.861 | 93.92 | 92.49 | 3.9 | 100 % | 95 % | 77 % |
| 2020-id | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.942 | 0.990 | 0.897 | 0.919 | 0.526 | 89.96 | 89.71 | 21.5 | 95 % | 95 % | 45 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.942 | 0.991 | 0.897 | 0.925 | 0.519 | 89.90 | 89.65 | 19.5 | 100 % | 100 % | 27 % |
| 2020-pl | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.992 | 0.987 | 0.998 | 0.860 | 0.449 | 92.05 | 91.81 | 42.2 | 100 % | 100 % | 100 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.994 | 0.989 | 0.998 | 0.871 | 0.445 | 92.33 | 91.78 | 39.5 | 100 % | 100 % | 100 % |
| 2013-i | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.9 | 100 % | 100 % | 0 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.4 | 100 % | 100 % | 0 % |
| 2019 | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.991 | 0.985 | 0.998 | 0.920 | 0.494 | 92.17 | 92.03 | 34.8 | 100 % | 100 % | 100 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.992 | 0.985 | 0.998 | 0.919 | 0.489 | 92.23 | 91.98 | 28.4 | 100 % | 100 % | 95 % |
| 2017 | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.951 | 0.992 | 0.920 | 0.987 | 0.645 | 91.09 | 91.32 | 61.9 | 100 % | 59 % | 50 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.969 | 0.993 | 0.949 | 0.987 | 0.624 | 92.08 | 92.71 | 51.4 | 100 % | 68 % | 55 % |
| Average over all event logs | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) |  | 0.976 | 0.977 | 0.976 | 0.918 | 0.635 | 92.66 | 92.25 | 19.9 | 100 % | 95 % | 77 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) |  | 0.977 | 0.976 | 0.979 | 0.919 | 0.635 | 92.82 | 92.36 | 16.9 | 100 % | 96 % | 75 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
