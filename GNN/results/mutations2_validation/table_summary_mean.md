| Log Name | Discovery Method | Runs | Runs without F1 | Objective (full log) | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (filtered log) | Time (s) | Best F1 | Gap to best F1 (mean) | Gap to best F1 (largest) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 91.11 | 0.977 | 0.988 | 0.967 | 0.900 | 0.419 | 91.43 | 9.5 | 0.996 | 0.019 | 0.049 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 91.20 | 0.979 | 0.989 | 0.969 | 0.891 | 0.423 | 91.46 | 10.5 | 0.995 | 0.016 | 0.048 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 91.18 | 0.979 | 0.988 | 0.971 | 0.902 | 0.424 | 91.47 | 12.4 | 0.996 | 0.017 | 0.048 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 91.19 | 0.978 | 0.990 | 0.968 | 0.896 | 0.421 | 91.53 | 11.1 | 0.996 | 0.017 | 0.047 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 91.22 | 0.978 | 0.988 | 0.968 | 0.909 | 0.417 | 91.55 | 9.4 | 0.996 | 0.018 | 0.048 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 0 | 90.47 | 0.964 | 0.989 | 0.946 | 0.883 | 0.419 | 90.72 | 9.5 | 0.997 | 0.032 | 0.199 |
| BPIC15_2f | base: baseline + final choice on the full log, fast evaluation | 22 | 4 | 82.21 | 0.883 | 0.983 | 0.815 | 0.903 | 0.586 | 82.31 | 20.6 | 0.982 | 0.099 | 0.320 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 5 | 83.18 | 0.868 | 0.984 | 0.797 | 0.886 | 0.563 | 83.18 | 19.9 | 0.980 | 0.112 | 0.392 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 5 | 85.58 | 0.932 | 0.982 | 0.893 | 0.903 | 0.549 | 85.67 | 22.8 | 0.980 | 0.048 | 0.196 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 9 | 84.27 | 0.952 | 0.978 | 0.931 | 0.890 | 0.594 | 84.32 | 24.4 | 0.981 | 0.029 | 0.186 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 5 | 84.94 | 0.922 | 0.984 | 0.874 | 0.906 | 0.533 | 84.97 | 24.1 | 0.981 | 0.059 | 0.195 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 13 | 85.13 | 0.952 | 0.980 | 0.929 | 0.879 | 0.622 | 85.21 | 28.6 | 0.980 | 0.027 | 0.104 |
| BPIC15_3f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 90.13 | 0.954 | 0.991 | 0.925 | 0.944 | 0.421 | 89.89 | 9.7 | 0.997 | 0.043 | 0.200 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 88.44 | 0.918 | 0.993 | 0.862 | 0.935 | 0.410 | 88.39 | 9.6 | 0.992 | 0.074 | 0.196 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 89.48 | 0.945 | 0.992 | 0.907 | 0.945 | 0.423 | 89.37 | 9.5 | 0.996 | 0.052 | 0.199 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 91.22 | 0.972 | 0.993 | 0.956 | 0.936 | 0.416 | 91.05 | 10.2 | 0.997 | 0.025 | 0.199 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 91.05 | 0.969 | 0.993 | 0.949 | 0.941 | 0.412 | 90.79 | 9.4 | 0.997 | 0.028 | 0.199 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 1 | 89.97 | 0.952 | 0.992 | 0.920 | 0.922 | 0.410 | 89.82 | 11.0 | 0.997 | 0.045 | 0.199 |
| BPIC15_4f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 90.22 | 0.955 | 0.994 | 0.923 | 0.934 | 0.417 | 90.30 | 8.7 | 0.991 | 0.036 | 0.193 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 89.88 | 0.948 | 0.993 | 0.912 | 0.924 | 0.412 | 89.98 | 8.8 | 0.984 | 0.036 | 0.186 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 90.98 | 0.969 | 0.994 | 0.946 | 0.939 | 0.412 | 91.21 | 10.7 | 0.994 | 0.025 | 0.101 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 90.25 | 0.955 | 0.993 | 0.926 | 0.923 | 0.416 | 90.41 | 10.8 | 0.991 | 0.036 | 0.326 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 89.42 | 0.939 | 0.993 | 0.897 | 0.934 | 0.417 | 89.51 | 8.1 | 0.993 | 0.054 | 0.196 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 0 | 90.20 | 0.956 | 0.993 | 0.927 | 0.933 | 0.423 | 90.26 | 9.7 | 0.992 | 0.036 | 0.195 |
| BPIC15_5f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 91.03 | 0.971 | 0.992 | 0.956 | 0.916 | 0.411 | 90.83 | 13.1 | 0.997 | 0.025 | 0.199 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 91.18 | 0.975 | 0.992 | 0.961 | 0.911 | 0.411 | 90.91 | 13.6 | 0.997 | 0.022 | 0.199 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 91.99 | 0.990 | 0.993 | 0.987 | 0.915 | 0.409 | 91.68 | 12.0 | 0.997 | 0.007 | 0.017 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 91.31 | 0.977 | 0.992 | 0.966 | 0.910 | 0.409 | 91.00 | 12.9 | 0.996 | 0.019 | 0.199 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 91.12 | 0.973 | 0.993 | 0.958 | 0.919 | 0.409 | 90.86 | 11.9 | 0.997 | 0.023 | 0.199 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 1 | 91.79 | 0.991 | 0.993 | 0.990 | 0.901 | 0.411 | 91.55 | 13.2 | 0.997 | 0.005 | 0.017 |
| Receipt | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 90.52 | 0.961 | 0.944 | 0.979 | 0.810 | 0.706 | 90.21 | 3.8 | 0.984 | 0.023 | 0.044 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 91.81 | 0.963 | 0.964 | 0.969 | 0.839 | 0.747 | 89.66 | 4.3 | 0.989 | 0.026 | 0.286 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 90.88 | 0.957 | 0.960 | 0.958 | 0.819 | 0.710 | 89.57 | 4.1 | 0.988 | 0.031 | 0.147 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 90.59 | 0.951 | 0.965 | 0.945 | 0.846 | 0.728 | 88.83 | 3.5 | 0.990 | 0.038 | 0.249 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 90.78 | 0.962 | 0.958 | 0.967 | 0.818 | 0.696 | 90.09 | 3.8 | 0.988 | 0.026 | 0.079 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 0 | 91.20 | 0.964 | 0.963 | 0.969 | 0.846 | 0.756 | 89.66 | 3.5 | 0.987 | 0.023 | 0.136 |
| HospBilling | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 93.45 | 0.988 | 0.978 | 0.997 | 0.956 | 0.707 | 93.35 | 3.4 | 0.992 | 0.004 | 0.042 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 93.36 | 0.989 | 0.979 | 1.000 | 0.953 | 0.672 | 93.31 | 3.4 | 0.992 | 0.003 | 0.009 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 93.51 | 0.988 | 0.976 | 1.000 | 0.954 | 0.711 | 93.38 | 3.5 | 0.992 | 0.004 | 0.009 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 93.37 | 0.988 | 0.976 | 1.000 | 0.953 | 0.681 | 93.38 | 3.6 | 0.992 | 0.004 | 0.008 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 93.65 | 0.989 | 0.979 | 1.000 | 0.954 | 0.695 | 93.60 | 3.7 | 0.991 | 0.002 | 0.008 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 0 | 93.44 | 0.988 | 0.977 | 1.000 | 0.955 | 0.694 | 93.41 | 3.5 | 0.992 | 0.004 | 0.009 |
| Average over all event logs | base: baseline + final choice on the full log, fast evaluation |  | 4 | 89.81 | 0.956 | 0.982 | 0.937 | 0.909 | 0.524 | 89.76 | 9.8 | 0.991 | 0.036 | 0.150 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks |  | 5 | 89.87 | 0.949 | 0.985 | 0.924 | 0.905 | 0.520 | 89.55 | 10.0 | 0.990 | 0.041 | 0.188 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position |  | 5 | 90.52 | 0.966 | 0.984 | 0.952 | 0.911 | 0.520 | 90.34 | 10.7 | 0.992 | 0.026 | 0.102 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations |  | 9 | 90.32 | 0.968 | 0.984 | 0.956 | 0.908 | 0.524 | 90.07 | 10.9 | 0.992 | 0.024 | 0.173 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type |  | 5 | 90.31 | 0.962 | 0.984 | 0.945 | 0.912 | 0.511 | 90.19 | 10.1 | 0.992 | 0.030 | 0.132 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type |  | 15 | 90.31 | 0.967 | 0.984 | 0.954 | 0.903 | 0.534 | 90.09 | 11.3 | 0.992 | 0.025 | 0.123 |

Each cell is the MEAN over the runs of that log and version (60 s per run: each run without a time limit stopped at 60 s, the tree it had then; stagnation limit 50). Best F1 = the highest F1 of those runs; Gap to best F1 = how far a run's F1 is below that best (mean over the runs; largest = the worst run). Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions; every run has it); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values. Runs without F1 = runs whose pm4py metrics did not finish within the time limit per metric (eval_timeout): F1 and pm4py's other metrics, and Best F1 and the gaps, are over the other runs only, the objective over all (Average: the sum).
