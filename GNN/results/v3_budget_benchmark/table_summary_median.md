| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.987 | 1.000 | 0.887 | 0.626 | 93.56 | 93.67 | 8.5 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.993 | 0.987 | 1.000 | 0.888 | 0.638 | 93.55 | 93.68 | 9.1 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.993 | 0.986 | 1.000 | 0.876 | 0.634 | 93.67 | 93.74 | 6.4 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.993 | 0.986 | 1.000 | 0.876 | 0.650 | 93.76 | 93.79 | 7.4 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.993 | 0.986 | 1.000 | 0.876 | 0.708 | 94.10 | 93.97 | 9.6 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.993 | 0.986 | 1.000 | 0.876 | 0.703 | 94.13 | 94.00 | 9.6 | 100 % | 100 % | 100 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.993 | 0.986 | 1.000 | 0.876 | 0.707 | 94.12 | 94.00 | 8.9 | 100 % | 100 % | 100 % |
| 2020-dd | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.992 | 0.987 | 0.997 | 0.895 | 0.648 | 93.63 | 93.85 | 7.3 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.992 | 0.986 | 0.997 | 0.896 | 0.652 | 93.66 | 93.83 | 7.8 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.993 | 0.986 | 1.000 | 0.893 | 0.692 | 93.90 | 93.94 | 6.6 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.993 | 0.986 | 1.000 | 0.889 | 0.679 | 93.89 | 93.94 | 6.9 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.993 | 0.986 | 1.000 | 0.885 | 0.703 | 94.21 | 94.14 | 7.7 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.993 | 0.986 | 1.000 | 0.884 | 0.711 | 94.28 | 94.17 | 8.3 | 100 % | 100 % | 100 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.993 | 0.986 | 1.000 | 0.884 | 0.707 | 94.24 | 94.12 | 6.6 | 100 % | 100 % | 100 % |
| 2013-op | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.983 | 0.975 | 0.990 | 0.964 | 0.818 | 95.84 | 94.04 | 1.9 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.983 | 0.978 | 0.988 | 0.963 | 0.818 | 95.93 | 93.59 | 1.9 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.973 | 0.958 | 0.984 | 0.963 | 0.818 | 94.97 | 93.79 | 2.1 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.975 | 0.976 | 0.978 | 0.963 | 0.818 | 95.40 | 93.27 | 2.0 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.983 | 0.975 | 0.990 | 0.964 | 0.818 | 95.84 | 94.04 | 2.1 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.983 | 0.975 | 0.990 | 0.964 | 0.818 | 95.84 | 94.04 | 2.0 | 100 % | 100 % | 100 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.983 | 0.975 | 0.989 | 0.964 | 0.818 | 95.84 | 94.04 | 2.1 | 100 % | 100 % | 100 % |
| 2020-ptc | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.995 | 0.990 | 1.000 | 0.917 | 0.575 | 93.11 | 93.12 | 19.5 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.995 | 0.990 | 1.000 | 0.916 | 0.579 | 93.13 | 93.08 | 19.1 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.995 | 0.990 | 1.000 | 0.916 | 0.562 | 93.16 | 93.12 | 9.9 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.995 | 0.991 | 1.000 | 0.912 | 0.532 | 93.11 | 93.12 | 9.8 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.995 | 0.990 | 1.000 | 0.913 | 0.547 | 93.23 | 93.23 | 10.1 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.995 | 0.990 | 1.000 | 0.912 | 0.608 | 93.37 | 93.27 | 10.8 | 100 % | 100 % | 100 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.995 | 0.990 | 1.000 | 0.912 | 0.627 | 93.43 | 93.32 | 10.0 | 100 % | 100 % | 100 % |
| RTF | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.972 | 0.946 | 1.000 | 0.989 | 0.882 | 94.47 | 92.43 | 3.2 | 100 % | 100 % | 95 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.972 | 0.946 | 1.000 | 0.990 | 0.882 | 94.47 | 92.49 | 5.1 | 100 % | 100 % | 91 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.973 | 0.947 | 1.000 | 0.990 | 0.868 | 94.59 | 93.72 | 3.8 | 100 % | 100 % | 91 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.975 | 0.951 | 1.000 | 0.990 | 0.875 | 94.66 | 93.66 | 4.8 | 100 % | 100 % | 91 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.974 | 0.950 | 1.000 | 0.990 | 0.861 | 94.37 | 94.08 | 5.8 | 100 % | 100 % | 95 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.977 | 0.954 | 1.000 | 0.990 | 0.854 | 94.52 | 93.92 | 5.6 | 100 % | 100 % | 95 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.976 | 0.953 | 1.000 | 0.990 | 0.833 | 94.38 | 94.06 | 6.8 | 100 % | 100 % | 100 % |
| 2020-id | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.993 | 0.989 | 0.998 | 0.924 | 0.584 | 92.66 | 92.13 | 38.1 | 100 % | 100 % | 68 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.942 | 0.991 | 0.897 | 0.924 | 0.551 | 90.02 | 89.72 | 34.9 | 100 % | 100 % | 41 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.976 | 0.989 | 0.963 | 0.924 | 0.573 | 91.88 | 90.44 | 16.2 | 100 % | 100 % | 95 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.992 | 0.989 | 0.996 | 0.922 | 0.580 | 92.75 | 90.94 | 16.4 | 100 % | 100 % | 95 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.961 | 0.989 | 0.933 | 0.923 | 0.632 | 91.29 | 90.24 | 14.6 | 100 % | 100 % | 95 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.993 | 0.988 | 0.998 | 0.924 | 0.576 | 92.83 | 90.86 | 14.8 | 100 % | 100 % | 95 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.987 | 0.989 | 0.986 | 0.921 | 0.583 | 92.35 | 90.35 | 14.7 | 100 % | 100 % | 100 % |
| 2020-pl | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.995 | 0.991 | 0.998 | 0.865 | 0.439 | 92.41 | 91.81 | 52.7 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.995 | 0.991 | 0.998 | 0.870 | 0.440 | 92.43 | 91.81 | 51.0 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.992 | 0.987 | 0.998 | 0.827 | 0.452 | 92.12 | 91.96 | 24.3 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.993 | 0.986 | 0.999 | 0.836 | 0.451 | 92.01 | 91.91 | 27.6 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.993 | 0.986 | 0.998 | 0.836 | 0.453 | 92.11 | 91.95 | 24.9 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.993 | 0.987 | 0.998 | 0.841 | 0.453 | 92.14 | 91.91 | 24.8 | 100 % | 95 % | 95 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.995 | 0.991 | 0.998 | 0.847 | 0.445 | 92.47 | 91.93 | 25.8 | 100 % | 100 % | 100 % |
| 2013-i | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.6 | 100 % | 100 % | 0 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.976 | 0.974 | 0.979 | 0.957 | 0.793 | 95.00 | 90.44 | 2.8 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.940 | 0.918 | 0.964 | 0.839 | 0.778 | 91.38 | 90.72 | 2.4 | 100 % | 100 % | 0 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.976 | 0.974 | 0.979 | 0.960 | 0.778 | 94.65 | 90.09 | 2.6 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.976 | 0.974 | 0.979 | 0.960 | 0.778 | 94.65 | 90.09 | 2.5 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.976 | 0.974 | 0.979 | 0.960 | 0.778 | 94.65 | 90.09 | 2.6 | 100 % | 100 % | 100 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.976 | 0.974 | 0.979 | 0.960 | 0.778 | 94.65 | 90.09 | 2.9 | 100 % | 100 % | 100 % |
| 2019 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.991 | 0.985 | 0.998 | 0.919 | 0.487 | 92.22 | 91.87 | 40.1 | 100 % | 100 % | 86 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.991 | 0.984 | 0.998 | 0.922 | 0.497 | 92.07 | 91.92 | 43.5 | 100 % | 100 % | 95 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.992 | 0.986 | 0.998 | 0.906 | 0.481 | 92.30 | 91.96 | 18.4 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.992 | 0.986 | 0.998 | 0.873 | 0.479 | 92.32 | 91.98 | 22.9 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.993 | 0.987 | 0.998 | 0.918 | 0.478 | 92.36 | 92.03 | 19.7 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 20 | 0.993 | 0.988 | 0.998 | 0.926 | 0.494 | 92.36 | 92.02 | 20.4 | 100 % | 100 % | 100 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.993 | 0.988 | 0.998 | 0.925 | 0.493 | 92.41 | 92.07 | 46.7 | 100 % | 100 % | 100 % |
| 2017 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.936 | 0.993 | 0.891 | 0.988 | 0.617 | 89.96 | 89.72 | 52.4 | 100 % | 73 % | 45 % |
|  | baseline_full: baseline + final choice on the full log | 21 | 0.970 | 0.992 | 0.949 | 0.987 | 0.651 | 92.30 | 92.94 | 52.5 | 100 % | 81 % | 76 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.968 | 0.992 | 0.949 | 0.987 | 0.691 | 92.37 | 93.03 | 43.5 | 100 % | 82 % | 64 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.969 | 0.991 | 0.949 | 0.987 | 0.689 | 92.62 | 93.25 | 42.1 | 100 % | 86 % | 77 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.970 | 0.991 | 0.949 | 0.987 | 0.698 | 92.66 | 93.32 | 45.1 | 100 % | 91 % | 86 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.970 | 0.992 | 0.949 | 0.987 | 0.694 | 92.69 | 93.40 | 44.1 | 100 % | 95 % | 91 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.970 | 0.992 | 0.949 | 0.987 | 0.721 | 92.79 | 93.39 | 61.3 | 100 % | 91 % | 91 % |
| Average over all event logs | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.979 | 0.976 | 0.984 | 0.919 | 0.645 | 92.93 | 92.33 | 22.6 | 100 % | 97 % | 80 % |
|  | baseline_full: baseline + final choice on the full log |  | 0.981 | 0.982 | 0.981 | 0.931 | 0.650 | 93.26 | 92.35 | 22.8 | 100 % | 98 % | 90 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) |  | 0.980 | 0.974 | 0.986 | 0.912 | 0.655 | 93.04 | 92.64 | 13.4 | 100 % | 98 % | 85 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log |  | 0.985 | 0.982 | 0.990 | 0.921 | 0.653 | 93.52 | 92.59 | 14.2 | 100 % | 99 % | 96 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations |  | 0.983 | 0.982 | 0.985 | 0.925 | 0.667 | 93.48 | 92.71 | 14.2 | 100 % | 99 % | 98 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model |  | 0.987 | 0.982 | 0.991 | 0.926 | 0.669 | 93.68 | 92.77 | 14.3 | 100 % | 99 % | 98 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) |  | 0.986 | 0.983 | 0.990 | 0.927 | 0.671 | 93.67 | 92.74 | 18.6 | 100 % | 99 % | 99 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
