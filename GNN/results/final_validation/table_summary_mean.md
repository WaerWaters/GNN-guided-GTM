| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_old: BO on unknown logs | 22 | 0.979 | 0.988 | 0.971 | 0.895 | 0.414 | 91.27 | 91.64 | 47.0 | 100 % | 100 % | 95 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.944 | 0.988 | 0.922 | 0.854 | 0.422 | 89.89 | 91.08 | 23.3 | 91 % | 86 % | 86 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.975 | 0.984 | 0.967 | 0.890 | 0.438 | 90.70 | 91.07 | 59.4 | 100 % | 100 % | 91 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.958 | 0.984 | 0.937 | 0.892 | 0.449 | 89.90 | 90.16 | 57.9 | 91 % | 86 % | 86 % |
| BPIC15_2f | gnn_old: BO on unknown logs | 22 | 0.977 | 0.986 | 0.967 | 0.883 | 0.427 | 90.21 | 90.14 | 56.9 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.929 | 0.983 | 0.892 | 0.875 | 0.480 | 86.78 | 86.66 | 39.3 | 77 % | 77 % | 77 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.820 | 0.941 | 0.739 | 0.901 | 0.653 | 77.62 | 78.67 | 60.3 | 36 % | 27 % | 9 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.889 | 0.966 | 0.839 | 0.889 | 0.589 | 82.17 | 82.35 | 60.3 | 73 % | 55 % | 45 % |
| BPIC15_3f | gnn_old: BO on unknown logs | 22 | 0.972 | 0.992 | 0.954 | 0.949 | 0.406 | 91.21 | 90.93 | 38.3 | 100 % | 100 % | 86 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.955 | 0.990 | 0.934 | 0.924 | 0.407 | 90.48 | 91.07 | 21.0 | 95 % | 95 % | 82 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.910 | 0.989 | 0.851 | 0.924 | 0.425 | 87.59 | 87.43 | 58.1 | 77 % | 77 % | 41 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.982 | 0.987 | 0.977 | 0.935 | 0.452 | 91.30 | 91.43 | 59.3 | 100 % | 91 % | 91 % |
| BPIC15_4f | gnn_old: BO on unknown logs | 22 | 0.957 | 0.993 | 0.925 | 0.936 | 0.409 | 90.29 | 90.42 | 47.1 | 100 % | 82 % | 82 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.910 | 0.990 | 0.843 | 0.907 | 0.412 | 87.62 | 88.18 | 20.1 | 100 % | 23 % | 23 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.939 | 0.988 | 0.900 | 0.931 | 0.451 | 88.85 | 88.96 | 58.6 | 86 % | 77 % | 77 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.932 | 0.992 | 0.885 | 0.928 | 0.423 | 88.92 | 88.90 | 55.8 | 82 % | 73 % | 73 % |
| BPIC15_5f | gnn_old: BO on unknown logs | 22 | 0.976 | 0.992 | 0.963 | 0.919 | 0.406 | 91.29 | 91.13 | 46.0 | 95 % | 95 % | 91 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.900 | 0.993 | 0.839 | 0.899 | 0.395 | 87.64 | 88.04 | 27.2 | 55 % | 55 % | 55 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.970 | 0.981 | 0.962 | 0.903 | 0.473 | 89.73 | 89.53 | 60.0 | 95 % | 91 % | 91 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.985 | 0.984 | 0.986 | 0.904 | 0.471 | 90.67 | 90.56 | 60.2 | 100 % | 100 % | 100 % |
| Receipt | gnn_old: BO on unknown logs | 22 | 0.962 | 0.956 | 0.969 | 0.802 | 0.676 | 90.63 | 90.36 | 20.9 | 100 % | 100 % | 77 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.921 | 0.951 | 0.907 | 0.802 | 0.660 | 89.36 | 88.97 | 13.2 | 82 % | 82 % | 64 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.953 | 0.940 | 0.967 | 0.837 | 0.680 | 89.76 | 90.63 | 23.5 | 100 % | 95 % | 55 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.957 | 0.950 | 0.964 | 0.823 | 0.665 | 89.98 | 89.99 | 23.1 | 100 % | 100 % | 64 % |
| HospBilling | gnn_old: BO on unknown logs | 22 | 0.990 | 0.979 | 1.000 | 0.954 | 0.687 | 93.54 | 93.51 | 13.3 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.987 | 0.974 | 1.000 | 0.949 | 0.669 | 93.24 | 93.16 | 6.8 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.987 | 0.978 | 0.997 | 0.955 | 0.706 | 93.49 | 93.46 | 15.0 | 100 % | 100 % | 100 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.988 | 0.977 | 1.000 | 0.954 | 0.685 | 93.48 | 93.53 | 12.1 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_old: BO on unknown logs |  | 0.973 | 0.984 | 0.964 | 0.905 | 0.489 | 91.20 | 91.16 | 38.5 | 99 % | 97 % | 90 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.935 | 0.981 | 0.905 | 0.887 | 0.492 | 89.29 | 89.59 | 21.6 | 86 % | 74 % | 69 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.936 | 0.972 | 0.912 | 0.906 | 0.546 | 88.25 | 88.54 | 47.8 | 85 % | 81 % | 66 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.956 | 0.977 | 0.941 | 0.904 | 0.533 | 89.49 | 89.56 | 46.9 | 92 % | 86 % | 80 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
