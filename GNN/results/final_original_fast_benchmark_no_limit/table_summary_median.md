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
| 2020-ptc | original: the GTM paper's GTM (as published) | 22 | 0.994 | 0.988 | 1.000 | 0.919 | 0.579 | 92.89 | 92.91 | 37.0 | 0.996 | 0.002 | 0.013 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.991 | 0.983 | 1.000 | 0.911 | 0.600 | 92.86 | 92.48 | 25.7 | 0.995 | 0.004 | 0.011 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.994 | 0.989 | 1.000 | 0.918 | 0.590 | 93.12 | 93.07 | 3.8 | 0.996 | 0.002 | 0.014 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.995 | 0.990 | 1.000 | 0.913 | 0.614 | 93.40 | 93.34 | 3.3 | 0.996 | 0.001 | 0.003 |
| RTF | original: the GTM paper's GTM (as published) | 22 | 0.965 | 0.932 | 0.999 | 0.989 | 0.796 | 92.85 | 92.25 | 5.7 | 0.979 | 0.014 | 0.059 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.963 | 0.928 | 1.000 | 0.989 | 0.782 | 92.64 | 93.67 | 8.5 | 0.982 | 0.019 | 0.063 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.973 | 0.948 | 1.000 | 0.990 | 0.861 | 94.48 | 92.47 | 1.6 | 0.980 | 0.007 | 0.056 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.975 | 0.952 | 1.000 | 0.990 | 0.857 | 94.59 | 94.00 | 2.2 | 0.988 | 0.013 | 0.017 |
| 2020-id | original: the GTM paper's GTM (as published) | 22 | 0.988 | 0.982 | 0.998 | 0.930 | 0.583 | 92.19 | 92.04 | 212.4 | 0.995 | 0.007 | 0.383 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.993 | 0.988 | 0.998 | 0.902 | 0.550 | 92.76 | 92.55 | 79.0 | 0.994 | 0.002 | 0.012 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.942 | 0.990 | 0.897 | 0.922 | 0.541 | 89.94 | 89.68 | 5.7 | 0.995 | 0.053 | 0.625 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.992 | 0.989 | 0.997 | 0.922 | 0.607 | 92.81 | 92.14 | 4.3 | 0.996 | 0.004 | 0.055 |
| 2020-pl | original: the GTM paper's GTM (as published) | 22 | 0.991 | 0.984 | 0.998 | 0.865 | 0.492 | 91.65 | 91.68 | 501.9 | 0.995 | 0.004 | 0.013 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.991 | 0.983 | 0.998 | 0.866 | 0.453 | 92.02 | 91.91 | 134.1 | 0.994 | 0.004 | 0.008 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.994 | 0.990 | 0.998 | 0.867 | 0.436 | 92.44 | 91.81 | 11.6 | 0.995 | 0.001 | 0.025 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.993 | 0.987 | 0.998 | 0.860 | 0.456 | 92.03 | 91.95 | 8.9 | 0.996 | 0.003 | 0.030 |
| 2013-i | original: the GTM paper's GTM (as published) | 22 | 0.976 | 0.974 | 0.979 | 0.957 | 0.793 | 95.00 | 95.07 | 34.6 | 0.976 | 0.000 | 0.035 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.964 | 0.944 | 0.986 | 0.947 | 0.818 | 94.12 | 95.49 | 38.0 | 0.977 | 0.013 | 0.013 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.976 | 0.974 | 0.979 | 0.957 | 0.793 | 95.00 | 90.44 | 0.6 | 0.977 | 0.000 | 0.021 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.976 | 0.974 | 0.979 | 0.960 | 0.778 | 94.65 | 90.09 | 0.8 | 0.976 | 0.000 | 0.021 |
| 2019 | original: the GTM paper's GTM (as published) | 22 | 0.990 | 0.982 | 0.998 | 0.931 | 0.540 | 91.67 | 91.41 | 200.0 | 0.993 | 0.004 | 0.084 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.991 | 0.982 | 1.000 | 0.915 | 0.561 | 92.12 | 91.94 | 98.8 | 0.993 | 0.002 | 0.023 |
|  | ours: baseline + final choice on the full log, fast evaluation | 22 | 0.991 | 0.985 | 0.998 | 0.919 | 0.494 | 92.13 | 91.86 | 10.2 | 0.993 | 0.002 | 0.083 |
|  | ours_gnn: GNN v3, fast evaluation | 20 | 0.993 | 0.987 | 0.998 | 0.922 | 0.495 | 92.21 | 92.03 | 8.6 | 0.995 | 0.002 | 0.009 |
| 2017 | original: the GTM paper's GTM (as published) | 22 | 0.886 | 0.988 | 0.803 | 0.989 | 0.670 | 87.54 | 87.45 | 117.8 | 0.972 | 0.085 | 0.092 |
|  | original_gnn: the GTM paper's GTM + GNN v3 | 22 | 0.969 | 0.990 | 0.949 | 0.985 | 0.600 | 92.14 | 91.64 | 72.3 | 0.971 | 0.002 | 0.086 |
|  | ours: baseline + final choice on the full log, fast evaluation | 21 | 0.969 | 0.992 | 0.949 | 0.987 | 0.642 | 92.44 | 93.08 | 8.1 | 0.973 | 0.004 | 0.094 |
|  | ours_gnn: GNN v3, fast evaluation | 22 | 0.970 | 0.993 | 0.949 | 0.987 | 0.698 | 92.77 | 93.37 | 7.6 | 0.972 | 0.002 | 0.004 |
| Average over all event logs | original: the GTM paper's GTM (as published) |  | 0.975 | 0.978 | 0.975 | 0.932 | 0.654 | 92.62 | 92.24 | 113.9 | 0.988 | 0.013 | 0.073 |
|  | original_gnn: the GTM paper's GTM + GNN v3 |  | 0.982 | 0.973 | 0.992 | 0.920 | 0.646 | 93.14 | 93.08 | 47.8 | 0.987 | 0.005 | 0.027 |
|  | ours: baseline + final choice on the full log, fast evaluation |  | 0.981 | 0.982 | 0.981 | 0.931 | 0.648 | 93.27 | 92.33 | 4.6 | 0.988 | 0.007 | 0.098 |
|  | ours_gnn: GNN v3, fast evaluation |  | 0.986 | 0.982 | 0.991 | 0.928 | 0.675 | 93.67 | 92.91 | 4.2 | 0.989 | 0.003 | 0.016 |

Each cell is the MEDIAN over the runs of that log and version (no time limit; a run stops after 50 generations without improvement). Best F1 = the highest F1 of those runs; Gap to best F1 = how far a run's F1 is below that best (median over the runs; largest = the worst run). Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
