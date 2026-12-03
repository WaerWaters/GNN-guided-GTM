| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.989 | 0.985 | 0.993 | 0.885 | 0.638 | 93.36 | 93.38 | 8.4 | 100 % | 95 % | 95 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.993 | 0.987 | 1.000 | 0.884 | 0.641 | 93.67 | 93.73 | 6.8 | 100 % | 100 % | 100 % |
| 2020-dd | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.991 | 0.984 | 0.998 | 0.897 | 0.655 | 93.50 | 93.25 | 7.1 | 100 % | 100 % | 100 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.991 | 0.985 | 0.998 | 0.893 | 0.663 | 93.67 | 93.59 | 6.4 | 100 % | 100 % | 100 % |
| 2013-op | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.980 | 0.971 | 0.988 | 0.963 | 0.818 | 95.60 | 93.91 | 1.9 | 100 % | 100 % | 100 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.983 | 0.977 | 0.989 | 0.963 | 0.818 | 95.90 | 93.60 | 1.6 | 100 % | 100 % | 100 % |
| 2020-ptc | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.988 | 0.999 | 0.908 | 0.595 | 93.14 | 93.00 | 19.0 | 100 % | 100 % | 100 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.995 | 0.990 | 1.000 | 0.914 | 0.555 | 93.17 | 93.16 | 10.2 | 100 % | 100 % | 100 % |
| RTF | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.968 | 0.947 | 0.990 | 0.990 | 0.860 | 94.12 | 92.60 | 4.1 | 100 % | 100 % | 91 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.957 | 0.949 | 0.966 | 0.985 | 0.838 | 93.14 | 92.97 | 5.4 | 100 % | 100 % | 68 % |
| 2020-id | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.953 | 0.989 | 0.925 | 0.920 | 0.578 | 90.71 | 90.68 | 32.3 | 95 % | 95 % | 45 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.952 | 0.990 | 0.918 | 0.915 | 0.537 | 90.48 | 89.84 | 18.0 | 100 % | 100 % | 32 % |
| 2020-pl | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.989 | 0.998 | 0.861 | 0.444 | 92.33 | 91.71 | 47.6 | 100 % | 100 % | 100 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.991 | 0.988 | 0.994 | 0.858 | 0.447 | 92.08 | 91.70 | 38.8 | 100 % | 100 % | 100 % |
| 2013-i | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.2 | 100 % | 100 % | 0 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.3 | 100 % | 100 % | 0 % |
| 2019 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.971 | 0.984 | 0.963 | 0.927 | 0.501 | 91.63 | 91.31 | 42.1 | 95 % | 95 % | 86 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.987 | 0.984 | 0.991 | 0.921 | 0.487 | 91.96 | 91.74 | 28.6 | 100 % | 100 % | 95 % |
| 2017 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 21 | 0.946 | 0.992 | 0.907 | 0.983 | 0.642 | 91.12 | 91.46 | 46.8 | 100 % | 76 % | 67 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.955 | 0.990 | 0.925 | 0.984 | 0.653 | 91.53 | 91.94 | 45.9 | 100 % | 86 % | 77 % |
| Average over all event logs | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.973 | 0.975 | 0.973 | 0.917 | 0.651 | 92.69 | 92.20 | 21.1 | 99 % | 96 % | 78 % |
|  | gnn_tree_t01: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) |  | 0.975 | 0.976 | 0.974 | 0.915 | 0.642 | 92.70 | 92.30 | 16.4 | 100 % | 99 % | 77 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
