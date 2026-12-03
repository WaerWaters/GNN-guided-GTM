| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | original: BO on the paper's 3 logs | 22 | 0.992 | 0.984 | 1.000 | 0.885 | 0.635 | 93.47 | 93.61 | 17.4 | 100 % | 100 % | 95 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.993 | 0.985 | 1.000 | 0.886 | 0.639 | 93.53 | 93.68 | 11.4 | 100 % | 100 % | 100 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.993 | 0.986 | 1.000 | 0.886 | 0.634 | 93.55 | 93.64 | 10.3 | 100 % | 100 % | 100 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.994 | 0.988 | 1.000 | 0.888 | 0.633 | 93.60 | 93.69 | 7.9 | 100 % | 100 % | 100 % |
| 2020-dd | original: BO on the paper's 3 logs | 22 | 0.989 | 0.980 | 0.997 | 0.896 | 0.658 | 93.32 | 93.67 | 14.3 | 100 % | 91 % | 86 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.991 | 0.984 | 0.997 | 0.886 | 0.628 | 93.57 | 93.82 | 10.9 | 100 % | 100 % | 100 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.992 | 0.986 | 0.997 | 0.897 | 0.657 | 93.68 | 93.86 | 8.4 | 100 % | 100 % | 100 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.993 | 0.988 | 0.997 | 0.898 | 0.644 | 93.68 | 93.88 | 7.0 | 100 % | 100 % | 95 % |
| 2013-op | original: BO on the paper's 3 logs | 22 | 0.980 | 0.983 | 0.978 | 0.962 | 0.800 | 95.40 | 92.15 | 2.0 | 100 % | 100 % | 100 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.983 | 0.974 | 0.994 | 0.960 | 0.800 | 95.78 | 93.33 | 1.8 | 100 % | 100 % | 91 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.983 | 0.975 | 0.990 | 0.964 | 0.818 | 95.84 | 94.04 | 2.1 | 100 % | 100 % | 100 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.983 | 0.978 | 0.988 | 0.963 | 0.818 | 95.93 | 93.59 | 1.8 | 100 % | 100 % | 100 % |
| 2020-ptc | original: BO on the paper's 3 logs | 22 | 0.993 | 0.986 | 1.000 | 0.918 | 0.562 | 92.81 | 92.84 | 44.1 | 100 % | 100 % | 100 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.994 | 0.987 | 1.000 | 0.912 | 0.525 | 92.93 | 92.95 | 24.1 | 100 % | 100 % | 100 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.989 | 1.000 | 0.917 | 0.567 | 93.11 | 93.04 | 21.5 | 100 % | 100 % | 100 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.995 | 0.990 | 1.000 | 0.915 | 0.540 | 93.14 | 93.15 | 13.6 | 100 % | 100 % | 100 % |
| RTF | original: BO on the paper's 3 logs | 22 | 0.967 | 0.935 | 0.999 | 0.989 | 0.792 | 92.97 | 92.16 | 7.4 | 100 % | 100 % | 55 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.931 | 0.918 | 0.996 | 0.989 | 0.798 | 90.55 | 91.67 | 7.3 | 100 % | 100 % | 32 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.972 | 0.946 | 1.000 | 0.990 | 0.882 | 94.47 | 92.49 | 4.5 | 100 % | 100 % | 82 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.973 | 0.949 | 1.000 | 0.990 | 0.825 | 93.64 | 92.63 | 5.8 | 100 % | 95 % | 77 % |
| 2020-id | original: BO on the paper's 3 logs | 22 | 0.709 | 0.942 | 0.570 | 0.900 | 0.642 | 79.38 | 76.41 | 60.0 | 32 % | 27 % | 14 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.982 | 0.971 | 0.998 | 0.876 | 0.564 | 91.06 | 90.52 | 60.0 | 91 % | 91 % | 86 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.951 | 0.990 | 0.915 | 0.918 | 0.544 | 90.55 | 89.82 | 39.0 | 100 % | 100 % | 50 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.942 | 0.990 | 0.897 | 0.919 | 0.526 | 89.96 | 89.71 | 21.5 | 95 % | 95 % | 45 % |
| 2020-pl | original: BO on the paper's 3 logs | 22 | 0.710 | 0.929 | 0.568 | 0.881 | 0.608 | 72.60 | 70.54 | 60.1 | 36 % | 27 % | 5 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.961 | 0.926 | 0.998 | 0.870 | 0.567 | 86.81 | 87.13 | 60.1 | 100 % | 100 % | 86 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.995 | 0.991 | 0.998 | 0.866 | 0.446 | 92.39 | 91.76 | 60.2 | 100 % | 100 % | 100 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.992 | 0.987 | 0.998 | 0.860 | 0.449 | 92.05 | 91.81 | 42.2 | 100 % | 100 % | 100 % |
| 2013-i | original: BO on the paper's 3 logs | 22 | 0.976 | 0.974 | 0.979 | 0.957 | 0.793 | 95.00 | 95.07 | 43.4 | 100 % | 100 % | 95 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.976 | 0.974 | 0.979 | 0.960 | 0.778 | 94.65 | 94.71 | 38.9 | 100 % | 100 % | 100 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.7 | 100 % | 100 % | 0 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.9 | 100 % | 100 % | 0 % |
| 2019 | original: BO on the paper's 3 logs | 18 | 0.716 | 0.945 | 0.582 | 0.890 | 0.602 | 79.31 | 75.16 | 60.0 | 33 % | 17 % | 6 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.987 | 0.975 | 1.000 | 0.829 | 0.488 | 91.29 | 90.93 | 60.0 | 95 % | 95 % | 95 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 21 | 0.992 | 0.984 | 0.998 | 0.921 | 0.500 | 92.17 | 91.88 | 51.5 | 95 % | 95 % | 95 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.991 | 0.985 | 0.998 | 0.920 | 0.494 | 92.17 | 92.03 | 34.8 | 100 % | 100 % | 100 % |
| 2017 | original: BO on the paper's 3 logs | 22 | 0.878 | 0.969 | 0.803 | 0.988 | 0.669 | 85.62 | 85.56 | 60.0 | 91 % | 9 % | 5 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.966 | 0.989 | 0.949 | 0.988 | 0.660 | 91.81 | 91.27 | 60.0 | 100 % | 68 % | 59 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.966 | 0.990 | 0.949 | 0.987 | 0.634 | 92.11 | 92.76 | 62.3 | 100 % | 77 % | 55 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.951 | 0.992 | 0.920 | 0.987 | 0.645 | 91.09 | 91.32 | 61.9 | 100 % | 59 % | 50 % |
| Average over all event logs | original: BO on the paper's 3 logs |  | 0.891 | 0.963 | 0.848 | 0.927 | 0.676 | 87.99 | 86.72 | 36.9 | 79 % | 67 % | 56 % |
|  | original_gnn: BO on the paper's 3 logs |  | 0.976 | 0.968 | 0.991 | 0.916 | 0.645 | 92.20 | 92.00 | 33.5 | 99 % | 95 % | 85 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.978 | 0.976 | 0.981 | 0.918 | 0.646 | 92.92 | 92.40 | 26.3 | 100 % | 97 % | 78 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) |  | 0.976 | 0.977 | 0.976 | 0.918 | 0.635 | 92.66 | 92.25 | 19.9 | 100 % | 95 % | 77 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
