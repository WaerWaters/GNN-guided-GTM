| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.993 | 0.986 | 1.000 | 0.888 | 0.627 | 93.51 | 93.61 | 8.8 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.993 | 0.985 | 1.000 | 0.878 | 0.653 | 93.68 | 93.58 | 9.4 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.993 | 0.986 | 1.000 | 0.877 | 0.668 | 93.85 | 93.82 | 7.7 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.993 | 0.987 | 1.000 | 0.862 | 0.649 | 93.78 | 93.77 | 7.4 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.993 | 0.986 | 1.000 | 0.876 | 0.678 | 93.94 | 93.88 | 8.6 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.993 | 0.986 | 1.000 | 0.873 | 0.676 | 93.87 | 93.82 | 8.1 | 100 % | 100 % | 100 % |
| 2020-dd | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.988 | 0.981 | 0.995 | 0.889 | 0.670 | 93.36 | 92.87 | 8.0 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.989 | 0.980 | 0.998 | 0.884 | 0.660 | 93.34 | 92.93 | 8.5 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.991 | 0.983 | 0.998 | 0.878 | 0.676 | 93.70 | 93.55 | 6.3 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.990 | 0.985 | 0.996 | 0.872 | 0.679 | 93.82 | 93.51 | 7.4 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.993 | 0.986 | 0.999 | 0.885 | 0.694 | 94.10 | 94.07 | 7.6 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.992 | 0.985 | 0.999 | 0.876 | 0.698 | 94.10 | 94.04 | 7.4 | 100 % | 100 % | 100 % |
| 2013-op | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.979 | 0.970 | 0.988 | 0.963 | 0.818 | 95.50 | 93.88 | 2.1 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.981 | 0.977 | 0.986 | 0.963 | 0.817 | 95.79 | 93.49 | 2.1 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.975 | 0.963 | 0.988 | 0.956 | 0.814 | 95.09 | 93.76 | 2.0 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.977 | 0.975 | 0.979 | 0.963 | 0.815 | 95.51 | 93.35 | 2.1 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.980 | 0.981 | 0.979 | 0.965 | 0.815 | 95.79 | 94.13 | 2.1 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.980 | 0.981 | 0.979 | 0.965 | 0.817 | 95.78 | 94.09 | 2.6 | 100 % | 100 % | 100 % |
| 2020-ptc | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.989 | 1.000 | 0.912 | 0.581 | 93.13 | 93.06 | 19.1 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.993 | 0.987 | 0.999 | 0.912 | 0.597 | 93.00 | 92.84 | 18.5 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.995 | 0.990 | 1.000 | 0.875 | 0.533 | 93.09 | 93.07 | 9.7 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.995 | 0.990 | 1.000 | 0.890 | 0.544 | 93.11 | 93.08 | 8.9 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.995 | 0.990 | 1.000 | 0.897 | 0.563 | 93.23 | 93.19 | 9.9 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.995 | 0.990 | 1.000 | 0.894 | 0.581 | 93.28 | 93.21 | 10.0 | 100 % | 100 % | 100 % |
| RTF | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.965 | 0.946 | 0.986 | 0.990 | 0.851 | 93.75 | 92.60 | 3.8 | 100 % | 100 % | 82 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.966 | 0.947 | 0.986 | 0.990 | 0.866 | 94.05 | 92.61 | 6.6 | 100 % | 100 % | 86 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.970 | 0.942 | 1.000 | 0.977 | 0.850 | 93.98 | 93.53 | 3.4 | 100 % | 100 % | 86 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.971 | 0.944 | 1.000 | 0.972 | 0.861 | 94.22 | 92.57 | 5.2 | 100 % | 100 % | 91 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.975 | 0.950 | 1.000 | 0.985 | 0.842 | 94.28 | 93.24 | 6.7 | 100 % | 100 % | 95 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.976 | 0.952 | 1.000 | 0.982 | 0.832 | 94.28 | 93.48 | 6.7 | 100 % | 100 % | 100 % |
| 2020-id | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.959 | 0.990 | 0.931 | 0.917 | 0.566 | 90.93 | 90.54 | 34.4 | 100 % | 100 % | 41 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.947 | 0.986 | 0.917 | 0.918 | 0.574 | 90.33 | 90.17 | 34.1 | 95 % | 95 % | 50 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.982 | 0.989 | 0.976 | 0.906 | 0.583 | 92.30 | 91.30 | 15.6 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.981 | 0.987 | 0.975 | 0.892 | 0.578 | 92.15 | 90.89 | 16.9 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.972 | 0.989 | 0.958 | 0.909 | 0.607 | 91.86 | 91.08 | 15.8 | 100 % | 100 % | 82 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.980 | 0.987 | 0.972 | 0.911 | 0.601 | 92.15 | 90.99 | 17.0 | 100 % | 100 % | 100 % |
| 2020-pl | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.990 | 0.998 | 0.872 | 0.446 | 92.38 | 91.77 | 51.8 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.993 | 0.988 | 0.998 | 0.866 | 0.451 | 92.19 | 91.59 | 52.4 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.991 | 0.988 | 0.993 | 0.847 | 0.448 | 92.09 | 91.92 | 24.0 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.993 | 0.988 | 0.998 | 0.846 | 0.450 | 92.19 | 91.82 | 26.5 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.993 | 0.988 | 0.998 | 0.850 | 0.454 | 92.22 | 91.87 | 25.6 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.993 | 0.989 | 0.997 | 0.846 | 0.449 | 92.25 | 91.85 | 26.1 | 100 % | 100 % | 100 % |
| 2013-i | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.5 | 100 % | 100 % | 0 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.974 | 0.969 | 0.979 | 0.957 | 0.787 | 94.62 | 90.28 | 3.2 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.4 | 100 % | 100 % | 0 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.974 | 0.969 | 0.979 | 0.959 | 0.779 | 94.44 | 90.11 | 2.9 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.974 | 0.969 | 0.979 | 0.959 | 0.778 | 94.41 | 90.07 | 2.8 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.974 | 0.969 | 0.979 | 0.959 | 0.778 | 94.41 | 90.07 | 3.3 | 100 % | 100 % | 100 % |
| 2019 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.972 | 0.983 | 0.971 | 0.926 | 0.498 | 92.05 | 91.89 | 40.9 | 95 % | 95 % | 95 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.958 | 0.982 | 0.947 | 0.926 | 0.499 | 91.44 | 91.17 | 63.2 | 91 % | 91 % | 86 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.987 | 0.982 | 0.993 | 0.910 | 0.482 | 91.93 | 92.02 | 18.8 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.990 | 0.983 | 0.997 | 0.909 | 0.488 | 92.11 | 91.99 | 48.2 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 20 | 0.992 | 0.987 | 0.997 | 0.896 | 0.482 | 92.27 | 92.00 | 42.2 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.992 | 0.986 | 0.998 | 0.894 | 0.488 | 92.34 | 92.08 | 45.0 | 100 % | 100 % | 100 % |
| 2017 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.948 | 0.990 | 0.911 | 0.983 | 0.654 | 91.17 | 91.50 | 51.7 | 100 % | 82 % | 68 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.952 | 0.990 | 0.917 | 0.980 | 0.626 | 91.28 | 91.64 | 63.8 | 100 % | 91 % | 64 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.949 | 0.992 | 0.911 | 0.976 | 0.654 | 91.32 | 91.68 | 37.5 | 100 % | 77 % | 68 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.962 | 0.991 | 0.936 | 0.982 | 0.700 | 92.29 | 92.80 | 60.9 | 100 % | 91 % | 91 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.965 | 0.993 | 0.940 | 0.982 | 0.690 | 92.42 | 92.95 | 61.1 | 100 % | 95 % | 91 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.960 | 0.992 | 0.930 | 0.974 | 0.678 | 92.05 | 92.52 | 61.2 | 100 % | 91 % | 82 % |
| Average over all event logs | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.973 | 0.974 | 0.974 | 0.918 | 0.649 | 92.72 | 92.24 | 22.3 | 100 % | 98 % | 79 % |
|  | baseline_full: baseline + final choice on the full log |  | 0.974 | 0.979 | 0.973 | 0.927 | 0.653 | 92.97 | 92.03 | 26.2 | 99 % | 98 % | 89 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) |  | 0.977 | 0.973 | 0.982 | 0.904 | 0.648 | 92.87 | 92.54 | 12.7 | 100 % | 98 % | 85 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log |  | 0.983 | 0.980 | 0.986 | 0.915 | 0.654 | 93.36 | 92.39 | 18.6 | 100 % | 99 % | 98 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations |  | 0.983 | 0.982 | 0.985 | 0.920 | 0.660 | 93.45 | 92.65 | 18.2 | 100 % | 100 % | 97 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model |  | 0.983 | 0.982 | 0.986 | 0.917 | 0.660 | 93.45 | 92.62 | 18.7 | 100 % | 99 % | 98 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
