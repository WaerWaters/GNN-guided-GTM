| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v3c_k2: GNN v2 + A, always two mutations | 44 | 0.986 | 0.990 | 0.983 | 0.914 | 0.429 | 91.65 | 91.81 | 28.2 | 100 % | 100 % | 98 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 44 | 0.991 | 0.990 | 0.992 | 0.917 | 0.425 | 91.97 | 92.07 | 29.9 | 100 % | 100 % | 100 % |
| BPIC15_2f | gnn_v3c_k2: GNN v2 + A, always two mutations | 44 | 0.984 | 0.993 | 0.975 | 0.923 | 0.395 | 91.66 | 91.47 | 37.0 | 100 % | 100 % | 100 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 44 | 0.985 | 0.994 | 0.977 | 0.921 | 0.394 | 91.76 | 91.53 | 36.8 | 100 % | 100 % | 100 % |
| BPIC15_4f | gnn_v3c_k2: GNN v2 + A, always two mutations | 44 | 0.972 | 0.994 | 0.951 | 0.936 | 0.411 | 91.16 | 91.44 | 22.8 | 100 % | 100 % | 100 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 44 | 0.973 | 0.994 | 0.953 | 0.938 | 0.412 | 91.21 | 91.48 | 23.7 | 100 % | 100 % | 100 % |
| BPIC15_5f | gnn_v3c_k2: GNN v2 + A, always two mutations | 44 | 0.988 | 0.992 | 0.985 | 0.924 | 0.406 | 91.96 | 92.04 | 29.8 | 100 % | 100 % | 100 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 44 | 0.990 | 0.993 | 0.987 | 0.927 | 0.403 | 92.09 | 91.98 | 31.7 | 100 % | 100 % | 100 % |
| Receipt | gnn_v3c_k2: GNN v2 + A, always two mutations | 44 | 0.975 | 0.962 | 0.989 | 0.803 | 0.681 | 91.75 | 91.18 | 12.1 | 100 % | 100 % | 98 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 44 | 0.981 | 0.971 | 0.992 | 0.822 | 0.683 | 92.36 | 91.16 | 11.5 | 100 % | 100 % | 98 % |
| HospBilling | gnn_v3c_k2: GNN v2 + A, always two mutations | 44 | 0.991 | 0.981 | 1.000 | 0.939 | 0.690 | 93.70 | 93.76 | 11.2 | 100 % | 100 % | 100 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 44 | 0.989 | 0.979 | 1.000 | 0.943 | 0.715 | 93.79 | 93.80 | 11.2 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v3c_k2: GNN v2 + A, always two mutations |  | 0.983 | 0.985 | 0.980 | 0.907 | 0.502 | 91.98 | 91.95 | 23.5 | 100 % | 100 % | 99 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model |  | 0.985 | 0.987 | 0.983 | 0.911 | 0.505 | 92.20 | 92.00 | 24.1 | 100 % | 100 % | 100 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
