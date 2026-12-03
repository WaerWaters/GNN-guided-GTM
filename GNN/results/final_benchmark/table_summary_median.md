| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | gnn_old: BO on unknown logs | 22 | 0.994 | 0.988 | 1.000 | 0.888 | 0.626 | 93.59 | 93.71 | 8.0 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.993 | 0.986 | 1.000 | 0.888 | 0.618 | 93.55 | 93.63 | 3.9 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.987 | 1.000 | 0.887 | 0.642 | 93.71 | 93.73 | 10.4 | 100 % | 100 % | 100 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.993 | 0.987 | 1.000 | 0.888 | 0.625 | 93.57 | 93.65 | 10.0 | 100 % | 100 % | 100 % |
| 2020-dd | gnn_old: BO on unknown logs | 22 | 0.992 | 0.988 | 0.997 | 0.893 | 0.641 | 93.67 | 93.90 | 7.9 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.992 | 0.987 | 0.997 | 0.896 | 0.650 | 93.65 | 93.87 | 4.1 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.992 | 0.986 | 0.997 | 0.896 | 0.652 | 93.63 | 93.85 | 9.3 | 100 % | 100 % | 100 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.991 | 0.984 | 0.997 | 0.896 | 0.701 | 93.44 | 92.38 | 8.9 | 100 % | 100 % | 95 % |
| 2013-op | gnn_old: BO on unknown logs | 22 | 0.983 | 0.978 | 0.988 | 0.963 | 0.818 | 95.93 | 93.59 | 1.9 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.970 | 0.958 | 0.984 | 0.963 | 0.818 | 94.77 | 94.92 | 0.6 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.983 | 0.975 | 0.990 | 0.964 | 0.818 | 95.84 | 94.04 | 2.3 | 100 % | 100 % | 100 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.975 | 0.966 | 0.990 | 0.962 | 0.818 | 95.09 | 95.96 | 1.8 | 100 % | 100 % | 100 % |
| 2020-ptc | gnn_old: BO on unknown logs | 22 | 0.995 | 0.990 | 1.000 | 0.914 | 0.547 | 93.18 | 93.16 | 13.2 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.988 | 1.000 | 0.913 | 0.530 | 93.04 | 93.08 | 5.6 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.995 | 0.990 | 1.000 | 0.917 | 0.593 | 93.09 | 93.10 | 19.7 | 100 % | 100 % | 100 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.995 | 0.989 | 1.000 | 0.914 | 0.561 | 93.16 | 93.15 | 16.9 | 100 % | 100 % | 100 % |
| RTF | gnn_old: BO on unknown logs | 22 | 0.972 | 0.947 | 1.000 | 0.990 | 0.850 | 93.35 | 92.51 | 6.5 | 100 % | 95 % | 77 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.972 | 0.946 | 1.000 | 0.990 | 0.782 | 92.92 | 93.62 | 4.2 | 100 % | 82 % | 73 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.972 | 0.948 | 1.000 | 0.990 | 0.857 | 94.46 | 92.49 | 5.5 | 100 % | 100 % | 86 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.968 | 0.944 | 1.000 | 0.989 | 0.773 | 92.74 | 93.06 | 5.6 | 100 % | 86 % | 55 % |
| 2020-id | gnn_old: BO on unknown logs | 22 | 0.942 | 0.990 | 0.897 | 0.925 | 0.538 | 89.95 | 89.67 | 21.2 | 100 % | 100 % | 27 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.942 | 0.989 | 0.897 | 0.925 | 0.513 | 89.88 | 89.22 | 11.1 | 91 % | 91 % | 45 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.974 | 0.989 | 0.963 | 0.925 | 0.556 | 91.46 | 90.22 | 41.6 | 95 % | 95 % | 64 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.942 | 0.991 | 0.897 | 0.913 | 0.519 | 89.88 | 89.19 | 38.7 | 91 % | 91 % | 36 % |
| 2020-pl | gnn_old: BO on unknown logs | 22 | 0.994 | 0.989 | 0.998 | 0.857 | 0.438 | 92.33 | 91.78 | 48.0 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.991 | 0.985 | 0.998 | 0.856 | 0.456 | 91.91 | 91.66 | 26.5 | 95 % | 95 % | 95 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.990 | 0.998 | 0.860 | 0.438 | 92.40 | 91.78 | 57.3 | 100 % | 100 % | 100 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.990 | 0.998 | 0.872 | 0.451 | 92.31 | 91.66 | 60.2 | 100 % | 100 % | 100 % |
| 2013-i | gnn_old: BO on unknown logs | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 3.1 | 100 % | 100 % | 0 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.944 | 0.924 | 0.964 | 0.810 | 0.767 | 91.42 | 89.53 | 1.4 | 100 % | 82 % | 0 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.9 | 100 % | 100 % | 0 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.913 | 0.924 | 0.867 | 0.810 | 0.778 | 90.84 | 90.91 | 2.1 | 100 % | 59 % | 0 % |
| 2019 | gnn_old: BO on unknown logs | 22 | 0.991 | 0.983 | 0.999 | 0.906 | 0.487 | 92.12 | 91.82 | 36.3 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.990 | 0.982 | 0.998 | 0.919 | 0.491 | 92.01 | 91.89 | 22.1 | 100 % | 100 % | 95 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.992 | 0.985 | 0.998 | 0.934 | 0.494 | 92.24 | 91.92 | 53.8 | 95 % | 95 % | 91 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.991 | 0.984 | 0.998 | 0.919 | 0.486 | 92.22 | 91.96 | 52.2 | 100 % | 100 % | 91 % |
| 2017 | gnn_old: BO on unknown logs | 22 | 0.970 | 0.994 | 0.949 | 0.988 | 0.654 | 92.38 | 93.02 | 62.8 | 100 % | 68 % | 64 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.965 | 0.992 | 0.949 | 0.987 | 0.609 | 91.83 | 92.25 | 62.3 | 100 % | 59 % | 55 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.969 | 0.990 | 0.949 | 0.987 | 0.625 | 92.25 | 92.89 | 62.3 | 100 % | 77 % | 59 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.887 | 0.979 | 0.803 | 0.987 | 0.650 | 87.33 | 87.53 | 63.0 | 95 % | 45 % | 23 % |
| Average over all event logs | gnn_old: BO on unknown logs |  | 0.977 | 0.976 | 0.979 | 0.916 | 0.638 | 92.79 | 92.39 | 20.9 | 100 % | 96 % | 77 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.975 | 0.974 | 0.979 | 0.914 | 0.623 | 92.50 | 92.37 | 14.2 | 99 % | 91 % | 76 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.981 | 0.976 | 0.986 | 0.920 | 0.645 | 93.05 | 92.47 | 26.5 | 99 % | 97 % | 80 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.965 | 0.974 | 0.955 | 0.915 | 0.636 | 92.06 | 91.95 | 26.0 | 99 % | 88 % | 70 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
