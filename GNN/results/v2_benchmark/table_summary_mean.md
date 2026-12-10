| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.992 | 0.985 | 1.000 | 0.883 | 0.635 | 93.50 | 93.58 | 8.9 | 100 % | 100 % | 100 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.994 | 0.988 | 1.000 | 0.884 | 0.643 | 93.73 | 93.78 | 6.7 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.993 | 0.986 | 1.000 | 0.869 | 0.658 | 93.76 | 93.77 | 6.9 | 100 % | 100 % | 100 % |
| 2020-dd | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.990 | 0.982 | 0.998 | 0.882 | 0.671 | 93.54 | 93.34 | 8.2 | 100 % | 100 % | 100 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.992 | 0.987 | 0.998 | 0.894 | 0.662 | 93.70 | 93.48 | 6.0 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.992 | 0.985 | 0.999 | 0.873 | 0.673 | 93.85 | 93.76 | 6.8 | 100 % | 100 % | 100 % |
| 2013-op | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.979 | 0.971 | 0.988 | 0.963 | 0.818 | 95.55 | 93.88 | 1.9 | 100 % | 100 % | 100 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.983 | 0.978 | 0.989 | 0.963 | 0.818 | 95.93 | 93.58 | 1.5 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.975 | 0.969 | 0.980 | 0.962 | 0.816 | 95.21 | 93.83 | 1.9 | 100 % | 100 % | 100 % |
| 2020-ptc | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.989 | 0.999 | 0.909 | 0.578 | 93.12 | 93.00 | 17.4 | 100 % | 100 % | 100 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.995 | 0.990 | 1.000 | 0.915 | 0.557 | 93.19 | 93.17 | 11.3 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.995 | 0.989 | 1.000 | 0.881 | 0.572 | 93.23 | 93.17 | 9.6 | 100 % | 100 % | 100 % |
| RTF | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.969 | 0.949 | 0.990 | 0.990 | 0.859 | 94.19 | 92.70 | 4.1 | 100 % | 100 % | 91 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.960 | 0.945 | 0.976 | 0.991 | 0.844 | 93.31 | 92.90 | 3.8 | 100 % | 100 % | 73 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.970 | 0.942 | 1.000 | 0.986 | 0.845 | 93.91 | 93.61 | 3.3 | 100 % | 100 % | 86 % |
| 2020-id | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.907 | 0.988 | 0.873 | 0.922 | 0.580 | 89.80 | 90.22 | 36.0 | 91 % | 91 % | 41 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.954 | 0.990 | 0.921 | 0.914 | 0.541 | 90.62 | 89.83 | 17.4 | 100 % | 100 % | 50 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.969 | 0.988 | 0.957 | 0.901 | 0.606 | 91.76 | 90.95 | 17.4 | 95 % | 95 % | 91 % |
| 2020-pl | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.991 | 0.989 | 0.994 | 0.862 | 0.446 | 92.17 | 91.73 | 47.1 | 100 % | 100 % | 100 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.993 | 0.989 | 0.997 | 0.864 | 0.444 | 92.29 | 91.75 | 35.6 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.992 | 0.989 | 0.995 | 0.843 | 0.447 | 92.16 | 91.87 | 22.4 | 100 % | 100 % | 100 % |
| 2013-i | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.3 | 100 % | 100 % | 0 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.0 | 100 % | 100 % | 0 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.1 | 100 % | 100 % | 0 % |
| 2019 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.987 | 0.983 | 0.990 | 0.920 | 0.491 | 91.89 | 91.49 | 43.4 | 100 % | 100 % | 95 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.991 | 0.983 | 0.998 | 0.907 | 0.489 | 92.13 | 91.86 | 26.1 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.990 | 0.984 | 0.995 | 0.905 | 0.483 | 92.16 | 92.01 | 17.1 | 100 % | 100 % | 100 % |
| 2017 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.950 | 0.990 | 0.915 | 0.986 | 0.677 | 91.42 | 91.79 | 51.0 | 100 % | 82 % | 73 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) | 22 | 0.936 | 0.992 | 0.889 | 0.986 | 0.640 | 90.56 | 90.83 | 45.5 | 100 % | 59 % | 59 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.957 | 0.991 | 0.926 | 0.975 | 0.687 | 91.95 | 92.41 | 38.4 | 100 % | 86 % | 82 % |
| Average over all event logs | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.970 | 0.974 | 0.971 | 0.916 | 0.653 | 92.66 | 92.24 | 22.0 | 99 % | 97 % | 80 % |
|  | gnn_v1: baseline hyperparameters + GNN v1, compiled (Numba) |  | 0.974 | 0.976 | 0.973 | 0.916 | 0.642 | 92.68 | 92.19 | 15.6 | 100 % | 96 % | 78 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) |  | 0.977 | 0.974 | 0.982 | 0.903 | 0.657 | 92.94 | 92.61 | 12.6 | 100 % | 98 % | 86 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
