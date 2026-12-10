| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Best F1 | Gap to best F1 (mean) | Gap to best F1 (largest) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | original: the GTM paper's GTM (as published) | 22 | 0.992 | 0.984 | 1.000 | 0.883 | 0.643 | 93.56 | 93.59 | 15.5 | 0.994 | 0.002 | 0.007 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.990 | 0.980 | 1.000 | 0.854 | 0.640 | 93.49 | 93.55 | 10.3 | 0.993 | 0.003 | 0.006 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.993 | 0.985 | 1.000 | 0.883 | 0.643 | 93.53 | 93.53 | 2.7 | 0.995 | 0.002 | 0.015 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.993 | 0.986 | 1.000 | 0.870 | 0.696 | 94.01 | 93.91 | 3.1 | 0.994 | 0.001 | 0.003 |
| 2020-dd | original: the GTM paper's GTM (as published) | 22 | 0.987 | 0.980 | 0.995 | 0.897 | 0.653 | 93.16 | 93.19 | 13.7 | 0.993 | 0.006 | 0.027 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.990 | 0.980 | 1.000 | 0.854 | 0.649 | 93.63 | 93.76 | 10.1 | 0.993 | 0.004 | 0.008 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.987 | 0.980 | 0.995 | 0.880 | 0.685 | 93.41 | 93.07 | 2.2 | 0.994 | 0.006 | 0.034 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.993 | 0.986 | 1.000 | 0.883 | 0.709 | 94.23 | 94.13 | 2.8 | 0.995 | 0.002 | 0.004 |
| 2013-op | original: the GTM paper's GTM (as published) | 22 | 0.980 | 0.979 | 0.982 | 0.905 | 0.792 | 95.34 | 93.03 | 1.6 | 0.987 | 0.007 | 0.020 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.979 | 0.971 | 0.987 | 0.923 | 0.797 | 95.19 | 93.14 | 2.1 | 0.983 | 0.004 | 0.035 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.981 | 0.977 | 0.984 | 0.963 | 0.817 | 95.75 | 93.46 | 0.6 | 0.984 | 0.003 | 0.010 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.982 | 0.978 | 0.985 | 0.963 | 0.817 | 95.84 | 93.94 | 0.7 | 0.985 | 0.004 | 0.015 |
| 2020-ptc | original: the GTM paper's GTM (as published) | 22 | 0.992 | 0.984 | 1.000 | 0.915 | 0.592 | 92.70 | 92.51 | 37.4 | 0.996 | 0.004 | 0.013 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.991 | 0.983 | 0.999 | 0.902 | 0.585 | 92.76 | 92.52 | 30.5 | 0.995 | 0.004 | 0.011 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.993 | 0.987 | 0.999 | 0.916 | 0.603 | 93.02 | 92.89 | 3.8 | 0.996 | 0.003 | 0.014 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.995 | 0.990 | 1.000 | 0.904 | 0.612 | 93.40 | 93.31 | 3.5 | 0.996 | 0.001 | 0.003 |
| RTF | original: the GTM paper's GTM (as published) | 22 | 0.951 | 0.932 | 0.971 | 0.987 | 0.800 | 91.90 | 92.30 | 6.4 | 0.979 | 0.028 | 0.059 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.957 | 0.920 | 0.996 | 0.969 | 0.773 | 92.05 | 93.66 | 8.6 | 0.982 | 0.025 | 0.063 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.966 | 0.943 | 0.990 | 0.990 | 0.857 | 93.82 | 92.71 | 1.8 | 0.980 | 0.014 | 0.056 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.975 | 0.952 | 1.000 | 0.982 | 0.838 | 94.31 | 93.72 | 2.5 | 0.988 | 0.013 | 0.046 |
| 2020-id | original: the GTM paper's GTM (as published) | 22 | 0.774 | 0.938 | 0.687 | 0.899 | 0.645 | 81.51 | 79.91 | 60.0 | 0.982 | 0.208 | 0.444 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.990 | 0.982 | 0.998 | 0.891 | 0.563 | 92.38 | 92.19 | 59.7 | 0.994 | 0.004 | 0.015 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.905 | 0.987 | 0.862 | 0.915 | 0.549 | 89.73 | 89.01 | 5.7 | 0.995 | 0.089 | 0.625 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.984 | 0.988 | 0.980 | 0.914 | 0.607 | 92.52 | 91.41 | 4.8 | 0.996 | 0.012 | 0.055 |
| 2020-pl | original: the GTM paper's GTM (as published) | 22 | 0.769 | 0.911 | 0.704 | 0.883 | 0.608 | 75.31 | 74.06 | 60.0 | 0.960 | 0.190 | 0.364 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.981 | 0.965 | 0.997 | 0.857 | 0.464 | 90.81 | 90.74 | 60.0 | 0.994 | 0.013 | 0.048 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.993 | 0.990 | 0.996 | 0.864 | 0.438 | 92.32 | 91.76 | 11.6 | 0.995 | 0.003 | 0.025 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.990 | 0.988 | 0.993 | 0.853 | 0.456 | 92.06 | 91.91 | 9.1 | 0.996 | 0.005 | 0.030 |
| 2013-i | original: the GTM paper's GTM (as published) | 22 | 0.974 | 0.970 | 0.978 | 0.953 | 0.792 | 94.77 | 94.86 | 35.5 | 0.976 | 0.002 | 0.035 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.967 | 0.953 | 0.982 | 0.950 | 0.806 | 94.29 | 95.20 | 41.3 | 0.977 | 0.009 | 0.013 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.974 | 0.969 | 0.979 | 0.957 | 0.787 | 94.62 | 90.28 | 0.6 | 0.977 | 0.003 | 0.021 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.974 | 0.969 | 0.979 | 0.959 | 0.778 | 94.41 | 90.07 | 0.9 | 0.976 | 0.003 | 0.021 |
| 2019 | original: the GTM paper's GTM (as published) | 22 | 0.731 | 0.939 | 0.644 | 0.900 | 0.606 | 79.78 | 77.63 | 60.0 | 0.974 | 0.243 | 0.505 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.983 | 0.967 | 0.999 | 0.907 | 0.566 | 90.96 | 90.79 | 60.0 | 0.993 | 0.010 | 0.042 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.987 | 0.984 | 0.990 | 0.918 | 0.490 | 91.92 | 91.52 | 9.9 | 0.993 | 0.006 | 0.083 |
|  | ours_gnn: GNN v3, fast evaluation | 21 | 0.988 | 0.986 | 0.990 | 0.914 | 0.490 | 92.05 | 92.05 | 8.3 | 0.995 | 0.007 | 0.049 |
| 2017 | original: the GTM paper's GTM (as published) | 22 | 0.895 | 0.978 | 0.828 | 0.984 | 0.674 | 87.13 | 87.02 | 60.0 | 0.968 | 0.073 | 0.115 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.957 | 0.987 | 0.931 | 0.972 | 0.614 | 91.44 | 90.98 | 58.8 | 0.971 | 0.013 | 0.085 |
|  | ours: baseline + final choice on the full log, fast evaluation | 21 | 0.954 | 0.991 | 0.921 | 0.981 | 0.651 | 91.54 | 91.93 | 7.8 | 0.973 | 0.019 | 0.093 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.970 | 0.992 | 0.949 | 0.971 | 0.690 | 92.72 | 93.34 | 7.1 | 0.972 | 0.002 | 0.004 |
| Average over all event logs | original: the GTM paper's GTM (as published) |  | 0.905 | 0.959 | 0.879 | 0.921 | 0.680 | 88.52 | 87.81 | 35.0 | 0.981 | 0.076 | 0.159 |
|  | original_gnn: the GTM paper's GTM + GNN v3 |  | 0.978 | 0.969 | 0.989 | 0.908 | 0.646 | 92.70 | 92.65 | 34.1 | 0.987 | 0.009 | 0.033 |
|  | ours: baseline + final choice on the full log, fast evaluation |  | 0.973 | 0.979 | 0.972 | 0.927 | 0.652 | 92.97 | 92.02 | 4.7 | 0.988 | 0.015 | 0.098 |
|  | ours_gnn: GNN v3, fast evaluation |  | 0.984 | 0.981 | 0.988 | 0.921 | 0.669 | 93.56 | 92.78 | 4.3 | 0.989 | 0.005 | 0.023 |

Each cell is the MEAN over the runs of that log and version (60 s per run: each run without a time limit stopped at 60 s, the tree it had then; stagnation limit 50). Best F1 = the highest F1 of those runs; Gap to best F1 = how far a run's F1 is below that best (mean over the runs; largest = the worst run). Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
