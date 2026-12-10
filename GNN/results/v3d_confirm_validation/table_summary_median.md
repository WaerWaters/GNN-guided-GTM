| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v3c_k2: GNN v2 + A, always two mutations | 44 | 0.986 | 0.990 | 0.983 | 0.910 | 0.430 | 91.61 | 91.87 | 25.2 | 100 % | 100 % | 98 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 44 | 0.994 | 0.990 | 1.000 | 0.915 | 0.422 | 92.24 | 92.26 | 26.6 | 100 % | 100 % | 100 % |
| BPIC15_2f | gnn_v3c_k2: GNN v2 + A, always two mutations | 44 | 0.981 | 0.994 | 0.968 | 0.920 | 0.392 | 91.55 | 91.17 | 34.3 | 100 % | 100 % | 100 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 44 | 0.981 | 0.994 | 0.968 | 0.920 | 0.391 | 91.55 | 91.17 | 31.1 | 100 % | 100 % | 100 % |
| BPIC15_4f | gnn_v3c_k2: GNN v2 + A, always two mutations | 44 | 0.971 | 0.994 | 0.950 | 0.938 | 0.411 | 91.12 | 91.42 | 22.0 | 100 % | 100 % | 100 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 44 | 0.971 | 0.995 | 0.950 | 0.938 | 0.412 | 91.13 | 91.43 | 22.0 | 100 % | 100 % | 100 % |
| BPIC15_5f | gnn_v3c_k2: GNN v2 + A, always two mutations | 44 | 0.996 | 0.993 | 0.999 | 0.924 | 0.404 | 92.35 | 92.19 | 27.9 | 100 % | 100 % | 100 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 44 | 0.996 | 0.993 | 0.999 | 0.924 | 0.404 | 92.44 | 92.19 | 30.1 | 100 % | 100 % | 100 % |
| Receipt | gnn_v3c_k2: GNN v2 + A, always two mutations | 44 | 0.974 | 0.967 | 0.998 | 0.812 | 0.670 | 91.55 | 91.30 | 11.6 | 100 % | 100 % | 98 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 44 | 0.985 | 0.971 | 0.999 | 0.838 | 0.689 | 92.66 | 91.47 | 11.5 | 100 % | 100 % | 98 % |
| HospBilling | gnn_v3c_k2: GNN v2 + A, always two mutations | 44 | 0.991 | 0.982 | 1.000 | 0.954 | 0.691 | 93.71 | 93.79 | 11.1 | 100 % | 100 % | 100 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 44 | 0.989 | 0.979 | 1.000 | 0.952 | 0.721 | 93.85 | 93.88 | 11.3 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v3c_k2: GNN v2 + A, always two mutations |  | 0.983 | 0.986 | 0.983 | 0.910 | 0.499 | 91.98 | 91.96 | 22.0 | 100 % | 100 % | 99 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model |  | 0.986 | 0.987 | 0.986 | 0.914 | 0.507 | 92.31 | 92.07 | 22.1 | 100 % | 100 % | 100 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
