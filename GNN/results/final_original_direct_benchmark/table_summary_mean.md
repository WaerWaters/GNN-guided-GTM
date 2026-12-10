| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | original: BO on the paper's 3 logs | 22 | 0.991 | 0.984 | 0.998 | 0.885 | 0.635 | 93.30 | 93.28 | 15.3 | 100 % | 100 % | 100 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.990 | 0.980 | 1.000 | 0.853 | 0.634 | 93.50 | 93.59 | 9.4 | 100 % | 100 % | 100 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.993 | 0.986 | 1.000 | 0.886 | 0.638 | 93.61 | 93.61 | 5.8 | 100 % | 100 % | 100 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.993 | 0.986 | 1.000 | 0.873 | 0.694 | 94.03 | 93.92 | 6.2 | 100 % | 100 % | 100 % |
| 2020-dd | original: BO on the paper's 3 logs | 22 | 0.977 | 0.979 | 0.977 | 0.892 | 0.641 | 92.63 | 92.86 | 11.9 | 100 % | 91 % | 86 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.989 | 0.979 | 0.999 | 0.845 | 0.643 | 93.53 | 93.62 | 9.1 | 100 % | 100 % | 100 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.988 | 0.981 | 0.995 | 0.893 | 0.660 | 93.28 | 93.05 | 4.9 | 100 % | 100 % | 100 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.993 | 0.987 | 1.000 | 0.885 | 0.706 | 94.21 | 94.13 | 5.4 | 100 % | 100 % | 100 % |
| 2013-op | original: BO on the paper's 3 logs | 22 | 0.980 | 0.979 | 0.982 | 0.905 | 0.792 | 95.34 | 93.03 | 1.6 | 100 % | 100 % | 100 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.977 | 0.970 | 0.985 | 0.936 | 0.806 | 95.25 | 93.22 | 2.3 | 100 % | 100 % | 91 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.981 | 0.977 | 0.985 | 0.963 | 0.817 | 95.77 | 93.48 | 1.2 | 100 % | 100 % | 100 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.980 | 0.981 | 0.978 | 0.965 | 0.817 | 95.79 | 93.99 | 1.4 | 100 % | 100 % | 100 % |
| 2020-ptc | original: BO on the paper's 3 logs | 22 | 0.989 | 0.980 | 0.999 | 0.912 | 0.594 | 92.42 | 92.12 | 34.8 | 100 % | 100 % | 100 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.990 | 0.980 | 0.999 | 0.895 | 0.586 | 92.60 | 92.38 | 27.1 | 100 % | 100 % | 100 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.994 | 0.988 | 0.999 | 0.913 | 0.616 | 93.22 | 93.08 | 14.1 | 100 % | 100 % | 100 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.995 | 0.990 | 1.000 | 0.897 | 0.598 | 93.36 | 93.28 | 7.4 | 100 % | 100 % | 100 % |
| RTF | original: BO on the paper's 3 logs | 22 | 0.950 | 0.929 | 0.971 | 0.987 | 0.802 | 91.82 | 92.27 | 5.9 | 100 % | 100 % | 50 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.958 | 0.924 | 0.996 | 0.969 | 0.772 | 92.23 | 93.70 | 8.4 | 100 % | 100 % | 73 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.966 | 0.949 | 0.986 | 0.990 | 0.861 | 94.03 | 92.64 | 4.0 | 100 % | 100 % | 86 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.973 | 0.948 | 1.000 | 0.981 | 0.832 | 93.99 | 93.65 | 3.7 | 100 % | 100 % | 95 % |
| 2020-id | original: BO on the paper's 3 logs | 22 | 0.789 | 0.947 | 0.702 | 0.897 | 0.648 | 82.62 | 80.90 | 60.0 | 36 % | 27 % | 18 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.990 | 0.983 | 0.998 | 0.900 | 0.563 | 92.45 | 92.26 | 59.3 | 100 % | 100 % | 100 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.928 | 0.990 | 0.894 | 0.920 | 0.575 | 90.50 | 90.25 | 25.3 | 95 % | 95 % | 41 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.985 | 0.989 | 0.982 | 0.903 | 0.594 | 92.50 | 91.03 | 12.1 | 100 % | 100 % | 100 % |
| 2020-pl | original: BO on the paper's 3 logs | 22 | 0.762 | 0.921 | 0.694 | 0.883 | 0.605 | 75.46 | 74.28 | 60.1 | 41 % | 36 % | 14 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.978 | 0.962 | 0.993 | 0.868 | 0.464 | 90.67 | 90.52 | 60.0 | 100 % | 100 % | 95 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.994 | 0.990 | 0.998 | 0.863 | 0.441 | 92.36 | 91.76 | 39.9 | 100 % | 100 % | 100 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.992 | 0.988 | 0.995 | 0.849 | 0.452 | 92.17 | 91.84 | 20.2 | 100 % | 100 % | 100 % |
| 2013-i | original: BO on the paper's 3 logs | 22 | 0.974 | 0.970 | 0.978 | 0.953 | 0.792 | 94.77 | 94.86 | 34.3 | 100 % | 100 % | 95 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.969 | 0.953 | 0.984 | 0.950 | 0.808 | 94.39 | 95.32 | 40.2 | 100 % | 100 % | 100 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.974 | 0.969 | 0.979 | 0.957 | 0.787 | 94.62 | 90.28 | 1.8 | 100 % | 100 % | 100 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.974 | 0.969 | 0.979 | 0.959 | 0.778 | 94.41 | 90.07 | 2.0 | 100 % | 100 % | 100 % |
| 2019 | original: BO on the paper's 3 logs | 20 | 0.817 | 0.946 | 0.768 | 0.897 | 0.608 | 82.89 | 80.86 | 60.0 | 65 % | 50 % | 45 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.985 | 0.971 | 1.000 | 0.907 | 0.556 | 91.35 | 91.18 | 59.2 | 100 % | 100 % | 100 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.989 | 0.981 | 0.997 | 0.922 | 0.491 | 91.94 | 91.71 | 34.0 | 100 % | 100 % | 100 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.988 | 0.984 | 0.993 | 0.898 | 0.484 | 92.05 | 92.05 | 14.7 | 100 % | 100 % | 100 % |
| 2017 | original: BO on the paper's 3 logs | 21 | 0.888 | 0.978 | 0.817 | 0.983 | 0.674 | 86.97 | 86.86 | 60.0 | 95 % | 24 % | 19 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.961 | 0.984 | 0.939 | 0.964 | 0.629 | 91.44 | 91.02 | 56.9 | 100 % | 100 % | 82 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.932 | 0.991 | 0.882 | 0.982 | 0.662 | 90.38 | 90.54 | 48.9 | 100 % | 64 % | 45 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.969 | 0.991 | 0.949 | 0.978 | 0.733 | 92.84 | 93.44 | 43.4 | 100 % | 100 % | 100 % |
| Average over all event logs | original: BO on the paper's 3 logs |  | 0.912 | 0.961 | 0.888 | 0.919 | 0.679 | 88.82 | 88.13 | 34.4 | 84 % | 73 % | 63 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 |  | 0.979 | 0.969 | 0.989 | 0.909 | 0.646 | 92.74 | 92.68 | 33.2 | 100 % | 100 % | 94 % |
|  | ours: baseline + final choice on the full log, direct evaluation |  | 0.974 | 0.980 | 0.971 | 0.929 | 0.655 | 92.97 | 92.04 | 18.0 | 100 % | 96 % | 87 % |
|  | ours_gnn: GNN v3, direct evaluation |  | 0.984 | 0.981 | 0.988 | 0.919 | 0.669 | 93.53 | 92.74 | 11.6 | 100 % | 100 % | 100 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
