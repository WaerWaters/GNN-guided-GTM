| Log Name | Discovery Method | Runs | Runs without F1 | Objective (full log) | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (filtered log) | Time (s) | Best F1 | Gap to best F1 (median) | Gap to best F1 (largest) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 91.01 | 0.978 | 0.989 | 0.969 | 0.897 | 0.418 | 91.46 | 9.1 | 0.987 | 0.009 | 0.043 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 91.36 | 0.982 | 0.989 | 0.977 | 0.889 | 0.419 | 91.55 | 10.6 | 0.996 | 0.013 | 0.048 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 91.41 | 0.984 | 0.988 | 0.977 | 0.905 | 0.421 | 91.57 | 11.4 | 0.994 | 0.010 | 0.045 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 91.13 | 0.981 | 0.989 | 0.977 | 0.892 | 0.422 | 91.51 | 10.3 | 0.985 | 0.005 | 0.039 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 91.40 | 0.984 | 0.989 | 0.979 | 0.896 | 0.422 | 91.59 | 8.8 | 0.996 | 0.012 | 0.048 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 0 | 91.41 | 0.983 | 0.990 | 0.977 | 0.889 | 0.420 | 91.67 | 10.8 | 0.997 | 0.013 | 0.049 |
| BPIC15_2f | base: baseline + final choice on the full log, fast evaluation | 22 | 5 | 78.30 | 0.797 | 0.986 | 0.667 | 0.894 | 0.689 | 78.51 | 24.2 | 0.981 | 0.184 | 0.521 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 3 | 85.30 | 0.977 | 0.990 | 0.968 | 0.892 | 0.677 | 85.17 | 20.0 | 0.981 | 0.004 | 0.322 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 6 | 88.44 | 0.980 | 0.993 | 0.966 | 0.930 | 0.401 | 88.11 | 18.7 | 0.981 | 0.001 | 0.190 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 11 | 84.90 | 0.978 | 0.987 | 0.966 | 0.879 | 0.678 | 84.94 | 24.4 | 0.980 | 0.002 | 0.190 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 5 | 85.21 | 0.974 | 0.987 | 0.968 | 0.902 | 0.685 | 85.12 | 28.8 | 0.981 | 0.006 | 0.285 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 12 | 85.14 | 0.975 | 0.976 | 0.967 | 0.885 | 0.686 | 85.14 | 24.1 | 0.980 | 0.005 | 0.189 |
| BPIC15_3f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 90.89 | 0.969 | 0.993 | 0.946 | 0.948 | 0.408 | 90.81 | 9.6 | 0.997 | 0.028 | 0.199 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 90.75 | 0.964 | 0.993 | 0.938 | 0.948 | 0.412 | 90.84 | 9.9 | 0.997 | 0.033 | 0.200 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 91.55 | 0.978 | 0.993 | 0.963 | 0.948 | 0.414 | 91.20 | 8.7 | 0.996 | 0.018 | 0.198 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 91.49 | 0.978 | 0.993 | 0.963 | 0.937 | 0.418 | 91.11 | 10.3 | 0.997 | 0.019 | 0.199 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 91.53 | 0.978 | 0.993 | 0.963 | 0.937 | 0.409 | 91.22 | 8.7 | 0.996 | 0.018 | 0.198 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 1 | 91.53 | 0.980 | 0.993 | 0.968 | 0.947 | 0.412 | 91.17 | 9.8 | 0.996 | 0.016 | 0.198 |
| BPIC15_4f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 91.06 | 0.970 | 0.994 | 0.947 | 0.932 | 0.403 | 91.34 | 8.3 | 0.977 | 0.007 | 0.180 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 90.91 | 0.970 | 0.994 | 0.947 | 0.927 | 0.409 | 91.20 | 9.7 | 0.972 | 0.002 | 0.175 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 91.08 | 0.970 | 0.994 | 0.947 | 0.927 | 0.408 | 91.37 | 9.2 | 0.992 | 0.022 | 0.100 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 90.98 | 0.970 | 0.994 | 0.947 | 0.917 | 0.412 | 91.30 | 9.9 | 0.994 | 0.025 | 0.329 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 90.99 | 0.970 | 0.995 | 0.947 | 0.927 | 0.409 | 91.29 | 7.8 | 0.996 | 0.026 | 0.198 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 1 | 91.01 | 0.970 | 0.994 | 0.947 | 0.928 | 0.413 | 91.24 | 9.9 | 0.992 | 0.022 | 0.195 |
| BPIC15_5f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 91.94 | 0.991 | 0.993 | 0.989 | 0.924 | 0.410 | 92.06 | 13.3 | 0.996 | 0.006 | 0.199 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 91.54 | 0.981 | 0.993 | 0.969 | 0.914 | 0.403 | 90.93 | 12.1 | 0.997 | 0.015 | 0.198 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 92.31 | 0.995 | 0.993 | 0.999 | 0.921 | 0.408 | 92.09 | 11.4 | 0.996 | 0.001 | 0.016 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 92.29 | 0.995 | 0.993 | 0.999 | 0.908 | 0.405 | 92.05 | 12.8 | 0.997 | 0.002 | 0.199 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 91.58 | 0.982 | 0.993 | 0.971 | 0.925 | 0.404 | 91.08 | 11.2 | 0.997 | 0.015 | 0.108 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 1 | 92.04 | 0.994 | 0.993 | 0.997 | 0.905 | 0.408 | 92.08 | 13.5 | 0.996 | 0.003 | 0.198 |
| Receipt | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 90.60 | 0.962 | 0.946 | 0.989 | 0.837 | 0.676 | 91.56 | 3.7 | 0.990 | 0.028 | 0.055 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 91.89 | 0.979 | 0.964 | 0.997 | 0.849 | 0.752 | 90.73 | 3.5 | 0.992 | 0.013 | 0.610 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 90.38 | 0.961 | 0.959 | 0.978 | 0.830 | 0.726 | 90.32 | 3.4 | 0.988 | 0.027 | 0.305 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 91.57 | 0.977 | 0.965 | 0.991 | 0.845 | 0.720 | 90.13 | 3.9 | 0.985 | 0.008 | 0.233 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 91.35 | 0.969 | 0.960 | 0.995 | 0.839 | 0.735 | 90.94 | 3.8 | 0.987 | 0.018 | 0.089 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 0 | 91.79 | 0.974 | 0.961 | 0.996 | 0.852 | 0.759 | 90.84 | 4.0 | 0.987 | 0.014 | 0.136 |
| HospBilling | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 93.65 | 0.989 | 0.979 | 1.000 | 0.955 | 0.698 | 93.61 | 3.1 | 0.991 | 0.002 | 0.041 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 93.43 | 0.989 | 0.979 | 1.000 | 0.956 | 0.686 | 93.45 | 3.2 | 0.992 | 0.002 | 0.012 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 93.48 | 0.989 | 0.978 | 1.000 | 0.954 | 0.704 | 93.60 | 3.0 | 0.993 | 0.004 | 0.012 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 93.42 | 0.989 | 0.979 | 1.000 | 0.956 | 0.679 | 93.55 | 3.3 | 0.992 | 0.003 | 0.044 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 93.56 | 0.990 | 0.981 | 1.000 | 0.956 | 0.682 | 93.64 | 3.2 | 0.992 | 0.002 | 0.008 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 0 | 93.51 | 0.989 | 0.979 | 1.000 | 0.955 | 0.671 | 93.61 | 3.2 | 0.992 | 0.003 | 0.006 |
| Average over all event logs | base: baseline + final choice on the full log, fast evaluation |  | 5 | 89.64 | 0.951 | 0.983 | 0.929 | 0.912 | 0.529 | 89.91 | 10.2 | 0.988 | 0.038 | 0.177 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks |  | 3 | 90.74 | 0.978 | 0.986 | 0.971 | 0.911 | 0.537 | 90.55 | 9.8 | 0.989 | 0.012 | 0.224 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position |  | 6 | 91.23 | 0.980 | 0.985 | 0.976 | 0.917 | 0.497 | 91.18 | 9.4 | 0.991 | 0.012 | 0.124 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations |  | 11 | 90.82 | 0.981 | 0.986 | 0.978 | 0.905 | 0.534 | 90.66 | 10.7 | 0.990 | 0.009 | 0.176 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type |  | 5 | 90.80 | 0.978 | 0.985 | 0.975 | 0.912 | 0.535 | 90.70 | 10.3 | 0.992 | 0.014 | 0.134 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type |  | 15 | 90.92 | 0.981 | 0.984 | 0.979 | 0.909 | 0.538 | 90.82 | 10.8 | 0.992 | 0.011 | 0.139 |

Each cell is the MEDIAN over the runs of that log and version (60 s per run: each run without a time limit stopped at 60 s, the tree it had then; stagnation limit 50). Best F1 = the highest F1 of those runs; Gap to best F1 = how far a run's F1 is below that best (median over the runs; largest = the worst run). Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions; every run has it); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values. Runs without F1 = runs whose pm4py metrics did not finish within the time limit per metric (eval_timeout): F1 and pm4py's other metrics, and Best F1 and the gaps, are over the other runs only, the objective over all (Average: the sum).
