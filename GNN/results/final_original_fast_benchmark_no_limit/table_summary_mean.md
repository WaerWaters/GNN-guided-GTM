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
| 2020-ptc | original: the GTM paper's GTM (as published) | 22 | 0.992 | 0.984 | 1.000 | 0.916 | 0.592 | 92.70 | 92.51 | 37.6 | 0.996 | 0.004 | 0.013 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.991 | 0.983 | 0.999 | 0.902 | 0.585 | 92.76 | 92.52 | 30.5 | 0.995 | 0.004 | 0.011 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.993 | 0.987 | 0.999 | 0.916 | 0.603 | 93.02 | 92.89 | 3.8 | 0.996 | 0.003 | 0.014 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.995 | 0.990 | 1.000 | 0.904 | 0.612 | 93.40 | 93.31 | 3.5 | 0.996 | 0.001 | 0.003 |
| RTF | original: the GTM paper's GTM (as published) | 22 | 0.951 | 0.932 | 0.971 | 0.987 | 0.800 | 91.90 | 92.30 | 6.4 | 0.979 | 0.028 | 0.059 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.957 | 0.920 | 0.996 | 0.969 | 0.773 | 92.05 | 93.66 | 8.6 | 0.982 | 0.025 | 0.063 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.967 | 0.949 | 0.986 | 0.990 | 0.858 | 93.99 | 92.55 | 1.8 | 0.980 | 0.013 | 0.056 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.976 | 0.954 | 1.000 | 0.988 | 0.842 | 94.46 | 93.65 | 2.5 | 0.988 | 0.012 | 0.017 |
| 2020-id | original: the GTM paper's GTM (as published) | 22 | 0.939 | 0.981 | 0.921 | 0.927 | 0.590 | 90.84 | 90.48 | 210.2 | 0.995 | 0.056 | 0.383 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.991 | 0.985 | 0.998 | 0.896 | 0.555 | 92.56 | 92.37 | 83.0 | 0.994 | 0.003 | 0.012 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.905 | 0.987 | 0.862 | 0.915 | 0.549 | 89.73 | 89.01 | 5.7 | 0.995 | 0.089 | 0.625 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.984 | 0.988 | 0.980 | 0.914 | 0.607 | 92.52 | 91.41 | 4.8 | 0.996 | 0.012 | 0.055 |
| 2020-pl | original: the GTM paper's GTM (as published) | 22 | 0.991 | 0.983 | 0.998 | 0.857 | 0.486 | 91.62 | 91.66 | 498.9 | 0.995 | 0.005 | 0.013 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.990 | 0.983 | 0.998 | 0.865 | 0.450 | 92.03 | 91.94 | 146.6 | 0.994 | 0.004 | 0.008 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.993 | 0.990 | 0.996 | 0.864 | 0.438 | 92.32 | 91.76 | 11.6 | 0.995 | 0.003 | 0.025 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.990 | 0.988 | 0.993 | 0.853 | 0.456 | 92.06 | 91.91 | 9.1 | 0.996 | 0.005 | 0.030 |
| 2013-i | original: the GTM paper's GTM (as published) | 22 | 0.974 | 0.970 | 0.978 | 0.953 | 0.792 | 94.77 | 94.86 | 35.5 | 0.976 | 0.002 | 0.035 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.967 | 0.953 | 0.982 | 0.950 | 0.806 | 94.29 | 95.20 | 41.3 | 0.977 | 0.009 | 0.013 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.974 | 0.969 | 0.979 | 0.957 | 0.787 | 94.62 | 90.28 | 0.6 | 0.977 | 0.003 | 0.021 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.974 | 0.969 | 0.979 | 0.959 | 0.778 | 94.41 | 90.07 | 0.9 | 0.976 | 0.003 | 0.021 |
| 2019 | original: the GTM paper's GTM (as published) | 22 | 0.984 | 0.978 | 0.991 | 0.925 | 0.548 | 91.25 | 90.97 | 194.7 | 0.993 | 0.009 | 0.084 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.988 | 0.978 | 0.999 | 0.911 | 0.555 | 91.80 | 91.65 | 101.9 | 0.993 | 0.005 | 0.023 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.987 | 0.984 | 0.991 | 0.916 | 0.493 | 91.93 | 91.44 | 10.2 | 0.993 | 0.006 | 0.083 |
|  | ours_gnn: GNN v3, fast evaluation | 20 | 0.992 | 0.985 | 0.998 | 0.914 | 0.493 | 92.27 | 91.98 | 8.6 | 0.995 | 0.003 | 0.009 |
| 2017 | original: the GTM paper's GTM (as published) | 22 | 0.908 | 0.987 | 0.843 | 0.989 | 0.672 | 88.63 | 88.48 | 113.1 | 0.972 | 0.064 | 0.092 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.958 | 0.987 | 0.931 | 0.975 | 0.623 | 91.54 | 91.09 | 75.8 | 0.971 | 0.013 | 0.086 |
|  | ours: baseline + final choice on the full log, fast evaluation | 21 | 0.954 | 0.991 | 0.921 | 0.980 | 0.651 | 91.54 | 91.93 | 8.4 | 0.973 | 0.019 | 0.094 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.970 | 0.993 | 0.949 | 0.971 | 0.686 | 92.72 | 93.33 | 7.6 | 0.972 | 0.002 | 0.004 |
| Average over all event logs | original: the GTM paper's GTM (as published) |  | 0.970 | 0.976 | 0.968 | 0.924 | 0.657 | 92.38 | 92.11 | 112.7 | 0.988 | 0.018 | 0.073 |
|  | original_gnn: the GTM paper's GTM + GNN v3 |  | 0.980 | 0.972 | 0.989 | 0.910 | 0.643 | 92.93 | 92.89 | 51.0 | 0.987 | 0.007 | 0.027 |
|  | ours: baseline + final choice on the full log, fast evaluation |  | 0.973 | 0.980 | 0.971 | 0.926 | 0.652 | 92.98 | 91.99 | 4.8 | 0.988 | 0.015 | 0.098 |
|  | ours_gnn: GNN v3, fast evaluation |  | 0.985 | 0.982 | 0.988 | 0.922 | 0.669 | 93.59 | 92.76 | 4.4 | 0.989 | 0.004 | 0.016 |

Each cell is the MEAN over the runs of that log and version (no time limit; a run stops after 50 generations without improvement). Best F1 = the highest F1 of those runs; Gap to best F1 = how far a run's F1 is below that best (mean over the runs; largest = the worst run). Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
