| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | baseline_full: baseline + final choice on the full log | 22 | 0.983 | 0.989 | 0.977 | 0.893 | 0.423 | 91.40 | 91.63 | 59.0 | 100 % | 100 % | 95 % |
|  | baseline_full_direct: baseline + final choice on the full log, direct evaluation | 22 | 0.983 | 0.989 | 0.977 | 0.901 | 0.423 | 91.36 | 91.68 | 47.8 | 100 % | 100 % | 95 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.994 | 0.990 | 1.000 | 0.911 | 0.422 | 92.15 | 92.19 | 25.2 | 100 % | 100 % | 100 % |
|  | gnn_v3_direct: GNN v3, direct evaluation | 22 | 0.994 | 0.991 | 1.000 | 0.911 | 0.423 | 92.12 | 92.17 | 19.8 | 100 % | 100 % | 100 % |
| BPIC15_2f | baseline_full: baseline + final choice on the full log | 22 | 0.826 | 0.948 | 0.733 | 0.899 | 0.666 | 79.73 | 80.39 | 60.3 | 50 % | 36 % | 14 % |
|  | baseline_full_direct: baseline + final choice on the full log, direct evaluation | 22 | 0.791 | 0.959 | 0.667 | 0.894 | 0.669 | 80.44 | 80.85 | 60.3 | 45 % | 32 % | 27 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.981 | 0.994 | 0.968 | 0.920 | 0.392 | 91.56 | 91.17 | 28.8 | 100 % | 100 % | 100 % |
|  | gnn_v3_direct: GNN v3, direct evaluation | 22 | 0.981 | 0.994 | 0.968 | 0.920 | 0.392 | 91.56 | 91.17 | 24.0 | 100 % | 100 % | 100 % |
| BPIC15_4f | baseline_full: baseline + final choice on the full log | 22 | 0.970 | 0.994 | 0.947 | 0.933 | 0.415 | 90.92 | 91.02 | 55.2 | 91 % | 82 % | 82 % |
|  | baseline_full_direct: baseline + final choice on the full log, direct evaluation | 22 | 0.970 | 0.994 | 0.947 | 0.938 | 0.411 | 91.02 | 91.25 | 45.3 | 91 % | 82 % | 82 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.972 | 0.995 | 0.950 | 0.938 | 0.416 | 91.13 | 91.43 | 20.7 | 100 % | 100 % | 100 % |
|  | gnn_v3_direct: GNN v3, direct evaluation | 22 | 0.972 | 0.995 | 0.950 | 0.938 | 0.416 | 91.13 | 91.43 | 16.8 | 100 % | 100 % | 100 % |
| BPIC15_5f | baseline_full: baseline + final choice on the full log | 22 | 0.990 | 0.993 | 0.989 | 0.914 | 0.409 | 91.58 | 91.22 | 59.3 | 91 % | 86 % | 86 % |
|  | baseline_full_direct: baseline + final choice on the full log, direct evaluation | 22 | 0.990 | 0.993 | 0.989 | 0.923 | 0.409 | 91.86 | 91.80 | 47.0 | 91 % | 86 % | 86 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.996 | 0.993 | 0.999 | 0.924 | 0.404 | 92.44 | 92.19 | 28.4 | 100 % | 100 % | 100 % |
|  | gnn_v3_direct: GNN v3, direct evaluation | 22 | 0.996 | 0.993 | 0.999 | 0.924 | 0.404 | 92.44 | 92.19 | 23.6 | 100 % | 100 % | 100 % |
| Receipt | baseline_full: baseline + final choice on the full log | 22 | 0.966 | 0.949 | 0.991 | 0.838 | 0.728 | 90.99 | 91.05 | 16.4 | 100 % | 100 % | 68 % |
|  | baseline_full_direct: baseline + final choice on the full log, direct evaluation | 22 | 0.966 | 0.949 | 0.991 | 0.838 | 0.728 | 90.99 | 91.05 | 10.2 | 100 % | 100 % | 68 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.989 | 0.979 | 0.998 | 0.844 | 0.668 | 92.87 | 92.40 | 12.3 | 95 % | 95 % | 95 % |
|  | gnn_v3_direct: GNN v3, direct evaluation | 22 | 0.989 | 0.979 | 0.998 | 0.844 | 0.665 | 92.87 | 92.40 | 8.5 | 100 % | 100 % | 100 % |
| HospBilling | baseline_full: baseline + final choice on the full log | 22 | 0.991 | 0.981 | 1.000 | 0.956 | 0.673 | 93.61 | 93.71 | 12.7 | 100 % | 100 % | 100 % |
|  | baseline_full_direct: baseline + final choice on the full log, direct evaluation | 22 | 0.991 | 0.982 | 1.000 | 0.956 | 0.673 | 93.61 | 93.71 | 8.2 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.990 | 0.980 | 1.000 | 0.954 | 0.711 | 93.80 | 93.87 | 10.0 | 100 % | 100 % | 100 % |
|  | gnn_v3_direct: GNN v3, direct evaluation | 22 | 0.990 | 0.980 | 1.000 | 0.953 | 0.711 | 93.81 | 93.87 | 6.7 | 100 % | 100 % | 100 % |
| Average over all event logs | baseline_full: baseline + final choice on the full log |  | 0.954 | 0.976 | 0.940 | 0.906 | 0.552 | 89.70 | 89.84 | 43.8 | 89 % | 84 % | 74 % |
|  | baseline_full_direct: baseline + final choice on the full log, direct evaluation |  | 0.948 | 0.978 | 0.928 | 0.908 | 0.552 | 89.88 | 90.05 | 36.5 | 88 % | 83 % | 77 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model |  | 0.987 | 0.988 | 0.986 | 0.915 | 0.502 | 92.33 | 92.21 | 20.9 | 99 % | 99 % | 99 % |
|  | gnn_v3_direct: GNN v3, direct evaluation |  | 0.987 | 0.988 | 0.986 | 0.915 | 0.502 | 92.32 | 92.21 | 16.6 | 100 % | 100 % | 100 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
