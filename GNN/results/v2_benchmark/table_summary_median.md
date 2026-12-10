| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.987 | 1.000 | 0.887 | 0.629 | 93.61 | 93.69 | 8.0 | 100 % | 100 % | 100 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.994 | 0.988 | 1.000 | 0.888 | 0.634 | 93.63 | 93.74 | 6.1 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.993 | 0.986 | 1.000 | 0.881 | 0.648 | 93.74 | 93.79 | 7.0 | 100 % | 100 % | 100 % |
| 2020-dd | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.992 | 0.986 | 0.997 | 0.890 | 0.659 | 93.63 | 93.85 | 7.1 | 100 % | 100 % | 100 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.993 | 0.987 | 0.997 | 0.896 | 0.652 | 93.70 | 93.88 | 5.2 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.993 | 0.986 | 1.000 | 0.887 | 0.682 | 93.86 | 93.95 | 6.0 | 100 % | 100 % | 100 % |
| 2013-op | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.983 | 0.975 | 0.990 | 0.964 | 0.818 | 95.84 | 94.04 | 1.8 | 100 % | 100 % | 100 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.983 | 0.978 | 0.988 | 0.963 | 0.818 | 95.93 | 93.59 | 1.5 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.970 | 0.958 | 0.984 | 0.963 | 0.818 | 94.97 | 93.79 | 1.5 | 100 % | 100 % | 100 % |
| 2020-ptc | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.995 | 0.990 | 1.000 | 0.916 | 0.565 | 93.10 | 93.08 | 16.1 | 100 % | 100 % | 100 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.995 | 0.991 | 1.000 | 0.916 | 0.541 | 93.16 | 93.13 | 10.8 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.995 | 0.989 | 1.000 | 0.900 | 0.578 | 93.23 | 93.12 | 9.0 | 100 % | 100 % | 100 % |
| RTF | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.973 | 0.948 | 1.000 | 0.990 | 0.871 | 94.65 | 92.47 | 3.2 | 100 % | 100 % | 91 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.972 | 0.948 | 1.000 | 0.990 | 0.854 | 93.48 | 92.49 | 3.4 | 100 % | 100 % | 73 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.974 | 0.949 | 1.000 | 0.990 | 0.854 | 94.59 | 93.84 | 3.2 | 100 % | 100 % | 86 % |
| 2020-id | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.942 | 0.989 | 0.897 | 0.925 | 0.565 | 90.00 | 89.69 | 35.3 | 91 % | 91 % | 41 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.951 | 0.990 | 0.915 | 0.922 | 0.530 | 90.51 | 89.88 | 16.8 | 100 % | 100 % | 50 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.987 | 0.987 | 0.988 | 0.920 | 0.620 | 92.59 | 92.11 | 15.6 | 95 % | 95 % | 91 % |
| 2020-pl | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.990 | 0.998 | 0.871 | 0.444 | 92.40 | 91.81 | 48.7 | 100 % | 100 % | 100 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.994 | 0.990 | 0.998 | 0.865 | 0.446 | 92.42 | 91.82 | 34.1 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.993 | 0.989 | 0.998 | 0.828 | 0.446 | 92.26 | 91.91 | 22.1 | 100 % | 100 % | 100 % |
| 2013-i | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.4 | 100 % | 100 % | 0 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.0 | 100 % | 100 % | 0 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.940 | 0.918 | 0.964 | 0.839 | 0.778 | 91.38 | 90.72 | 2.1 | 100 % | 100 % | 0 % |
| 2019 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.991 | 0.985 | 0.998 | 0.921 | 0.488 | 92.12 | 91.94 | 40.4 | 100 % | 100 % | 95 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.991 | 0.984 | 0.998 | 0.916 | 0.493 | 92.10 | 91.87 | 25.4 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.993 | 0.986 | 0.998 | 0.922 | 0.482 | 92.36 | 92.02 | 16.5 | 100 % | 100 % | 100 % |
| 2017 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.968 | 0.990 | 0.949 | 0.987 | 0.667 | 92.43 | 93.04 | 53.0 | 100 % | 82 % | 73 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.968 | 0.992 | 0.949 | 0.987 | 0.633 | 92.30 | 92.91 | 43.4 | 100 % | 59 % | 59 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.970 | 0.992 | 0.949 | 0.987 | 0.701 | 92.67 | 93.27 | 38.4 | 100 % | 86 % | 82 % |
| Average over all event logs | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.977 | 0.976 | 0.979 | 0.919 | 0.648 | 92.92 | 92.43 | 21.6 | 99 % | 97 % | 80 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) |  | 0.978 | 0.977 | 0.981 | 0.918 | 0.638 | 92.86 | 92.40 | 14.9 | 100 % | 96 % | 78 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) |  | 0.981 | 0.974 | 0.988 | 0.912 | 0.661 | 93.17 | 92.85 | 12.1 | 100 % | 98 % | 86 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
