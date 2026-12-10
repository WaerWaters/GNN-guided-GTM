| Log Name | Discovery Method | Runs | Runs without F1 | Objective (full log) | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (filtered log) | Time (s) | Best F1 | Gap to best F1 (median) | Gap to best F1 (largest) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 91.38 | 0.982 | 0.989 | 0.977 | 0.906 | 0.420 | 91.58 | 8.9 | 0.996 | 0.014 | 0.049 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 91.30 | 0.983 | 0.990 | 0.977 | 0.898 | 0.421 | 91.58 | 10.5 | 0.995 | 0.012 | 0.048 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 91.14 | 0.981 | 0.988 | 0.977 | 0.909 | 0.421 | 91.56 | 12.1 | 0.996 | 0.015 | 0.048 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 91.22 | 0.982 | 0.990 | 0.977 | 0.899 | 0.418 | 91.61 | 9.3 | 0.996 | 0.013 | 0.047 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 91.40 | 0.983 | 0.989 | 0.977 | 0.909 | 0.415 | 91.71 | 9.1 | 0.996 | 0.013 | 0.048 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 0 | 91.27 | 0.983 | 0.990 | 0.977 | 0.879 | 0.414 | 91.54 | 9.1 | 0.997 | 0.014 | 0.199 |
| BPIC15_2f | base: baseline + final choice on the full log, fast evaluation | 22 | 4 | 81.94 | 0.920 | 0.985 | 0.883 | 0.905 | 0.680 | 82.34 | 19.8 | 0.982 | 0.061 | 0.320 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 5 | 84.26 | 0.881 | 0.988 | 0.800 | 0.874 | 0.681 | 83.75 | 19.6 | 0.980 | 0.099 | 0.392 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 5 | 85.48 | 0.976 | 0.990 | 0.966 | 0.907 | 0.677 | 85.38 | 20.6 | 0.980 | 0.004 | 0.196 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 9 | 84.83 | 0.970 | 0.983 | 0.966 | 0.880 | 0.686 | 85.01 | 25.7 | 0.981 | 0.010 | 0.186 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 5 | 85.39 | 0.971 | 0.987 | 0.962 | 0.901 | 0.405 | 85.24 | 19.8 | 0.981 | 0.010 | 0.195 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 13 | 85.24 | 0.972 | 0.976 | 0.966 | 0.880 | 0.687 | 85.19 | 25.2 | 0.980 | 0.007 | 0.104 |
| BPIC15_3f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 91.40 | 0.975 | 0.993 | 0.958 | 0.948 | 0.409 | 90.85 | 9.1 | 0.997 | 0.022 | 0.200 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 90.62 | 0.964 | 0.993 | 0.938 | 0.942 | 0.411 | 90.84 | 9.2 | 0.992 | 0.028 | 0.196 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 90.91 | 0.969 | 0.993 | 0.946 | 0.948 | 0.406 | 90.86 | 9.2 | 0.996 | 0.028 | 0.199 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 91.78 | 0.986 | 0.993 | 0.980 | 0.935 | 0.413 | 91.52 | 10.0 | 0.997 | 0.012 | 0.199 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 91.68 | 0.980 | 0.993 | 0.968 | 0.942 | 0.409 | 91.23 | 9.2 | 0.997 | 0.016 | 0.199 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 1 | 91.30 | 0.975 | 0.993 | 0.958 | 0.932 | 0.410 | 90.83 | 10.0 | 0.997 | 0.022 | 0.199 |
| BPIC15_4f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 91.04 | 0.970 | 0.994 | 0.947 | 0.933 | 0.414 | 91.34 | 7.7 | 0.991 | 0.021 | 0.193 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 91.01 | 0.970 | 0.994 | 0.947 | 0.928 | 0.409 | 91.27 | 8.7 | 0.984 | 0.014 | 0.186 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 91.08 | 0.971 | 0.995 | 0.947 | 0.940 | 0.411 | 91.40 | 10.2 | 0.994 | 0.023 | 0.101 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 91.02 | 0.970 | 0.994 | 0.947 | 0.928 | 0.415 | 91.33 | 10.6 | 0.991 | 0.021 | 0.326 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 91.07 | 0.970 | 0.994 | 0.947 | 0.940 | 0.416 | 91.33 | 7.8 | 0.993 | 0.023 | 0.196 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 0 | 90.98 | 0.970 | 0.994 | 0.947 | 0.939 | 0.415 | 91.26 | 9.1 | 0.992 | 0.022 | 0.195 |
| BPIC15_5f | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 91.93 | 0.991 | 0.993 | 0.989 | 0.913 | 0.408 | 92.05 | 13.5 | 0.997 | 0.006 | 0.199 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 91.71 | 0.987 | 0.993 | 0.983 | 0.914 | 0.408 | 92.04 | 13.0 | 0.997 | 0.009 | 0.199 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 91.96 | 0.991 | 0.993 | 0.989 | 0.914 | 0.408 | 92.09 | 11.8 | 0.997 | 0.006 | 0.017 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 92.05 | 0.993 | 0.992 | 0.999 | 0.915 | 0.406 | 92.04 | 13.0 | 0.996 | 0.003 | 0.199 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 91.58 | 0.982 | 0.993 | 0.970 | 0.924 | 0.403 | 91.46 | 11.9 | 0.997 | 0.015 | 0.199 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 1 | 92.12 | 0.996 | 0.993 | 0.999 | 0.903 | 0.413 | 92.08 | 12.3 | 0.997 | 0.001 | 0.017 |
| Receipt | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 90.52 | 0.962 | 0.944 | 0.980 | 0.827 | 0.704 | 90.64 | 3.9 | 0.984 | 0.022 | 0.044 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 92.11 | 0.978 | 0.963 | 0.998 | 0.846 | 0.760 | 90.17 | 4.2 | 0.989 | 0.011 | 0.286 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 91.24 | 0.968 | 0.962 | 0.978 | 0.843 | 0.704 | 90.13 | 3.8 | 0.988 | 0.021 | 0.147 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 91.44 | 0.972 | 0.965 | 0.985 | 0.849 | 0.732 | 90.28 | 3.4 | 0.990 | 0.018 | 0.249 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 90.77 | 0.968 | 0.962 | 0.978 | 0.840 | 0.717 | 90.68 | 3.3 | 0.988 | 0.020 | 0.079 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 0 | 91.57 | 0.974 | 0.962 | 0.992 | 0.851 | 0.770 | 90.53 | 3.1 | 0.987 | 0.013 | 0.136 |
| HospBilling | base: baseline + final choice on the full log, fast evaluation | 22 | 0 | 93.54 | 0.990 | 0.980 | 1.000 | 0.956 | 0.708 | 93.53 | 3.2 | 0.992 | 0.002 | 0.042 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks | 22 | 0 | 93.41 | 0.990 | 0.980 | 1.000 | 0.956 | 0.668 | 93.52 | 3.2 | 0.992 | 0.002 | 0.009 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position | 22 | 0 | 93.50 | 0.988 | 0.977 | 1.000 | 0.955 | 0.712 | 93.47 | 2.9 | 0.992 | 0.004 | 0.009 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations | 22 | 0 | 93.44 | 0.988 | 0.977 | 1.000 | 0.955 | 0.675 | 93.44 | 3.2 | 0.992 | 0.004 | 0.008 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type | 22 | 0 | 93.67 | 0.990 | 0.979 | 1.000 | 0.955 | 0.682 | 93.62 | 3.3 | 0.991 | 0.002 | 0.008 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type | 22 | 0 | 93.42 | 0.989 | 0.978 | 1.000 | 0.955 | 0.686 | 93.53 | 3.1 | 0.992 | 0.003 | 0.009 |
| Average over all event logs | base: baseline + final choice on the full log, fast evaluation |  | 4 | 90.25 | 0.970 | 0.983 | 0.962 | 0.913 | 0.535 | 90.33 | 9.4 | 0.991 | 0.021 | 0.150 |
|  | optional: baseline + A, fast evaluation, with optional parts and loops of whole blocks |  | 5 | 90.63 | 0.965 | 0.986 | 0.949 | 0.908 | 0.537 | 90.45 | 9.8 | 0.990 | 0.025 | 0.188 |
|  | order: baseline + A, fast evaluation, with order-keeping swaps, reorders and moves to a position |  | 5 | 90.76 | 0.978 | 0.985 | 0.972 | 0.916 | 0.534 | 90.70 | 10.1 | 0.992 | 0.014 | 0.102 |
|  | all: baseline + A, fast evaluation, with all five changes to the mutations |  | 9 | 90.83 | 0.980 | 0.985 | 0.979 | 0.909 | 0.535 | 90.75 | 10.7 | 0.992 | 0.011 | 0.173 |
|  | adaptive: baseline + A, fast evaluation, adaptive mutation type |  | 5 | 90.80 | 0.978 | 0.985 | 0.972 | 0.915 | 0.492 | 90.75 | 9.2 | 0.992 | 0.014 | 0.132 |
|  | all_adaptive: baseline + A, fast evaluation, all five changes to the mutations, adaptive mutation type |  | 15 | 90.84 | 0.980 | 0.984 | 0.977 | 0.905 | 0.542 | 90.71 | 10.3 | 0.992 | 0.012 | 0.123 |

Each cell is the MEDIAN over the runs of that log and version (60 s per run: each run without a time limit stopped at 60 s, the tree it had then; stagnation limit 50). Best F1 = the highest F1 of those runs; Gap to best F1 = how far a run's F1 is below that best (median over the runs; largest = the worst run). Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions; every run has it); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values. Runs without F1 = runs whose pm4py metrics did not finish within the time limit per metric (eval_timeout): F1 and pm4py's other metrics, and Best F1 and the gaps, are over the other runs only, the objective over all (Average: the sum).
