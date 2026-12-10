| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Best F1 | Gap to best F1 (median) | Gap to best F1 (largest) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | original: the GTM paper's GTM (as published) | 22 | 0.992 | 0.985 | 1.000 | 0.886 | 0.642 | 93.54 | 93.70 | 14.6 | 0.994 | 0.002 | 0.007 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.990 | 0.980 | 1.000 | 0.870 | 0.647 | 93.60 | 93.71 | 9.8 | 0.993 | 0.003 | 0.006 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.993 | 0.987 | 1.000 | 0.890 | 0.633 | 93.56 | 93.65 | 2.4 | 0.995 | 0.002 | 0.015 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.993 | 0.986 | 1.000 | 0.876 | 0.721 | 94.09 | 93.95 | 3.1 | 0.994 | 0.001 | 0.003 |
| 2020-dd | original: the GTM paper's GTM (as published) | 22 | 0.990 | 0.982 | 0.997 | 0.896 | 0.646 | 93.50 | 93.78 | 13.4 | 0.993 | 0.003 | 0.027 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.990 | 0.981 | 1.000 | 0.853 | 0.653 | 93.66 | 93.87 | 9.5 | 0.993 | 0.003 | 0.008 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.991 | 0.985 | 0.998 | 0.895 | 0.672 | 93.69 | 93.68 | 2.0 | 0.994 | 0.002 | 0.034 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.993 | 0.986 | 1.000 | 0.883 | 0.711 | 94.30 | 94.20 | 2.7 | 0.995 | 0.002 | 0.004 |
| 2013-op | original: the GTM paper's GTM (as published) | 22 | 0.980 | 0.983 | 0.978 | 0.962 | 0.800 | 95.40 | 92.15 | 1.6 | 0.987 | 0.007 | 0.020 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.982 | 0.975 | 0.990 | 0.962 | 0.800 | 95.44 | 93.48 | 1.9 | 0.983 | 0.001 | 0.035 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.983 | 0.978 | 0.988 | 0.963 | 0.818 | 95.93 | 93.59 | 0.5 | 0.984 | 0.001 | 0.010 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.983 | 0.975 | 0.990 | 0.964 | 0.818 | 95.84 | 94.04 | 0.7 | 0.985 | 0.003 | 0.015 |
| 2020-ptc | original: the GTM paper's GTM (as published) | 22 | 0.994 | 0.989 | 1.000 | 0.919 | 0.579 | 92.89 | 92.91 | 37.0 | 0.996 | 0.002 | 0.013 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.991 | 0.983 | 1.000 | 0.911 | 0.600 | 92.86 | 92.48 | 25.7 | 0.995 | 0.004 | 0.011 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.994 | 0.989 | 1.000 | 0.918 | 0.590 | 93.12 | 93.07 | 3.8 | 0.996 | 0.002 | 0.014 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.995 | 0.990 | 1.000 | 0.913 | 0.614 | 93.40 | 93.34 | 3.3 | 0.996 | 0.001 | 0.003 |
| RTF | original: the GTM paper's GTM (as published) | 22 | 0.965 | 0.932 | 0.999 | 0.989 | 0.796 | 92.85 | 92.25 | 5.7 | 0.979 | 0.014 | 0.059 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.963 | 0.928 | 1.000 | 0.989 | 0.782 | 92.64 | 93.67 | 8.5 | 0.982 | 0.019 | 0.063 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.972 | 0.947 | 1.000 | 0.990 | 0.864 | 94.46 | 92.49 | 1.6 | 0.980 | 0.008 | 0.056 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.977 | 0.955 | 1.000 | 0.990 | 0.854 | 94.59 | 94.00 | 2.2 | 0.988 | 0.011 | 0.046 |
| 2020-id | original: the GTM paper's GTM (as published) | 22 | 0.763 | 0.949 | 0.641 | 0.911 | 0.648 | 81.54 | 79.88 | 60.0 | 0.982 | 0.219 | 0.444 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.992 | 0.986 | 0.997 | 0.888 | 0.564 | 92.56 | 92.32 | 60.0 | 0.994 | 0.002 | 0.015 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.942 | 0.990 | 0.897 | 0.922 | 0.541 | 89.94 | 89.68 | 5.7 | 0.995 | 0.053 | 0.625 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.992 | 0.989 | 0.997 | 0.922 | 0.607 | 92.81 | 92.14 | 4.3 | 0.996 | 0.004 | 0.055 |
| 2020-pl | original: the GTM paper's GTM (as published) | 22 | 0.713 | 0.934 | 0.572 | 0.887 | 0.608 | 73.17 | 71.52 | 60.0 | 0.960 | 0.247 | 0.364 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.983 | 0.970 | 0.998 | 0.857 | 0.455 | 91.13 | 91.00 | 60.0 | 0.994 | 0.011 | 0.048 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.994 | 0.990 | 0.998 | 0.867 | 0.436 | 92.44 | 91.81 | 11.6 | 0.995 | 0.001 | 0.025 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.993 | 0.987 | 0.998 | 0.860 | 0.456 | 92.03 | 91.95 | 8.9 | 0.996 | 0.003 | 0.030 |
| 2013-i | original: the GTM paper's GTM (as published) | 22 | 0.976 | 0.974 | 0.979 | 0.957 | 0.793 | 95.00 | 95.07 | 34.6 | 0.976 | 0.000 | 0.035 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.964 | 0.944 | 0.986 | 0.947 | 0.818 | 94.12 | 95.49 | 38.0 | 0.977 | 0.013 | 0.013 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.976 | 0.974 | 0.979 | 0.957 | 0.793 | 95.00 | 90.44 | 0.6 | 0.977 | 0.000 | 0.021 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.976 | 0.974 | 0.979 | 0.960 | 0.778 | 94.65 | 90.09 | 0.8 | 0.976 | 0.000 | 0.021 |
| 2019 | original: the GTM paper's GTM (as published) | 22 | 0.722 | 0.943 | 0.590 | 0.908 | 0.605 | 77.70 | 76.13 | 60.0 | 0.974 | 0.252 | 0.505 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.989 | 0.978 | 1.000 | 0.906 | 0.559 | 91.76 | 91.55 | 60.0 | 0.993 | 0.004 | 0.042 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.991 | 0.985 | 0.998 | 0.919 | 0.491 | 92.11 | 91.93 | 9.9 | 0.993 | 0.003 | 0.083 |
|  | ours_gnn: GNN v3, fast evaluation | 21 | 0.991 | 0.986 | 0.998 | 0.922 | 0.490 | 92.16 | 92.06 | 8.2 | 0.995 | 0.003 | 0.049 |
| 2017 | original: the GTM paper's GTM (as published) | 22 | 0.885 | 0.981 | 0.803 | 0.988 | 0.678 | 86.84 | 86.80 | 60.0 | 0.968 | 0.083 | 0.115 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.969 | 0.989 | 0.949 | 0.985 | 0.605 | 92.07 | 91.52 | 60.0 | 0.971 | 0.002 | 0.085 |
|  | ours: baseline + final choice on the full log, fast evaluation | 21 | 0.970 | 0.992 | 0.949 | 0.987 | 0.644 | 92.44 | 93.08 | 7.5 | 0.973 | 0.003 | 0.093 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.970 | 0.992 | 0.949 | 0.987 | 0.698 | 92.77 | 93.37 | 7.0 | 0.972 | 0.002 | 0.004 |
| Average over all event logs | original: the GTM paper's GTM (as published) |  | 0.898 | 0.965 | 0.856 | 0.930 | 0.679 | 88.24 | 87.42 | 34.7 | 0.981 | 0.083 | 0.159 |
|  | original_gnn: the GTM paper's GTM + GNN v3 |  | 0.981 | 0.971 | 0.992 | 0.917 | 0.648 | 92.98 | 92.91 | 33.3 | 0.987 | 0.006 | 0.033 |
|  | ours: baseline + final choice on the full log, fast evaluation |  | 0.981 | 0.982 | 0.981 | 0.931 | 0.648 | 93.27 | 92.34 | 4.6 | 0.988 | 0.007 | 0.098 |
|  | ours_gnn: GNN v3, fast evaluation |  | 0.986 | 0.982 | 0.991 | 0.928 | 0.675 | 93.67 | 92.91 | 4.1 | 0.989 | 0.003 | 0.023 |

Each cell is the MEDIAN over the runs of that log and version (60 s per run: each run without a time limit stopped at 60 s, the tree it had then; stagnation limit 50). Best F1 = the highest F1 of those runs; Gap to best F1 = how far a run's F1 is below that best (median over the runs; largest = the worst run). Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
