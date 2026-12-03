| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | gnn_old: BO on unknown logs | 22 | 0.994 | 0.987 | 1.000 | 0.886 | 0.629 | 93.62 | 93.72 | 8.9 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.993 | 0.986 | 1.000 | 0.884 | 0.620 | 93.53 | 93.62 | 4.0 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.993 | 0.987 | 1.000 | 0.886 | 0.646 | 93.67 | 93.69 | 12.1 | 100 % | 100 % | 100 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.993 | 0.987 | 1.000 | 0.882 | 0.618 | 93.54 | 93.60 | 10.6 | 100 % | 100 % | 100 % |
| 2020-dd | gnn_old: BO on unknown logs | 22 | 0.992 | 0.986 | 0.997 | 0.890 | 0.646 | 93.63 | 93.57 | 8.2 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.990 | 0.984 | 0.995 | 0.896 | 0.661 | 93.50 | 93.39 | 4.1 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.990 | 0.983 | 0.998 | 0.882 | 0.666 | 93.46 | 93.19 | 10.6 | 100 % | 100 % | 100 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.985 | 0.978 | 0.993 | 0.896 | 0.688 | 93.15 | 92.50 | 9.0 | 100 % | 100 % | 95 % |
| 2013-op | gnn_old: BO on unknown logs | 22 | 0.983 | 0.978 | 0.989 | 0.963 | 0.818 | 95.93 | 93.58 | 1.9 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.971 | 0.958 | 0.986 | 0.962 | 0.818 | 94.83 | 94.96 | 0.7 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.980 | 0.971 | 0.988 | 0.963 | 0.818 | 95.60 | 93.91 | 2.4 | 100 % | 100 % | 100 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.976 | 0.962 | 0.990 | 0.943 | 0.796 | 94.74 | 95.38 | 1.9 | 100 % | 100 % | 100 % |
| 2020-ptc | gnn_old: BO on unknown logs | 22 | 0.995 | 0.990 | 1.000 | 0.912 | 0.555 | 93.20 | 93.17 | 13.7 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.988 | 1.000 | 0.911 | 0.534 | 93.03 | 93.06 | 6.0 | 100 % | 100 % | 100 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.988 | 1.000 | 0.914 | 0.583 | 93.06 | 92.94 | 21.8 | 100 % | 100 % | 100 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.988 | 1.000 | 0.912 | 0.571 | 93.11 | 93.08 | 19.7 | 100 % | 100 % | 100 % |
| RTF | gnn_old: BO on unknown logs | 22 | 0.959 | 0.944 | 0.976 | 0.985 | 0.833 | 93.14 | 92.79 | 6.5 | 100 % | 95 % | 77 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.952 | 0.935 | 0.969 | 0.985 | 0.788 | 91.92 | 92.93 | 4.3 | 100 % | 82 % | 73 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.967 | 0.945 | 0.990 | 0.990 | 0.851 | 93.82 | 92.66 | 5.7 | 100 % | 100 % | 86 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.941 | 0.938 | 0.946 | 0.989 | 0.775 | 91.17 | 92.82 | 6.3 | 100 % | 86 % | 55 % |
| 2020-id | gnn_old: BO on unknown logs | 22 | 0.947 | 0.990 | 0.907 | 0.914 | 0.548 | 90.17 | 89.71 | 23.4 | 100 % | 100 % | 27 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.901 | 0.989 | 0.862 | 0.916 | 0.513 | 88.64 | 89.48 | 12.5 | 91 % | 91 % | 45 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.942 | 0.986 | 0.920 | 0.920 | 0.574 | 91.28 | 90.71 | 42.4 | 95 % | 95 % | 64 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.926 | 0.990 | 0.892 | 0.915 | 0.532 | 89.62 | 89.94 | 38.7 | 91 % | 91 % | 36 % |
| 2020-pl | gnn_old: BO on unknown logs | 22 | 0.992 | 0.988 | 0.996 | 0.854 | 0.444 | 92.20 | 91.73 | 47.5 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.980 | 0.986 | 0.978 | 0.853 | 0.460 | 91.53 | 91.11 | 27.8 | 95 % | 95 % | 95 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.990 | 0.998 | 0.857 | 0.443 | 92.32 | 91.72 | 55.9 | 100 % | 100 % | 100 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.994 | 0.989 | 0.998 | 0.859 | 0.455 | 92.21 | 91.58 | 58.3 | 100 % | 100 % | 100 % |
| 2013-i | gnn_old: BO on unknown logs | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 3.1 | 100 % | 100 % | 0 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.929 | 0.932 | 0.929 | 0.831 | 0.792 | 91.15 | 90.09 | 1.5 | 100 % | 82 % | 0 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.940 | 0.918 | 0.964 | 0.838 | 0.778 | 91.38 | 90.72 | 2.9 | 100 % | 100 % | 0 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.915 | 0.935 | 0.898 | 0.853 | 0.813 | 90.80 | 90.55 | 2.4 | 100 % | 59 % | 0 % |
| 2019 | gnn_old: BO on unknown logs | 22 | 0.991 | 0.983 | 0.998 | 0.907 | 0.489 | 92.09 | 91.59 | 38.1 | 100 % | 100 % | 100 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.985 | 0.982 | 0.990 | 0.917 | 0.490 | 91.79 | 91.80 | 21.5 | 100 % | 100 % | 95 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.976 | 0.983 | 0.973 | 0.930 | 0.497 | 91.72 | 91.52 | 52.0 | 95 % | 95 % | 91 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.983 | 0.982 | 0.984 | 0.925 | 0.489 | 91.67 | 91.65 | 51.8 | 100 % | 100 % | 91 % |
| 2017 | gnn_old: BO on unknown logs | 22 | 0.942 | 0.993 | 0.898 | 0.984 | 0.647 | 90.87 | 91.18 | 60.6 | 100 % | 68 % | 64 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.933 | 0.990 | 0.885 | 0.977 | 0.620 | 90.23 | 90.54 | 57.7 | 100 % | 59 % | 55 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.942 | 0.989 | 0.901 | 0.983 | 0.635 | 90.79 | 91.05 | 59.2 | 100 % | 77 % | 59 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | 22 | 0.898 | 0.977 | 0.838 | 0.981 | 0.638 | 87.66 | 87.83 | 63.1 | 95 % | 45 % | 23 % |
| Average over all event logs | gnn_old: BO on unknown logs |  | 0.973 | 0.976 | 0.973 | 0.913 | 0.639 | 92.62 | 92.17 | 21.2 | 100 % | 96 % | 77 % |
|  | gnn_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.963 | 0.973 | 0.959 | 0.913 | 0.630 | 92.02 | 92.10 | 14.0 | 99 % | 91 % | 76 % |
|  | baseline: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.972 | 0.974 | 0.973 | 0.916 | 0.649 | 92.71 | 92.21 | 26.5 | 99 % | 97 % | 80 % |
|  | random_bo: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |  | 0.961 | 0.973 | 0.954 | 0.915 | 0.637 | 91.77 | 91.89 | 26.2 | 99 % | 88 % | 70 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
