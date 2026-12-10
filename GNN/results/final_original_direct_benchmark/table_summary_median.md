| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | original: BO on the paper's 3 logs | 22 | 0.993 | 0.985 | 1.000 | 0.887 | 0.625 | 93.46 | 93.59 | 15.0 | 100 % | 100 % | 100 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.990 | 0.980 | 1.000 | 0.866 | 0.632 | 93.50 | 93.63 | 9.0 | 100 % | 100 % | 100 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.994 | 0.987 | 1.000 | 0.889 | 0.625 | 93.56 | 93.67 | 5.7 | 100 % | 100 % | 100 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.993 | 0.985 | 1.000 | 0.876 | 0.700 | 94.10 | 93.98 | 5.9 | 100 % | 100 % | 100 % |
| 2020-dd | original: BO on the paper's 3 logs | 22 | 0.990 | 0.982 | 0.997 | 0.893 | 0.644 | 93.44 | 93.76 | 11.6 | 100 % | 91 % | 86 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.990 | 0.980 | 1.000 | 0.847 | 0.640 | 93.64 | 93.83 | 9.2 | 100 % | 100 % | 100 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.991 | 0.985 | 0.997 | 0.897 | 0.654 | 93.34 | 93.56 | 4.4 | 100 % | 100 % | 100 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.993 | 0.987 | 1.000 | 0.887 | 0.703 | 94.19 | 94.12 | 4.7 | 100 % | 100 % | 100 % |
| 2013-op | original: BO on the paper's 3 logs | 22 | 0.980 | 0.983 | 0.978 | 0.962 | 0.800 | 95.40 | 92.15 | 1.6 | 100 % | 100 % | 100 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.983 | 0.975 | 0.990 | 0.963 | 0.818 | 95.78 | 93.76 | 2.0 | 100 % | 100 % | 91 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.983 | 0.978 | 0.988 | 0.963 | 0.818 | 95.93 | 93.59 | 1.1 | 100 % | 100 % | 100 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.983 | 0.975 | 0.990 | 0.964 | 0.818 | 95.84 | 94.04 | 1.3 | 100 % | 100 % | 100 % |
| 2020-ptc | original: BO on the paper's 3 logs | 22 | 0.992 | 0.985 | 1.000 | 0.919 | 0.571 | 92.87 | 92.73 | 36.2 | 100 % | 100 % | 100 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.990 | 0.983 | 1.000 | 0.896 | 0.603 | 92.73 | 92.36 | 25.2 | 100 % | 100 % | 100 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.995 | 0.990 | 1.000 | 0.917 | 0.629 | 93.23 | 93.16 | 13.4 | 100 % | 100 % | 100 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.995 | 0.991 | 1.000 | 0.912 | 0.596 | 93.37 | 93.32 | 7.3 | 100 % | 100 % | 100 % |
| RTF | original: BO on the paper's 3 logs | 22 | 0.956 | 0.924 | 0.999 | 0.989 | 0.796 | 92.63 | 92.38 | 5.6 | 100 % | 100 % | 50 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.966 | 0.934 | 1.000 | 0.990 | 0.773 | 92.76 | 93.81 | 7.8 | 100 % | 100 % | 73 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.972 | 0.947 | 1.000 | 0.990 | 0.882 | 94.53 | 92.49 | 3.7 | 100 % | 100 % | 86 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.974 | 0.950 | 1.000 | 0.990 | 0.819 | 94.27 | 94.02 | 3.7 | 100 % | 100 % | 95 % |
| 2020-id | original: BO on the paper's 3 logs | 22 | 0.798 | 0.954 | 0.694 | 0.902 | 0.647 | 82.34 | 79.26 | 60.0 | 36 % | 27 % | 18 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.992 | 0.985 | 0.997 | 0.904 | 0.558 | 92.54 | 92.36 | 60.0 | 100 % | 100 % | 100 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.942 | 0.990 | 0.897 | 0.924 | 0.563 | 90.00 | 89.73 | 23.8 | 95 % | 95 % | 41 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.991 | 0.989 | 0.994 | 0.922 | 0.584 | 92.84 | 90.33 | 11.3 | 100 % | 100 % | 100 % |
| 2020-pl | original: BO on the paper's 3 logs | 22 | 0.691 | 0.931 | 0.546 | 0.889 | 0.606 | 72.74 | 70.44 | 60.1 | 41 % | 36 % | 14 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.978 | 0.964 | 0.998 | 0.870 | 0.450 | 90.76 | 90.89 | 60.0 | 100 % | 100 % | 95 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.994 | 0.990 | 0.998 | 0.871 | 0.440 | 92.43 | 91.80 | 38.7 | 100 % | 100 % | 100 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.994 | 0.989 | 0.998 | 0.842 | 0.451 | 92.28 | 91.91 | 19.8 | 100 % | 100 % | 100 % |
| 2013-i | original: BO on the paper's 3 logs | 22 | 0.976 | 0.974 | 0.979 | 0.957 | 0.793 | 95.00 | 95.07 | 32.8 | 100 % | 100 % | 95 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.964 | 0.944 | 0.986 | 0.947 | 0.818 | 94.12 | 95.45 | 40.3 | 100 % | 100 % | 100 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.976 | 0.974 | 0.979 | 0.957 | 0.793 | 95.00 | 90.44 | 1.8 | 100 % | 100 % | 100 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.976 | 0.974 | 0.979 | 0.960 | 0.778 | 94.65 | 90.09 | 1.7 | 100 % | 100 % | 100 % |
| 2019 | original: BO on the paper's 3 logs | 20 | 0.914 | 0.944 | 0.899 | 0.902 | 0.609 | 85.70 | 84.63 | 60.0 | 65 % | 50 % | 45 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.988 | 0.977 | 1.000 | 0.906 | 0.544 | 91.85 | 91.68 | 60.0 | 100 % | 100 % | 100 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.992 | 0.985 | 0.998 | 0.922 | 0.488 | 92.22 | 91.88 | 32.1 | 100 % | 100 % | 100 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.992 | 0.986 | 0.998 | 0.899 | 0.480 | 92.36 | 92.04 | 14.5 | 100 % | 100 % | 100 % |
| 2017 | original: BO on the paper's 3 logs | 21 | 0.884 | 0.982 | 0.803 | 0.989 | 0.673 | 86.75 | 86.86 | 60.0 | 95 % | 24 % | 19 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.968 | 0.987 | 0.949 | 0.965 | 0.612 | 91.81 | 91.34 | 60.0 | 100 % | 100 % | 82 % |
|  | ours: baseline + final choice on the full log, direct evaluation | 22 | 0.936 | 0.991 | 0.891 | 0.987 | 0.670 | 90.08 | 89.86 | 48.8 | 100 % | 64 % | 45 % |
|  | ours_gnn: GNN v3, direct evaluation | 22 | 0.970 | 0.991 | 0.949 | 0.987 | 0.738 | 92.83 | 93.45 | 44.5 | 100 % | 100 % | 100 % |
| Average over all event logs | original: BO on the paper's 3 logs |  | 0.917 | 0.965 | 0.889 | 0.929 | 0.676 | 89.03 | 88.09 | 34.3 | 84 % | 73 % | 63 % |
|  | original_gnn: the GTM paper's GTM + GNN v3 |  | 0.981 | 0.971 | 0.992 | 0.915 | 0.645 | 92.95 | 92.91 | 33.4 | 100 % | 100 % | 94 % |
|  | ours: baseline + final choice on the full log, direct evaluation |  | 0.978 | 0.982 | 0.975 | 0.932 | 0.656 | 93.03 | 92.02 | 17.4 | 100 % | 96 % | 87 % |
|  | ours_gnn: GNN v3, direct evaluation |  | 0.986 | 0.982 | 0.991 | 0.924 | 0.667 | 93.68 | 92.73 | 11.5 | 100 % | 100 % | 100 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
