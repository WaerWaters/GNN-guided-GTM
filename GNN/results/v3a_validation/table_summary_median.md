| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.984 | 0.988 | 0.983 | 0.933 | 0.425 | 91.43 | 91.83 | 26.8 | 95 % | 91 % | 86 % |
|  | gnn_v2_joint: GNN v2 + joint choice of action and details | 22 | 0.987 | 0.990 | 0.983 | 0.932 | 0.423 | 91.62 | 92.06 | 30.0 | 91 % | 91 % | 91 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.985 | 0.990 | 0.982 | 0.930 | 0.427 | 91.54 | 91.87 | 29.4 | 100 % | 100 % | 95 % |
|  | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log | 22 | 0.985 | 0.988 | 0.981 | 0.932 | 0.422 | 91.60 | 91.86 | 29.3 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.977 | 0.989 | 0.962 | 0.898 | 0.421 | 91.14 | 91.33 | 59.1 | 100 % | 100 % | 86 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.981 | 0.987 | 0.981 | 0.901 | 0.424 | 91.09 | 91.35 | 60.1 | 100 % | 100 % | 91 % |
| BPIC15_2f | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.981 | 0.994 | 0.968 | 0.930 | 0.392 | 91.54 | 91.18 | 32.9 | 95 % | 95 % | 95 % |
|  | gnn_v2_joint: GNN v2 + joint choice of action and details | 22 | 0.981 | 0.993 | 0.968 | 0.929 | 0.392 | 91.54 | 91.17 | 33.6 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.980 | 0.994 | 0.967 | 0.930 | 0.392 | 91.53 | 91.17 | 33.8 | 100 % | 100 % | 100 % |
|  | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log | 22 | 0.980 | 0.993 | 0.968 | 0.929 | 0.390 | 91.54 | 91.15 | 32.1 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.839 | 0.948 | 0.765 | 0.897 | 0.664 | 80.31 | 81.13 | 60.2 | 50 % | 36 % | 23 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.850 | 0.947 | 0.774 | 0.905 | 0.666 | 80.33 | 81.48 | 59.7 | 50 % | 41 % | 23 % |
| BPIC15_4f | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.971 | 0.994 | 0.950 | 0.940 | 0.408 | 91.11 | 91.42 | 21.6 | 100 % | 100 % | 100 % |
|  | gnn_v2_joint: GNN v2 + joint choice of action and details | 22 | 0.972 | 0.995 | 0.950 | 0.938 | 0.416 | 91.12 | 91.43 | 21.2 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.972 | 0.994 | 0.950 | 0.950 | 0.417 | 91.12 | 91.40 | 22.3 | 100 % | 100 % | 100 % |
|  | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log | 22 | 0.972 | 0.994 | 0.950 | 0.927 | 0.416 | 91.12 | 91.43 | 21.8 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.970 | 0.994 | 0.947 | 0.938 | 0.405 | 91.06 | 91.36 | 60.2 | 95 % | 82 % | 82 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.970 | 0.994 | 0.947 | 0.934 | 0.407 | 91.00 | 91.29 | 56.4 | 77 % | 73 % | 73 % |
| BPIC15_5f | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.990 | 0.993 | 0.989 | 0.934 | 0.404 | 91.98 | 92.08 | 33.2 | 100 % | 100 % | 100 % |
|  | gnn_v2_joint: GNN v2 + joint choice of action and details | 22 | 0.990 | 0.993 | 0.989 | 0.934 | 0.404 | 91.97 | 92.09 | 33.0 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.982 | 0.993 | 0.971 | 0.924 | 0.404 | 91.58 | 92.02 | 31.2 | 100 % | 100 % | 100 % |
|  | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log | 22 | 0.980 | 0.993 | 0.970 | 0.934 | 0.403 | 91.58 | 91.59 | 32.9 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.981 | 0.992 | 0.969 | 0.904 | 0.425 | 91.53 | 90.76 | 60.2 | 95 % | 95 % | 95 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.983 | 0.992 | 0.983 | 0.910 | 0.419 | 91.52 | 90.89 | 60.2 | 95 % | 91 % | 91 % |
| Receipt | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.969 | 0.958 | 0.984 | 0.796 | 0.664 | 90.98 | 92.22 | 11.7 | 100 % | 100 % | 86 % |
|  | gnn_v2_joint: GNN v2 + joint choice of action and details | 22 | 0.967 | 0.955 | 0.979 | 0.816 | 0.634 | 90.83 | 91.89 | 14.8 | 77 % | 77 % | 73 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.970 | 0.957 | 0.986 | 0.813 | 0.711 | 91.14 | 91.86 | 12.7 | 100 % | 100 % | 95 % |
|  | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log | 22 | 0.966 | 0.955 | 0.989 | 0.821 | 0.663 | 91.02 | 91.47 | 13.3 | 82 % | 77 % | 77 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.960 | 0.952 | 0.970 | 0.829 | 0.678 | 90.34 | 91.17 | 19.1 | 100 % | 100 % | 68 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.966 | 0.947 | 0.991 | 0.833 | 0.707 | 90.89 | 91.20 | 18.8 | 100 % | 100 % | 86 % |
| HospBilling | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.990 | 0.980 | 1.000 | 0.955 | 0.687 | 93.65 | 93.71 | 9.0 | 100 % | 100 % | 100 % |
|  | gnn_v2_joint: GNN v2 + joint choice of action and details | 22 | 0.989 | 0.978 | 1.000 | 0.951 | 0.657 | 93.44 | 93.56 | 7.0 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.990 | 0.981 | 1.000 | 0.955 | 0.684 | 93.55 | 93.65 | 11.0 | 100 % | 100 % | 100 % |
|  | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log | 22 | 0.989 | 0.979 | 1.000 | 0.953 | 0.687 | 93.62 | 93.71 | 10.8 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.989 | 0.978 | 1.000 | 0.956 | 0.694 | 93.52 | 93.50 | 11.9 | 100 % | 100 % | 91 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.990 | 0.980 | 1.000 | 0.954 | 0.696 | 93.69 | 93.56 | 14.0 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) |  | 0.981 | 0.984 | 0.979 | 0.915 | 0.497 | 91.78 | 92.07 | 22.5 | 98 % | 98 % | 95 % |
|  | gnn_v2_joint: GNN v2 + joint choice of action and details |  | 0.981 | 0.984 | 0.978 | 0.917 | 0.488 | 91.75 | 92.03 | 23.3 | 95 % | 95 % | 94 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log |  | 0.980 | 0.985 | 0.976 | 0.917 | 0.506 | 91.74 | 92.00 | 23.4 | 100 % | 100 % | 98 % |
|  | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log |  | 0.979 | 0.984 | 0.976 | 0.916 | 0.497 | 91.75 | 91.87 | 23.4 | 97 % | 96 % | 96 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.953 | 0.976 | 0.935 | 0.904 | 0.548 | 89.65 | 89.87 | 45.1 | 90 % | 86 % | 74 % |
|  | baseline_full: baseline + final choice on the full log |  | 0.957 | 0.975 | 0.946 | 0.906 | 0.553 | 89.75 | 89.96 | 44.9 | 87 % | 84 % | 77 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
