| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.993 | 0.986 | 1.000 | 0.888 | 0.629 | 93.56 | 93.65 | 8.0 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.993 | 0.986 | 1.000 | 0.885 | 0.629 | 93.57 | 93.65 | 8.5 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.993 | 0.986 | 1.000 | 0.883 | 0.674 | 93.86 | 93.83 | 7.5 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.993 | 0.986 | 1.000 | 0.876 | 0.647 | 93.76 | 93.78 | 7.2 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.993 | 0.986 | 1.000 | 0.876 | 0.700 | 93.99 | 93.94 | 8.0 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.993 | 0.986 | 1.000 | 0.876 | 0.683 | 93.95 | 93.88 | 8.1 | 100 % | 100 % | 100 % |
| 2020-dd | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.992 | 0.986 | 0.997 | 0.895 | 0.655 | 93.67 | 93.44 | 7.2 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.990 | 0.984 | 0.997 | 0.895 | 0.655 | 93.35 | 93.47 | 7.6 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.992 | 0.986 | 1.000 | 0.886 | 0.657 | 93.72 | 93.90 | 6.1 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.992 | 0.986 | 1.000 | 0.887 | 0.676 | 93.79 | 93.89 | 6.7 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.993 | 0.986 | 1.000 | 0.884 | 0.700 | 94.16 | 94.10 | 7.0 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.992 | 0.985 | 1.000 | 0.883 | 0.719 | 94.28 | 94.15 | 6.7 | 100 % | 100 % | 100 % |
| 2013-op | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.983 | 0.975 | 0.990 | 0.964 | 0.818 | 95.84 | 94.04 | 1.9 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.983 | 0.978 | 0.988 | 0.963 | 0.818 | 95.93 | 93.59 | 2.1 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.975 | 0.958 | 0.987 | 0.963 | 0.818 | 94.89 | 93.79 | 1.9 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.975 | 0.976 | 0.976 | 0.963 | 0.818 | 95.40 | 93.27 | 1.9 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.983 | 0.975 | 0.990 | 0.964 | 0.818 | 95.84 | 94.04 | 2.0 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.983 | 0.975 | 0.990 | 0.964 | 0.818 | 95.84 | 94.04 | 2.2 | 100 % | 100 % | 100 % |
| 2020-ptc | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.995 | 0.990 | 1.000 | 0.917 | 0.561 | 93.09 | 93.10 | 17.8 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.994 | 0.988 | 1.000 | 0.917 | 0.600 | 93.01 | 92.94 | 17.8 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.995 | 0.991 | 1.000 | 0.884 | 0.510 | 93.02 | 93.03 | 9.0 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.995 | 0.989 | 1.000 | 0.905 | 0.524 | 93.07 | 93.07 | 8.7 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.995 | 0.990 | 1.000 | 0.915 | 0.538 | 93.18 | 93.18 | 9.3 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.995 | 0.990 | 1.000 | 0.912 | 0.578 | 93.23 | 93.17 | 9.8 | 100 % | 100 % | 100 % |
| RTF | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.972 | 0.948 | 1.000 | 0.990 | 0.871 | 94.47 | 92.44 | 3.2 | 100 % | 100 % | 82 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.972 | 0.946 | 1.000 | 0.990 | 0.882 | 94.47 | 92.46 | 5.4 | 100 % | 100 % | 86 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.972 | 0.946 | 1.000 | 0.989 | 0.882 | 94.66 | 93.78 | 3.7 | 100 % | 100 % | 86 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.973 | 0.948 | 1.000 | 0.989 | 0.882 | 94.73 | 92.44 | 4.7 | 100 % | 100 % | 91 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.975 | 0.951 | 1.000 | 0.990 | 0.853 | 94.59 | 93.13 | 6.6 | 100 % | 100 % | 95 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.976 | 0.953 | 1.000 | 0.990 | 0.829 | 94.49 | 93.82 | 6.4 | 100 % | 100 % | 100 % |
| 2020-id | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.942 | 0.990 | 0.897 | 0.925 | 0.547 | 89.98 | 89.71 | 32.9 | 100 % | 100 % | 41 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.950 | 0.989 | 0.915 | 0.922 | 0.553 | 90.37 | 89.73 | 32.6 | 95 % | 95 % | 50 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.989 | 0.989 | 0.989 | 0.921 | 0.584 | 92.68 | 91.55 | 14.5 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.990 | 0.989 | 0.998 | 0.906 | 0.577 | 92.76 | 90.11 | 16.3 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.971 | 0.989 | 0.954 | 0.922 | 0.613 | 91.82 | 90.29 | 14.7 | 100 % | 100 % | 82 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.984 | 0.987 | 0.979 | 0.925 | 0.607 | 92.31 | 90.44 | 17.3 | 100 % | 100 % | 100 % |
| 2020-pl | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.991 | 0.998 | 0.871 | 0.442 | 92.42 | 91.80 | 53.4 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.994 | 0.990 | 0.998 | 0.868 | 0.440 | 92.40 | 91.81 | 51.9 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.993 | 0.987 | 0.998 | 0.846 | 0.449 | 92.06 | 91.93 | 22.7 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.994 | 0.988 | 0.998 | 0.832 | 0.446 | 92.22 | 91.88 | 25.3 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.994 | 0.987 | 0.998 | 0.848 | 0.455 | 92.15 | 91.90 | 24.4 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.994 | 0.990 | 0.998 | 0.840 | 0.448 | 92.46 | 91.90 | 25.1 | 100 % | 100 % | 100 % |
| 2013-i | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.6 | 100 % | 100 % | 0 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.976 | 0.974 | 0.979 | 0.957 | 0.793 | 95.00 | 90.44 | 3.3 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.940 | 0.918 | 0.964 | 0.839 | 0.778 | 91.38 | 90.72 | 2.3 | 100 % | 100 % | 0 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.976 | 0.974 | 0.979 | 0.960 | 0.778 | 94.65 | 90.09 | 2.9 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.976 | 0.974 | 0.979 | 0.960 | 0.778 | 94.65 | 90.09 | 2.8 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.976 | 0.974 | 0.979 | 0.960 | 0.778 | 94.65 | 90.09 | 2.8 | 100 % | 100 % | 100 % |
| 2019 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.992 | 0.985 | 0.998 | 0.929 | 0.494 | 92.28 | 91.97 | 39.9 | 95 % | 95 % | 95 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.991 | 0.984 | 0.998 | 0.931 | 0.494 | 92.14 | 91.89 | 63.5 | 91 % | 91 % | 86 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.991 | 0.984 | 0.998 | 0.930 | 0.479 | 92.16 | 92.01 | 17.9 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.992 | 0.986 | 0.998 | 0.924 | 0.484 | 92.36 | 92.00 | 46.0 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 20 | 0.993 | 0.987 | 0.998 | 0.902 | 0.479 | 92.36 | 91.99 | 42.6 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.993 | 0.988 | 0.998 | 0.902 | 0.489 | 92.38 | 92.07 | 45.6 | 100 % | 100 % | 100 % |
| 2017 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.969 | 0.992 | 0.949 | 0.987 | 0.673 | 92.26 | 92.89 | 52.1 | 100 % | 82 % | 68 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.969 | 0.993 | 0.949 | 0.987 | 0.613 | 92.19 | 92.84 | 63.6 | 100 % | 91 % | 64 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.969 | 0.993 | 0.949 | 0.987 | 0.632 | 92.51 | 93.13 | 36.5 | 100 % | 77 % | 68 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.970 | 0.991 | 0.949 | 0.987 | 0.718 | 92.75 | 93.33 | 61.8 | 100 % | 91 % | 91 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.970 | 0.993 | 0.949 | 0.987 | 0.704 | 92.77 | 93.37 | 61.5 | 100 % | 95 % | 91 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.970 | 0.992 | 0.949 | 0.987 | 0.681 | 92.67 | 93.33 | 62.0 | 100 % | 91 % | 82 % |
| Average over all event logs | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.977 | 0.976 | 0.979 | 0.920 | 0.647 | 92.90 | 92.38 | 21.9 | 100 % | 98 % | 79 % |
|  | baseline_full: baseline + final choice on the full log |  | 0.981 | 0.981 | 0.983 | 0.931 | 0.648 | 93.24 | 92.28 | 25.6 | 99 % | 98 % | 89 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) |  | 0.981 | 0.974 | 0.989 | 0.913 | 0.646 | 93.10 | 92.77 | 12.2 | 100 % | 98 % | 85 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log |  | 0.985 | 0.981 | 0.990 | 0.923 | 0.655 | 93.55 | 92.39 | 18.2 | 100 % | 99 % | 98 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations |  | 0.984 | 0.982 | 0.987 | 0.925 | 0.664 | 93.55 | 92.60 | 17.9 | 100 % | 100 % | 97 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model |  | 0.986 | 0.982 | 0.989 | 0.924 | 0.663 | 93.63 | 92.69 | 18.6 | 100 % | 99 % | 98 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
