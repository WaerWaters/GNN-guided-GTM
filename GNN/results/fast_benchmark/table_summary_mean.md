| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.994 | 0.988 | 1.000 | 0.886 | 0.641 | 93.70 | 93.76 | 8.4 | 100 % | 100 % | 100 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.994 | 0.987 | 1.000 | 0.887 | 0.627 | 93.60 | 93.70 | 6.9 | 100 % | 100 % | 100 % |
| 2020-dd | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.989 | 0.985 | 0.994 | 0.897 | 0.664 | 93.44 | 93.24 | 8.2 | 100 % | 100 % | 95 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.991 | 0.986 | 0.996 | 0.894 | 0.662 | 93.65 | 93.67 | 6.9 | 100 % | 100 % | 100 % |
| 2013-op | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.983 | 0.978 | 0.989 | 0.963 | 0.818 | 95.92 | 93.57 | 1.8 | 100 % | 100 % | 100 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.983 | 0.978 | 0.989 | 0.963 | 0.818 | 95.92 | 93.57 | 1.6 | 100 % | 100 % | 100 % |
| 2020-ptc | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.995 | 0.990 | 1.000 | 0.911 | 0.557 | 93.18 | 93.15 | 14.0 | 100 % | 100 % | 100 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.995 | 0.990 | 1.000 | 0.913 | 0.559 | 93.16 | 93.14 | 10.8 | 100 % | 100 % | 100 % |
| RTF | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.961 | 0.946 | 0.976 | 0.989 | 0.833 | 93.24 | 92.87 | 6.0 | 100 % | 95 % | 77 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.960 | 0.940 | 0.981 | 0.990 | 0.846 | 93.29 | 92.85 | 3.8 | 100 % | 95 % | 77 % |
| 2020-id | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.923 | 0.990 | 0.884 | 0.914 | 0.534 | 89.44 | 89.84 | 23.3 | 95 % | 95 % | 45 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.950 | 0.990 | 0.913 | 0.920 | 0.528 | 90.35 | 89.71 | 19.8 | 100 % | 100 % | 27 % |
| 2020-pl | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.990 | 0.987 | 0.993 | 0.856 | 0.449 | 92.02 | 91.68 | 45.6 | 100 % | 100 % | 100 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.992 | 0.988 | 0.996 | 0.868 | 0.450 | 92.17 | 91.76 | 41.1 | 100 % | 100 % | 100 % |
| 2013-i | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.9 | 100 % | 100 % | 0 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.4 | 100 % | 100 % | 0 % |
| 2019 | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.990 | 0.984 | 0.996 | 0.913 | 0.491 | 92.09 | 91.87 | 35.7 | 100 % | 100 % | 100 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.987 | 0.985 | 0.991 | 0.916 | 0.490 | 91.99 | 91.79 | 28.0 | 100 % | 100 % | 95 % |
| 2017 | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.932 | 0.992 | 0.882 | 0.985 | 0.641 | 90.33 | 90.52 | 55.7 | 100 % | 59 % | 50 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.937 | 0.991 | 0.891 | 0.983 | 0.633 | 90.44 | 90.66 | 48.6 | 100 % | 68 % | 55 % |
| Average over all event logs | gnn_v1: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) |  | 0.970 | 0.976 | 0.968 | 0.915 | 0.641 | 92.47 | 92.12 | 20.2 | 100 % | 95 % | 77 % |
|  | gnn_v1_fast: baseline hyperparameters + GNN v1, compiled (Numba) |  | 0.973 | 0.975 | 0.972 | 0.917 | 0.639 | 92.59 | 92.16 | 17.0 | 100 % | 96 % | 75 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
