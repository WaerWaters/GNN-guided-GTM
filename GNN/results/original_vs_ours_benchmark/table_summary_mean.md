| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | original: BO on the paper's 3 logs | 22 | 0.988 | 0.981 | 0.994 | 0.878 | 0.643 | 93.05 | 92.94 | 17.7 | 100 % | 100 % | 95 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.992 | 0.984 | 1.000 | 0.883 | 0.637 | 93.56 | 93.68 | 11.2 | 100 % | 100 % | 100 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.992 | 0.985 | 1.000 | 0.882 | 0.645 | 93.55 | 93.43 | 10.7 | 100 % | 100 % | 100 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.994 | 0.988 | 1.000 | 0.886 | 0.641 | 93.70 | 93.76 | 8.4 | 100 % | 100 % | 100 % |
| 2020-dd | original: BO on the paper's 3 logs | 22 | 0.975 | 0.971 | 0.980 | 0.896 | 0.657 | 92.29 | 92.39 | 14.3 | 100 % | 91 % | 86 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.990 | 0.983 | 0.997 | 0.885 | 0.630 | 93.53 | 93.79 | 10.6 | 100 % | 100 % | 100 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.989 | 0.981 | 0.997 | 0.892 | 0.674 | 93.34 | 93.12 | 10.2 | 100 % | 100 % | 100 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.989 | 0.985 | 0.994 | 0.897 | 0.664 | 93.44 | 93.24 | 8.2 | 100 % | 100 % | 95 % |
| 2013-op | original: BO on the paper's 3 logs | 22 | 0.980 | 0.979 | 0.982 | 0.905 | 0.792 | 95.34 | 93.03 | 1.9 | 100 % | 100 % | 100 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.978 | 0.965 | 0.992 | 0.956 | 0.809 | 95.30 | 93.52 | 1.9 | 100 % | 100 % | 91 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.979 | 0.970 | 0.988 | 0.963 | 0.818 | 95.50 | 93.88 | 2.3 | 100 % | 100 % | 100 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.983 | 0.978 | 0.989 | 0.963 | 0.818 | 95.92 | 93.57 | 1.8 | 100 % | 100 % | 100 % |
| 2020-ptc | original: BO on the paper's 3 logs | 22 | 0.989 | 0.980 | 0.999 | 0.914 | 0.591 | 92.49 | 92.19 | 45.1 | 100 % | 100 % | 100 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.993 | 0.986 | 1.000 | 0.909 | 0.540 | 92.94 | 92.87 | 26.3 | 100 % | 100 % | 100 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.993 | 0.988 | 0.999 | 0.912 | 0.592 | 93.12 | 92.96 | 22.6 | 100 % | 100 % | 100 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.995 | 0.990 | 1.000 | 0.911 | 0.557 | 93.18 | 93.15 | 14.0 | 100 % | 100 % | 100 % |
| RTF | original: BO on the paper's 3 logs | 22 | 0.952 | 0.933 | 0.971 | 0.987 | 0.796 | 91.91 | 92.15 | 7.9 | 100 % | 100 % | 55 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.939 | 0.915 | 0.965 | 0.987 | 0.809 | 90.94 | 92.06 | 7.8 | 100 % | 100 % | 32 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.966 | 0.943 | 0.990 | 0.990 | 0.866 | 93.93 | 92.72 | 5.4 | 100 % | 100 % | 82 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.961 | 0.946 | 0.976 | 0.989 | 0.833 | 93.24 | 92.87 | 6.0 | 100 % | 95 % | 77 % |
| 2020-id | original: BO on the paper's 3 logs | 22 | 0.746 | 0.938 | 0.655 | 0.892 | 0.641 | 80.41 | 78.73 | 60.0 | 32 % | 27 % | 14 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.953 | 0.967 | 0.949 | 0.875 | 0.566 | 90.26 | 89.79 | 60.0 | 91 % | 91 % | 86 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.962 | 0.989 | 0.936 | 0.915 | 0.562 | 91.06 | 90.73 | 39.2 | 100 % | 100 % | 50 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.923 | 0.990 | 0.884 | 0.914 | 0.534 | 89.44 | 89.84 | 23.3 | 95 % | 95 % | 45 % |
| 2020-pl | original: BO on the paper's 3 logs | 22 | 0.755 | 0.899 | 0.705 | 0.877 | 0.606 | 74.75 | 73.43 | 60.1 | 36 % | 27 % | 5 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.961 | 0.928 | 0.998 | 0.869 | 0.567 | 86.63 | 86.92 | 60.1 | 100 % | 100 % | 86 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.990 | 0.998 | 0.865 | 0.450 | 92.32 | 91.72 | 56.3 | 100 % | 100 % | 100 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.990 | 0.987 | 0.993 | 0.856 | 0.449 | 92.02 | 91.68 | 45.6 | 100 % | 100 % | 100 % |
| 2013-i | original: BO on the paper's 3 logs | 22 | 0.974 | 0.970 | 0.978 | 0.953 | 0.792 | 94.77 | 94.86 | 45.0 | 100 % | 100 % | 95 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.976 | 0.973 | 0.980 | 0.958 | 0.785 | 94.77 | 94.88 | 41.4 | 100 % | 100 % | 100 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.7 | 100 % | 100 % | 0 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.9 | 100 % | 100 % | 0 % |
| 2019 | original: BO on the paper's 3 logs | 18 | 0.734 | 0.940 | 0.635 | 0.893 | 0.606 | 78.96 | 75.65 | 60.0 | 33 % | 17 % | 6 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.979 | 0.975 | 0.986 | 0.823 | 0.501 | 90.85 | 90.47 | 60.0 | 95 % | 95 % | 95 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 21 | 0.978 | 0.981 | 0.979 | 0.921 | 0.495 | 91.84 | 91.75 | 50.9 | 95 % | 95 % | 95 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.990 | 0.984 | 0.996 | 0.913 | 0.491 | 92.09 | 91.87 | 35.7 | 100 % | 100 % | 100 % |
| 2017 | original: BO on the paper's 3 logs | 22 | 0.872 | 0.969 | 0.796 | 0.980 | 0.670 | 85.48 | 85.46 | 60.0 | 91 % | 9 % | 5 % |
|  | original_gnn: BO on the paper's 3 logs | 22 | 0.939 | 0.988 | 0.897 | 0.986 | 0.658 | 90.45 | 90.12 | 59.6 | 100 % | 68 % | 59 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.942 | 0.990 | 0.901 | 0.980 | 0.644 | 90.81 | 91.05 | 59.5 | 100 % | 77 % | 55 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) | 22 | 0.932 | 0.992 | 0.882 | 0.985 | 0.641 | 90.33 | 90.52 | 55.7 | 100 % | 59 % | 50 % |
| Average over all event logs | original: BO on the paper's 3 logs |  | 0.896 | 0.956 | 0.870 | 0.917 | 0.679 | 87.95 | 87.08 | 37.2 | 79 % | 67 % | 56 % |
|  | original_gnn: BO on the paper's 3 logs |  | 0.970 | 0.966 | 0.976 | 0.913 | 0.650 | 91.92 | 91.81 | 33.9 | 99 % | 95 % | 85 % |
|  | ours: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.974 | 0.973 | 0.975 | 0.916 | 0.652 | 92.68 | 92.21 | 26.0 | 100 % | 97 % | 78 % |
|  | ours_gnn: baseline hyperparameters + GNN v1 (v1_tree, tau 0.1, eps 0.1) |  | 0.970 | 0.976 | 0.968 | 0.915 | 0.641 | 92.47 | 92.12 | 20.2 | 100 % | 95 % | 77 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
