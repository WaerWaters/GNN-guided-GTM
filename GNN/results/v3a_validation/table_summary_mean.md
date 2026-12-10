| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.940 | 0.988 | 0.928 | 0.924 | 0.424 | 89.98 | 91.48 | 27.7 | 95 % | 91 % | 86 % |
|  | gnn_v2_joint: GNN v2 + joint choice of action and details | 22 | 0.912 | 0.989 | 0.906 | 0.921 | 0.423 | 89.37 | 91.99 | 30.3 | 91 % | 91 % | 91 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.983 | 0.988 | 0.977 | 0.921 | 0.424 | 91.45 | 91.74 | 29.7 | 100 % | 100 % | 95 % |
|  | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log | 22 | 0.987 | 0.988 | 0.985 | 0.921 | 0.423 | 91.69 | 91.83 | 30.9 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.975 | 0.988 | 0.963 | 0.898 | 0.425 | 90.95 | 91.25 | 57.5 | 100 % | 100 % | 86 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.978 | 0.985 | 0.971 | 0.898 | 0.438 | 90.86 | 91.17 | 58.0 | 100 % | 100 % | 91 % |
| BPIC15_2f | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.947 | 0.993 | 0.933 | 0.928 | 0.394 | 90.45 | 91.61 | 35.1 | 95 % | 95 % | 95 % |
|  | gnn_v2_joint: GNN v2 + joint choice of action and details | 22 | 0.985 | 0.992 | 0.978 | 0.926 | 0.394 | 91.72 | 91.56 | 36.9 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.980 | 0.992 | 0.968 | 0.929 | 0.394 | 91.47 | 91.52 | 34.9 | 100 % | 100 % | 100 % |
|  | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log | 22 | 0.982 | 0.992 | 0.972 | 0.924 | 0.392 | 91.57 | 91.33 | 35.3 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.840 | 0.946 | 0.774 | 0.895 | 0.643 | 79.47 | 80.21 | 60.2 | 50 % | 36 % | 23 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.851 | 0.947 | 0.789 | 0.902 | 0.626 | 79.79 | 80.66 | 59.7 | 50 % | 41 % | 23 % |
| BPIC15_4f | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.974 | 0.993 | 0.955 | 0.942 | 0.411 | 91.23 | 91.47 | 24.9 | 100 % | 100 % | 100 % |
|  | gnn_v2_joint: GNN v2 + joint choice of action and details | 22 | 0.973 | 0.994 | 0.953 | 0.935 | 0.415 | 91.19 | 91.46 | 24.1 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.973 | 0.994 | 0.954 | 0.942 | 0.415 | 91.18 | 91.35 | 24.5 | 100 % | 100 % | 100 % |
|  | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log | 22 | 0.975 | 0.994 | 0.957 | 0.933 | 0.412 | 91.30 | 91.52 | 24.7 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.952 | 0.994 | 0.917 | 0.935 | 0.411 | 90.08 | 90.21 | 55.4 | 95 % | 82 % | 82 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.931 | 0.994 | 0.883 | 0.929 | 0.410 | 89.04 | 89.12 | 54.9 | 77 % | 73 % | 73 % |
| BPIC15_5f | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.985 | 0.992 | 0.980 | 0.930 | 0.408 | 91.76 | 91.89 | 35.5 | 100 % | 100 % | 100 % |
|  | gnn_v2_joint: GNN v2 + joint choice of action and details | 22 | 0.986 | 0.992 | 0.981 | 0.930 | 0.407 | 91.84 | 91.79 | 35.3 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.983 | 0.991 | 0.975 | 0.928 | 0.404 | 91.66 | 91.69 | 35.7 | 100 % | 100 % | 100 % |
|  | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log | 22 | 0.980 | 0.992 | 0.969 | 0.929 | 0.405 | 91.49 | 91.56 | 34.7 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.975 | 0.987 | 0.966 | 0.906 | 0.440 | 90.56 | 90.15 | 59.1 | 95 % | 95 % | 95 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.973 | 0.990 | 0.960 | 0.908 | 0.424 | 90.87 | 90.58 | 58.5 | 95 % | 91 % | 91 % |
| Receipt | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.971 | 0.960 | 0.982 | 0.797 | 0.679 | 91.40 | 91.69 | 14.1 | 100 % | 100 % | 86 % |
|  | gnn_v2_joint: GNN v2 + joint choice of action and details | 22 | 0.913 | 0.959 | 0.889 | 0.800 | 0.644 | 91.04 | 91.68 | 14.8 | 77 % | 77 % | 73 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.972 | 0.958 | 0.987 | 0.812 | 0.709 | 91.57 | 91.48 | 14.3 | 100 % | 100 % | 95 % |
|  | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log | 22 | 0.922 | 0.955 | 0.906 | 0.814 | 0.678 | 91.40 | 91.28 | 14.2 | 82 % | 77 % | 77 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.957 | 0.947 | 0.967 | 0.816 | 0.689 | 90.20 | 90.83 | 19.4 | 100 % | 100 % | 68 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.965 | 0.946 | 0.985 | 0.810 | 0.703 | 90.80 | 90.80 | 19.7 | 100 % | 100 % | 86 % |
| HospBilling | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.990 | 0.979 | 1.000 | 0.939 | 0.695 | 93.63 | 93.56 | 10.2 | 100 % | 100 % | 100 % |
|  | gnn_v2_joint: GNN v2 + joint choice of action and details | 22 | 0.989 | 0.978 | 1.000 | 0.921 | 0.662 | 93.49 | 93.58 | 7.5 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.990 | 0.980 | 1.000 | 0.930 | 0.688 | 93.53 | 93.44 | 11.1 | 100 % | 100 % | 100 % |
|  | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log | 22 | 0.989 | 0.978 | 1.000 | 0.925 | 0.692 | 93.63 | 93.67 | 11.0 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.985 | 0.977 | 0.994 | 0.953 | 0.692 | 93.26 | 93.34 | 11.8 | 100 % | 100 % | 91 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.988 | 0.979 | 0.997 | 0.952 | 0.696 | 93.52 | 93.34 | 15.0 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v2b2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) |  | 0.968 | 0.984 | 0.963 | 0.910 | 0.502 | 91.41 | 91.95 | 24.6 | 98 % | 98 % | 95 % |
|  | gnn_v2_joint: GNN v2 + joint choice of action and details |  | 0.960 | 0.984 | 0.951 | 0.906 | 0.491 | 91.44 | 92.01 | 24.8 | 95 % | 95 % | 94 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log |  | 0.980 | 0.984 | 0.977 | 0.910 | 0.506 | 91.81 | 91.87 | 25.0 | 100 % | 100 % | 98 % |
|  | gnn_v3a: GNN v3a: GNN v2 + joint choice + final choice on the full log |  | 0.972 | 0.983 | 0.965 | 0.908 | 0.500 | 91.85 | 91.87 | 25.1 | 97 % | 96 % | 96 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.948 | 0.973 | 0.930 | 0.900 | 0.550 | 89.09 | 89.33 | 43.9 | 90 % | 86 % | 74 % |
|  | baseline_full: baseline + final choice on the full log |  | 0.948 | 0.974 | 0.931 | 0.900 | 0.549 | 89.15 | 89.28 | 44.3 | 87 % | 84 % | 77 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
