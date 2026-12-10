| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.993 | 0.985 | 1.000 | 0.880 | 0.646 | 93.56 | 93.48 | 9.1 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.993 | 0.986 | 1.000 | 0.885 | 0.648 | 93.61 | 93.57 | 9.4 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.993 | 0.986 | 1.000 | 0.861 | 0.635 | 93.72 | 93.74 | 7.3 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.993 | 0.986 | 1.000 | 0.864 | 0.656 | 93.81 | 93.80 | 7.8 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.993 | 0.987 | 1.000 | 0.878 | 0.690 | 94.01 | 93.94 | 9.8 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.993 | 0.986 | 1.000 | 0.875 | 0.705 | 94.09 | 93.96 | 9.7 | 100 % | 100 % | 100 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.993 | 0.986 | 1.000 | 0.870 | 0.692 | 94.04 | 93.93 | 9.1 | 100 % | 100 % | 100 % |
| 2020-dd | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.989 | 0.982 | 0.996 | 0.888 | 0.663 | 93.43 | 93.20 | 8.0 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.990 | 0.983 | 0.997 | 0.894 | 0.669 | 93.52 | 93.15 | 8.6 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.991 | 0.984 | 0.998 | 0.879 | 0.696 | 93.86 | 93.62 | 7.3 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.990 | 0.984 | 0.997 | 0.875 | 0.679 | 93.82 | 93.54 | 7.5 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.993 | 0.986 | 0.999 | 0.883 | 0.694 | 94.11 | 94.07 | 8.0 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.993 | 0.986 | 1.000 | 0.886 | 0.712 | 94.24 | 94.14 | 8.6 | 100 % | 100 % | 100 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.993 | 0.985 | 1.000 | 0.884 | 0.705 | 94.18 | 94.09 | 7.5 | 100 % | 100 % | 100 % |
| 2013-op | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.979 | 0.971 | 0.988 | 0.963 | 0.818 | 95.55 | 93.88 | 2.1 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.981 | 0.977 | 0.985 | 0.963 | 0.817 | 95.77 | 93.48 | 2.1 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.975 | 0.969 | 0.982 | 0.957 | 0.814 | 95.19 | 93.85 | 2.2 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.979 | 0.976 | 0.981 | 0.963 | 0.815 | 95.59 | 93.45 | 2.2 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.980 | 0.983 | 0.978 | 0.965 | 0.815 | 95.82 | 94.23 | 2.4 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.981 | 0.981 | 0.981 | 0.964 | 0.817 | 95.84 | 94.16 | 2.5 | 100 % | 100 % | 100 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.981 | 0.979 | 0.984 | 0.964 | 0.817 | 95.83 | 93.93 | 2.3 | 100 % | 100 % | 100 % |
| 2020-ptc | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.989 | 0.999 | 0.915 | 0.583 | 93.10 | 92.99 | 19.7 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.993 | 0.987 | 1.000 | 0.908 | 0.589 | 93.08 | 92.94 | 21.0 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.995 | 0.990 | 1.000 | 0.900 | 0.564 | 93.19 | 93.16 | 10.2 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.995 | 0.990 | 1.000 | 0.894 | 0.551 | 93.16 | 93.13 | 9.6 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.995 | 0.990 | 1.000 | 0.898 | 0.569 | 93.28 | 93.23 | 11.5 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.995 | 0.990 | 1.000 | 0.900 | 0.597 | 93.34 | 93.27 | 11.4 | 100 % | 100 % | 100 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.995 | 0.990 | 1.000 | 0.903 | 0.604 | 93.39 | 93.31 | 10.6 | 100 % | 100 % | 100 % |
| RTF | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.970 | 0.947 | 0.995 | 0.990 | 0.869 | 94.37 | 92.55 | 4.1 | 100 % | 100 % | 95 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.969 | 0.948 | 0.990 | 0.990 | 0.862 | 94.17 | 92.62 | 5.4 | 100 % | 100 % | 91 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.971 | 0.949 | 0.995 | 0.979 | 0.843 | 94.10 | 93.60 | 3.6 | 100 % | 100 % | 91 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.973 | 0.948 | 1.000 | 0.990 | 0.848 | 94.29 | 93.35 | 5.2 | 100 % | 100 % | 91 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.973 | 0.948 | 1.000 | 0.990 | 0.841 | 94.15 | 93.70 | 6.5 | 100 % | 100 % | 95 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.975 | 0.951 | 1.000 | 0.980 | 0.831 | 94.18 | 93.63 | 6.0 | 100 % | 100 % | 95 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.975 | 0.952 | 1.000 | 0.982 | 0.832 | 94.26 | 93.64 | 7.5 | 100 % | 100 % | 100 % |
| 2020-id | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.973 | 0.989 | 0.959 | 0.919 | 0.588 | 91.81 | 91.28 | 38.7 | 100 % | 100 % | 68 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.958 | 0.990 | 0.929 | 0.916 | 0.561 | 90.87 | 90.22 | 37.3 | 100 % | 100 % | 41 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.975 | 0.988 | 0.963 | 0.913 | 0.594 | 91.94 | 91.04 | 17.8 | 100 % | 100 % | 95 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.982 | 0.988 | 0.976 | 0.907 | 0.589 | 92.26 | 91.15 | 17.1 | 100 % | 100 % | 95 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.970 | 0.987 | 0.953 | 0.910 | 0.614 | 91.63 | 90.63 | 16.1 | 100 % | 100 % | 95 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.983 | 0.988 | 0.979 | 0.912 | 0.586 | 92.38 | 91.14 | 15.6 | 100 % | 100 % | 95 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.979 | 0.988 | 0.970 | 0.904 | 0.582 | 92.13 | 90.92 | 16.5 | 100 % | 100 % | 100 % |
| 2020-pl | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.990 | 0.998 | 0.862 | 0.441 | 92.38 | 91.81 | 50.7 | 100 % | 100 % | 100 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.994 | 0.990 | 0.998 | 0.863 | 0.444 | 92.37 | 91.81 | 50.4 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.991 | 0.989 | 0.993 | 0.837 | 0.451 | 92.09 | 91.89 | 25.3 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.992 | 0.987 | 0.997 | 0.839 | 0.450 | 92.12 | 91.86 | 27.5 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.992 | 0.988 | 0.996 | 0.843 | 0.453 | 92.17 | 91.93 | 26.7 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.985 | 0.988 | 0.983 | 0.847 | 0.451 | 91.80 | 91.88 | 25.7 | 100 % | 95 % | 95 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.991 | 0.989 | 0.993 | 0.849 | 0.450 | 92.15 | 91.82 | 26.1 | 100 % | 100 % | 100 % |
| 2013-i | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.6 | 100 % | 100 % | 0 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.974 | 0.969 | 0.979 | 0.957 | 0.787 | 94.62 | 90.28 | 2.8 | 100 % | 100 % | 100 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.940 | 0.918 | 0.964 | 0.839 | 0.778 | 91.38 | 90.72 | 2.4 | 100 % | 100 % | 0 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.974 | 0.969 | 0.979 | 0.959 | 0.778 | 94.43 | 90.09 | 2.6 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.974 | 0.969 | 0.979 | 0.959 | 0.778 | 94.41 | 90.07 | 2.5 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.974 | 0.969 | 0.979 | 0.959 | 0.778 | 94.41 | 90.07 | 3.4 | 100 % | 100 % | 100 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.974 | 0.969 | 0.979 | 0.959 | 0.778 | 94.41 | 90.07 | 3.5 | 100 % | 100 % | 100 % |
| 2019 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.981 | 0.984 | 0.979 | 0.918 | 0.486 | 91.63 | 91.38 | 42.6 | 100 % | 100 % | 86 % |
|  | baseline_full: baseline + final choice on the full log | 22 | 0.984 | 0.980 | 0.989 | 0.920 | 0.496 | 91.65 | 91.64 | 45.3 | 100 % | 100 % | 95 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.990 | 0.985 | 0.996 | 0.902 | 0.484 | 92.17 | 91.98 | 19.5 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.991 | 0.984 | 0.997 | 0.887 | 0.480 | 92.19 | 92.04 | 22.9 | 100 % | 100 % | 100 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.989 | 0.987 | 0.991 | 0.900 | 0.483 | 92.11 | 92.12 | 21.2 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 20 | 0.990 | 0.986 | 0.995 | 0.903 | 0.489 | 92.18 | 92.03 | 22.0 | 100 % | 100 % | 100 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.992 | 0.986 | 0.997 | 0.911 | 0.489 | 92.28 | 92.03 | 46.8 | 100 % | 100 % | 100 % |
| 2017 | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.935 | 0.991 | 0.887 | 0.983 | 0.621 | 90.30 | 90.46 | 51.8 | 100 % | 73 % | 45 % |
|  | baseline_full: baseline + final choice on the full log | 21 | 0.953 | 0.992 | 0.918 | 0.984 | 0.646 | 91.48 | 91.87 | 53.6 | 100 % | 81 % | 76 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) | 22 | 0.948 | 0.991 | 0.910 | 0.976 | 0.671 | 91.31 | 91.64 | 41.9 | 100 % | 82 % | 64 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.954 | 0.991 | 0.922 | 0.974 | 0.684 | 91.78 | 92.21 | 42.9 | 100 % | 86 % | 77 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.961 | 0.991 | 0.933 | 0.977 | 0.693 | 92.16 | 92.67 | 46.0 | 100 % | 91 % | 86 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.965 | 0.992 | 0.940 | 0.986 | 0.699 | 92.41 | 92.97 | 44.5 | 100 % | 95 % | 91 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.963 | 0.992 | 0.936 | 0.982 | 0.702 | 92.37 | 92.88 | 60.9 | 100 % | 91 % | 91 % |
| Average over all event logs | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.975 | 0.975 | 0.977 | 0.916 | 0.649 | 92.75 | 92.17 | 22.9 | 100 % | 97 % | 80 % |
|  | baseline_full: baseline + final choice on the full log |  | 0.979 | 0.980 | 0.979 | 0.928 | 0.652 | 93.11 | 92.16 | 23.6 | 100 % | 98 % | 90 % |
|  | gnn_v2: baseline hyperparameters + GNN v2 (gnn_v2b2: action model v1d_tree, details by v2b2) |  | 0.977 | 0.975 | 0.980 | 0.904 | 0.653 | 92.90 | 92.52 | 13.8 | 100 % | 98 % | 85 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log |  | 0.982 | 0.980 | 0.985 | 0.915 | 0.653 | 93.35 | 92.46 | 14.5 | 100 % | 99 % | 96 % |
|  | gnn_v3c_k2: GNN v2 + A, always two mutations |  | 0.982 | 0.982 | 0.983 | 0.920 | 0.663 | 93.39 | 92.66 | 15.1 | 100 % | 99 % | 98 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model |  | 0.983 | 0.982 | 0.986 | 0.921 | 0.666 | 93.49 | 92.72 | 14.9 | 100 % | 99 % | 98 % |
|  | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) |  | 0.983 | 0.982 | 0.986 | 0.921 | 0.665 | 93.50 | 92.66 | 19.1 | 100 % | 99 % | 99 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
