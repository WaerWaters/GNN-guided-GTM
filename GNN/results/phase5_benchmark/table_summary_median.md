| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.993 | 0.987 | 1.000 | 0.890 | 0.625 | 93.54 | 93.65 | 7.9 | 100 % | 95 % | 95 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.994 | 0.988 | 1.000 | 0.887 | 0.630 | 93.63 | 93.71 | 6.3 | 100 % | 100 % | 100 % |
| 2020-dd | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.992 | 0.986 | 0.997 | 0.896 | 0.650 | 93.61 | 93.73 | 6.7 | 100 % | 100 % | 100 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.992 | 0.987 | 0.997 | 0.896 | 0.654 | 93.69 | 93.88 | 5.9 | 100 % | 100 % | 100 % |
| 2013-op | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.983 | 0.975 | 0.990 | 0.964 | 0.818 | 95.84 | 94.04 | 1.8 | 100 % | 100 % | 100 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.983 | 0.978 | 0.988 | 0.963 | 0.818 | 95.93 | 93.59 | 1.5 | 100 % | 100 % | 100 % |
| 2020-ptc | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.995 | 0.990 | 1.000 | 0.915 | 0.586 | 93.15 | 93.13 | 18.5 | 100 % | 100 % | 100 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.995 | 0.991 | 1.000 | 0.916 | 0.538 | 93.14 | 93.14 | 9.9 | 100 % | 100 % | 100 % |
| RTF | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.972 | 0.947 | 1.000 | 0.990 | 0.882 | 94.46 | 92.47 | 4.0 | 100 % | 100 % | 91 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.971 | 0.947 | 1.000 | 0.990 | 0.846 | 93.43 | 92.75 | 5.0 | 100 % | 100 % | 68 % |
| 2020-id | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.942 | 0.989 | 0.897 | 0.923 | 0.554 | 90.05 | 89.73 | 30.0 | 95 % | 95 % | 45 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.942 | 0.990 | 0.897 | 0.922 | 0.537 | 89.94 | 89.70 | 16.2 | 100 % | 100 % | 32 % |
| 2020-pl | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.990 | 0.998 | 0.864 | 0.439 | 92.37 | 91.74 | 47.6 | 100 % | 100 % | 100 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.993 | 0.989 | 0.998 | 0.865 | 0.448 | 92.24 | 91.80 | 36.2 | 100 % | 100 % | 100 % |
| 2013-i | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.2 | 100 % | 100 % | 0 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.3 | 100 % | 100 % | 0 % |
| 2019 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.991 | 0.986 | 0.998 | 0.935 | 0.497 | 92.20 | 91.89 | 40.9 | 95 % | 95 % | 86 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.991 | 0.984 | 0.998 | 0.918 | 0.483 | 92.20 | 91.92 | 28.3 | 100 % | 100 % | 95 % |
| 2017 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 21 | 0.970 | 0.993 | 0.949 | 0.987 | 0.642 | 92.31 | 92.93 | 45.3 | 100 % | 76 % | 67 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.970 | 0.992 | 0.949 | 0.987 | 0.646 | 92.36 | 93.00 | 42.5 | 100 % | 86 % | 77 % |
| Average over all event logs | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.977 | 0.976 | 0.979 | 0.920 | 0.647 | 92.89 | 92.40 | 20.5 | 99 % | 96 % | 78 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) |  | 0.977 | 0.976 | 0.979 | 0.918 | 0.638 | 92.79 | 92.42 | 15.4 | 100 % | 99 % | 77 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
