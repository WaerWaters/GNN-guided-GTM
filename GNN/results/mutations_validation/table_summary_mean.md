| Log Name | Discovery Method | Runs | Runs without F1 | Objective (full log) | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (filtered log) | Time (s) | Best F1 | Gap to best F1 (mean) | Gap to best F1 (largest) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 90.88 | 0.974 | 0.987 | 0.962 | 0.898 | 0.421 | 91.23 | 9.1 | 0.987 | 0.013 | 0.043 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 91.21 | 0.979 | 0.989 | 0.970 | 0.891 | 0.419 | 91.46 | 10.1 | 0.996 | 0.016 | 0.048 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 91.18 | 0.980 | 0.987 | 0.973 | 0.906 | 0.428 | 91.44 | 12.3 | 0.994 | 0.014 | 0.045 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 90.94 | 0.976 | 0.988 | 0.964 | 0.890 | 0.427 | 91.24 | 11.7 | 0.985 | 0.009 | 0.039 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 91.37 | 0.982 | 0.988 | 0.976 | 0.899 | 0.423 | 91.60 | 9.8 | 0.996 | 0.014 | 0.048 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 0 | 91.25 | 0.980 | 0.989 | 0.971 | 0.887 | 0.421 | 91.52 | 10.9 | 0.997 | 0.017 | 0.049 |
| BPIC15_2f | base: baseline + final choice on the full log, fast evaluation | 22 | 5 | 80.72 | 0.830 | 0.983 | 0.739 | 0.898 | 0.635 | 80.92 | 25.7 | 0.981 | 0.150 | 0.521 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 3 | 83.54 | 0.895 | 0.982 | 0.837 | 0.896 | 0.561 | 83.58 | 19.8 | 0.981 | 0.086 | 0.322 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 6 | 86.98 | 0.959 | 0.985 | 0.938 | 0.917 | 0.487 | 86.96 | 20.4 | 0.981 | 0.021 | 0.190 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 11 | 84.04 | 0.942 | 0.983 | 0.910 | 0.883 | 0.578 | 84.11 | 23.2 | 0.980 | 0.038 | 0.190 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 5 | 85.59 | 0.933 | 0.986 | 0.896 | 0.903 | 0.567 | 85.57 | 28.2 | 0.981 | 0.048 | 0.285 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 12 | 85.62 | 0.948 | 0.982 | 0.922 | 0.894 | 0.570 | 85.64 | 25.2 | 0.980 | 0.033 | 0.189 |
| BPIC15_3f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 89.31 | 0.935 | 0.993 | 0.891 | 0.944 | 0.413 | 89.19 | 9.7 | 0.997 | 0.062 | 0.199 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 89.07 | 0.930 | 0.993 | 0.883 | 0.937 | 0.411 | 89.00 | 10.2 | 0.997 | 0.067 | 0.200 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 90.50 | 0.964 | 0.993 | 0.940 | 0.944 | 0.424 | 90.29 | 9.3 | 0.996 | 0.033 | 0.198 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 90.83 | 0.965 | 0.993 | 0.943 | 0.934 | 0.417 | 90.59 | 10.4 | 0.997 | 0.032 | 0.199 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 90.98 | 0.967 | 0.992 | 0.947 | 0.939 | 0.410 | 90.83 | 9.3 | 0.996 | 0.029 | 0.198 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 1 | 90.84 | 0.970 | 0.993 | 0.951 | 0.940 | 0.413 | 90.66 | 11.7 | 0.996 | 0.027 | 0.198 |
| BPIC15_4f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 89.72 | 0.945 | 0.994 | 0.904 | 0.925 | 0.407 | 89.83 | 8.4 | 0.977 | 0.032 | 0.180 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 88.80 | 0.927 | 0.993 | 0.878 | 0.919 | 0.413 | 89.02 | 9.5 | 0.972 | 0.045 | 0.175 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 90.72 | 0.966 | 0.993 | 0.941 | 0.933 | 0.415 | 90.75 | 10.1 | 0.992 | 0.026 | 0.100 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 89.30 | 0.935 | 0.993 | 0.893 | 0.920 | 0.413 | 89.51 | 10.0 | 0.994 | 0.059 | 0.329 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 88.81 | 0.926 | 0.994 | 0.875 | 0.927 | 0.412 | 88.91 | 8.0 | 0.996 | 0.070 | 0.198 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 1 | 89.76 | 0.952 | 0.993 | 0.919 | 0.926 | 0.420 | 89.96 | 9.8 | 0.992 | 0.040 | 0.195 |
| BPIC15_5f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 91.35 | 0.976 | 0.992 | 0.964 | 0.920 | 0.412 | 91.10 | 13.2 | 0.996 | 0.020 | 0.199 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 90.94 | 0.969 | 0.993 | 0.951 | 0.908 | 0.405 | 90.59 | 12.9 | 0.997 | 0.027 | 0.198 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 92.02 | 0.992 | 0.992 | 0.992 | 0.922 | 0.416 | 91.69 | 12.0 | 0.996 | 0.005 | 0.016 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 91.66 | 0.983 | 0.992 | 0.976 | 0.908 | 0.405 | 91.37 | 13.3 | 0.997 | 0.014 | 0.199 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 91.31 | 0.977 | 0.992 | 0.964 | 0.920 | 0.409 | 90.93 | 11.6 | 0.997 | 0.020 | 0.108 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 1 | 91.34 | 0.982 | 0.992 | 0.974 | 0.904 | 0.410 | 91.22 | 14.3 | 0.996 | 0.015 | 0.198 |
| Receipt | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 90.38 | 0.959 | 0.940 | 0.979 | 0.824 | 0.699 | 90.62 | 3.9 | 0.990 | 0.031 | 0.055 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 91.78 | 0.948 | 0.965 | 0.952 | 0.845 | 0.740 | 90.08 | 3.8 | 0.992 | 0.044 | 0.610 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 89.96 | 0.939 | 0.952 | 0.934 | 0.812 | 0.727 | 88.60 | 4.2 | 0.988 | 0.050 | 0.305 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 91.31 | 0.960 | 0.965 | 0.960 | 0.842 | 0.729 | 89.44 | 4.0 | 0.985 | 0.026 | 0.233 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 91.02 | 0.962 | 0.956 | 0.970 | 0.816 | 0.730 | 89.95 | 3.7 | 0.987 | 0.025 | 0.089 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 0 | 91.42 | 0.970 | 0.961 | 0.980 | 0.849 | 0.750 | 90.09 | 4.4 | 0.987 | 0.018 | 0.136 |
| HospBilling | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 93.51 | 0.987 | 0.978 | 0.997 | 0.954 | 0.704 | 93.42 | 3.3 | 0.991 | 0.004 | 0.041 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 93.42 | 0.988 | 0.977 | 1.000 | 0.951 | 0.694 | 93.15 | 3.5 | 0.992 | 0.004 | 0.012 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 93.53 | 0.988 | 0.977 | 1.000 | 0.955 | 0.702 | 93.54 | 3.4 | 0.993 | 0.005 | 0.012 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 93.26 | 0.987 | 0.977 | 0.997 | 0.954 | 0.680 | 93.37 | 3.6 | 0.992 | 0.005 | 0.044 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 93.54 | 0.990 | 0.980 | 1.000 | 0.956 | 0.690 | 93.50 | 3.6 | 0.992 | 0.002 | 0.008 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 0 | 93.55 | 0.989 | 0.978 | 1.000 | 0.951 | 0.688 | 93.59 | 3.5 | 0.992 | 0.003 | 0.006 |
| Average over all event logs | base: baseline + final choice on the full log, fast evaluation |  | 5 | 89.41 | 0.944 | 0.981 | 0.919 | 0.909 | 0.527 | 89.47 | 10.5 | 0.988 | 0.044 | 0.177 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks |  | 3 | 89.82 | 0.948 | 0.985 | 0.924 | 0.907 | 0.520 | 89.55 | 10.0 | 0.989 | 0.041 | 0.224 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position |  | 6 | 90.70 | 0.970 | 0.983 | 0.960 | 0.913 | 0.514 | 90.47 | 10.2 | 0.991 | 0.022 | 0.124 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations |  | 11 | 90.19 | 0.964 | 0.985 | 0.949 | 0.904 | 0.521 | 89.95 | 10.9 | 0.990 | 0.026 | 0.176 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type |  | 5 | 90.37 | 0.962 | 0.984 | 0.947 | 0.908 | 0.520 | 90.18 | 10.6 | 0.992 | 0.030 | 0.134 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type |  | 15 | 90.54 | 0.970 | 0.984 | 0.960 | 0.907 | 0.525 | 90.38 | 11.4 | 0.992 | 0.022 | 0.139 |

Each cell is the MEAN over the runs of that log and version (60 s per run: each run without a time limit stopped at 60 s, the tree it had then; stagnation limit 50). Best F1 = the highest F1 of those runs; Gap to best F1 = how far a run's F1 is below that best (mean over the runs; largest = the worst run). Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions; every run has it); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values. Runs without F1 = runs whose pm4py metrics did not finish within the time limit per metric (eval_timeout): F1 and pm4py's other metrics, and Best F1 and the gaps, are over the other runs only, the objective over all (Average: the sum).
