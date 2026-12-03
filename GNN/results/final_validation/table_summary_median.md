| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_old: BO on unknown logs | 22 | 0.983 | 0.988 | 0.977 | 0.897 | 0.416 | 91.45 | 91.69 | 48.3 | 100 % | 100 % | 95 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.984 | 0.989 | 0.981 | 0.856 | 0.422 | 91.29 | 91.44 | 22.5 | 91 % | 86 % | 86 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.977 | 0.986 | 0.977 | 0.890 | 0.428 | 91.06 | 91.35 | 60.2 | 100 % | 100 % | 91 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.971 | 0.985 | 0.955 | 0.894 | 0.443 | 90.42 | 90.71 | 60.2 | 91 % | 86 % | 86 % |
| BPIC15_2f | gnn_old: BO on unknown logs | 22 | 0.980 | 0.992 | 0.968 | 0.899 | 0.390 | 91.45 | 91.11 | 60.2 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.980 | 0.992 | 0.968 | 0.885 | 0.395 | 91.43 | 90.92 | 35.6 | 77 % | 77 % | 77 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.785 | 0.945 | 0.667 | 0.901 | 0.662 | 78.03 | 79.12 | 60.2 | 36 % | 27 % | 9 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.935 | 0.972 | 0.951 | 0.894 | 0.663 | 83.72 | 83.37 | 60.2 | 73 % | 55 % | 45 % |
| BPIC15_3f | gnn_old: BO on unknown logs | 22 | 0.978 | 0.993 | 0.963 | 0.948 | 0.404 | 91.54 | 91.13 | 37.1 | 100 % | 100 % | 86 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.989 | 0.991 | 0.991 | 0.934 | 0.403 | 92.10 | 91.92 | 20.5 | 95 % | 95 % | 82 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.904 | 0.993 | 0.830 | 0.934 | 0.410 | 87.55 | 87.26 | 60.3 | 77 % | 77 % | 41 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.991 | 0.991 | 0.991 | 0.935 | 0.433 | 92.00 | 91.82 | 60.5 | 100 % | 91 % | 91 % |
| BPIC15_4f | gnn_old: BO on unknown logs | 22 | 0.970 | 0.994 | 0.949 | 0.938 | 0.403 | 91.07 | 91.32 | 44.6 | 100 % | 82 % | 82 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.892 | 0.991 | 0.810 | 0.916 | 0.413 | 86.84 | 87.72 | 19.4 | 100 % | 23 % | 23 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.970 | 0.991 | 0.947 | 0.939 | 0.453 | 90.38 | 90.41 | 60.2 | 86 % | 77 % | 77 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.970 | 0.994 | 0.947 | 0.927 | 0.422 | 90.87 | 90.71 | 60.2 | 82 % | 73 % | 73 % |
| BPIC15_5f | gnn_old: BO on unknown logs | 22 | 0.992 | 0.992 | 0.993 | 0.924 | 0.404 | 92.01 | 92.07 | 46.8 | 95 % | 95 % | 91 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.974 | 0.993 | 0.957 | 0.897 | 0.396 | 91.20 | 91.00 | 27.5 | 55 % | 55 % | 55 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.981 | 0.990 | 0.983 | 0.907 | 0.451 | 90.72 | 90.20 | 60.2 | 95 % | 91 % | 91 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.986 | 0.986 | 0.993 | 0.906 | 0.464 | 90.82 | 90.74 | 60.2 | 100 % | 100 % | 100 % |
| Receipt | gnn_old: BO on unknown logs | 22 | 0.962 | 0.955 | 0.967 | 0.832 | 0.684 | 90.57 | 90.74 | 18.4 | 100 % | 100 % | 77 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.961 | 0.951 | 0.957 | 0.813 | 0.658 | 90.30 | 89.45 | 12.3 | 82 % | 82 % | 64 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.953 | 0.936 | 0.977 | 0.845 | 0.649 | 89.93 | 91.36 | 23.7 | 100 % | 95 % | 55 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.958 | 0.950 | 0.957 | 0.843 | 0.636 | 90.36 | 90.79 | 22.7 | 100 % | 100 % | 64 % |
| HospBilling | gnn_old: BO on unknown logs | 22 | 0.991 | 0.981 | 1.000 | 0.957 | 0.676 | 93.58 | 93.63 | 12.8 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.987 | 0.975 | 1.000 | 0.954 | 0.673 | 93.35 | 93.54 | 6.4 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.989 | 0.978 | 1.000 | 0.955 | 0.705 | 93.53 | 93.60 | 14.1 | 100 % | 100 % | 100 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.989 | 0.979 | 1.000 | 0.955 | 0.682 | 93.52 | 93.76 | 10.3 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_old: BO on unknown logs |  | 0.979 | 0.985 | 0.974 | 0.914 | 0.482 | 91.67 | 91.67 | 38.3 | 99 % | 97 % | 90 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.967 | 0.983 | 0.952 | 0.894 | 0.480 | 90.93 | 90.85 | 20.6 | 86 % | 74 % | 69 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.937 | 0.974 | 0.911 | 0.910 | 0.537 | 88.74 | 89.04 | 48.4 | 85 % | 81 % | 66 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.972 | 0.979 | 0.971 | 0.908 | 0.535 | 90.25 | 90.27 | 47.8 | 92 % | 86 % | 80 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
