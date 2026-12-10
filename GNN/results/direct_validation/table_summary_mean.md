| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | baseline_full: baseline + final choice on the full log | 22 | 0.979 | 0.988 | 0.971 | 0.892 | 0.420 | 91.20 | 91.49 | 56.3 | 100 % | 100 % | 95 % |
|  | baseline_full_direct: baseline + final choice on the full log, direct evaluation | 22 | 0.979 | 0.988 | 0.969 | 0.901 | 0.424 | 91.14 | 91.45 | 46.0 | 100 % | 100 % | 95 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.991 | 0.990 | 0.991 | 0.917 | 0.423 | 91.95 | 92.07 | 28.4 | 100 % | 100 % | 100 % |
|  | gnn_v3_direct: GNN v3, direct evaluation | 22 | 0.991 | 0.990 | 0.991 | 0.917 | 0.424 | 91.95 | 92.07 | 23.2 | 100 % | 100 % | 100 % |
| BPIC15_2f | baseline_full: baseline + final choice on the full log | 22 | 0.839 | 0.949 | 0.770 | 0.898 | 0.635 | 79.50 | 80.24 | 59.8 | 50 % | 36 % | 14 % |
|  | baseline_full_direct: baseline + final choice on the full log, direct evaluation | 22 | 0.830 | 0.960 | 0.748 | 0.895 | 0.645 | 79.91 | 80.43 | 59.6 | 45 % | 32 % | 27 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.983 | 0.993 | 0.974 | 0.923 | 0.395 | 91.65 | 91.43 | 33.4 | 100 % | 100 % | 100 % |
|  | gnn_v3_direct: GNN v3, direct evaluation | 22 | 0.983 | 0.993 | 0.974 | 0.923 | 0.395 | 91.65 | 91.43 | 28.0 | 100 % | 100 % | 100 % |
| BPIC15_4f | baseline_full: baseline + final choice on the full log | 22 | 0.948 | 0.993 | 0.912 | 0.931 | 0.421 | 89.76 | 89.81 | 51.0 | 91 % | 82 % | 82 % |
|  | baseline_full_direct: baseline + final choice on the full log, direct evaluation | 22 | 0.948 | 0.994 | 0.911 | 0.932 | 0.411 | 89.88 | 90.00 | 42.7 | 91 % | 82 % | 82 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.974 | 0.994 | 0.955 | 0.937 | 0.415 | 91.27 | 91.51 | 22.9 | 100 % | 100 % | 100 % |
|  | gnn_v3_direct: GNN v3, direct evaluation | 22 | 0.974 | 0.994 | 0.955 | 0.938 | 0.414 | 91.28 | 91.52 | 18.9 | 100 % | 100 % | 100 % |
| BPIC15_5f | baseline_full: baseline + final choice on the full log | 22 | 0.967 | 0.992 | 0.948 | 0.915 | 0.418 | 90.70 | 90.38 | 57.6 | 91 % | 86 % | 86 % |
|  | baseline_full_direct: baseline + final choice on the full log, direct evaluation | 22 | 0.967 | 0.993 | 0.948 | 0.917 | 0.412 | 90.81 | 90.49 | 48.9 | 91 % | 86 % | 86 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.992 | 0.993 | 0.991 | 0.925 | 0.402 | 92.21 | 92.14 | 31.1 | 100 % | 100 % | 100 % |
|  | gnn_v3_direct: GNN v3, direct evaluation | 22 | 0.992 | 0.993 | 0.991 | 0.925 | 0.402 | 92.21 | 92.14 | 25.8 | 100 % | 100 % | 100 % |
| Receipt | baseline_full: baseline + final choice on the full log | 22 | 0.963 | 0.945 | 0.982 | 0.810 | 0.718 | 90.72 | 90.58 | 17.8 | 100 % | 100 % | 68 % |
|  | baseline_full_direct: baseline + final choice on the full log, direct evaluation | 22 | 0.963 | 0.945 | 0.982 | 0.810 | 0.718 | 90.72 | 90.58 | 11.0 | 100 % | 100 % | 68 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.978 | 0.973 | 0.984 | 0.830 | 0.676 | 92.44 | 91.88 | 12.5 | 95 % | 95 % | 95 % |
|  | gnn_v3_direct: GNN v3, direct evaluation | 22 | 0.984 | 0.974 | 0.993 | 0.832 | 0.673 | 92.49 | 91.99 | 8.8 | 100 % | 100 % | 100 % |
| HospBilling | baseline_full: baseline + final choice on the full log | 22 | 0.988 | 0.980 | 0.997 | 0.954 | 0.677 | 93.44 | 93.60 | 13.0 | 100 % | 100 % | 100 % |
|  | baseline_full_direct: baseline + final choice on the full log, direct evaluation | 22 | 0.988 | 0.980 | 0.997 | 0.954 | 0.678 | 93.45 | 93.60 | 8.7 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.990 | 0.980 | 1.000 | 0.945 | 0.709 | 93.79 | 93.85 | 10.1 | 100 % | 100 % | 100 % |
|  | gnn_v3_direct: GNN v3, direct evaluation | 22 | 0.990 | 0.980 | 1.000 | 0.945 | 0.710 | 93.80 | 93.86 | 7.4 | 100 % | 100 % | 100 % |
| Average over all event logs | baseline_full: baseline + final choice on the full log |  | 0.947 | 0.974 | 0.930 | 0.900 | 0.548 | 89.22 | 89.35 | 42.6 | 89 % | 84 % | 74 % |
|  | baseline_full_direct: baseline + final choice on the full log, direct evaluation |  | 0.946 | 0.977 | 0.926 | 0.901 | 0.548 | 89.32 | 89.43 | 36.2 | 88 % | 83 % | 77 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model |  | 0.985 | 0.987 | 0.982 | 0.913 | 0.503 | 92.22 | 92.15 | 23.1 | 99 % | 99 % | 99 % |
|  | gnn_v3_direct: GNN v3, direct evaluation |  | 0.986 | 0.987 | 0.984 | 0.913 | 0.503 | 92.23 | 92.17 | 18.7 | 100 % | 100 % | 100 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
