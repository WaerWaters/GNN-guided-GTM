| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.991 | 0.990 | 0.991 | 0.922 | 0.423 | 91.96 | 92.07 | 26.0 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.990 | 0.990 | 0.990 | 0.917 | 0.423 | 91.93 | 92.08 | 25.5 | 100 % | 100 % | 100 % |
| BPIC15_2f | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.983 | 0.993 | 0.973 | 0.923 | 0.393 | 91.66 | 91.44 | 33.8 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.983 | 0.994 | 0.973 | 0.925 | 0.393 | 91.66 | 91.58 | 33.4 | 100 % | 100 % | 100 % |
| BPIC15_4f | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.974 | 0.995 | 0.955 | 0.939 | 0.415 | 91.26 | 91.53 | 23.2 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.973 | 0.995 | 0.952 | 0.942 | 0.414 | 91.18 | 91.46 | 21.1 | 100 % | 100 % | 100 % |
| BPIC15_5f | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.991 | 0.993 | 0.989 | 0.925 | 0.403 | 92.14 | 91.99 | 30.4 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.988 | 0.993 | 0.982 | 0.925 | 0.401 | 91.96 | 91.82 | 28.6 | 100 % | 100 % | 100 % |
| Receipt | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.971 | 0.974 | 0.973 | 0.827 | 0.666 | 92.42 | 91.45 | 10.5 | 95 % | 95 % | 95 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.981 | 0.973 | 0.990 | 0.812 | 0.665 | 92.31 | 91.19 | 10.8 | 100 % | 100 % | 100 % |
| HospBilling | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.990 | 0.980 | 1.000 | 0.943 | 0.709 | 93.79 | 93.83 | 11.2 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.990 | 0.980 | 1.000 | 0.944 | 0.719 | 93.84 | 93.84 | 10.4 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) |  | 0.983 | 0.987 | 0.980 | 0.913 | 0.501 | 92.21 | 92.05 | 22.5 | 99 % | 99 % | 99 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model |  | 0.984 | 0.987 | 0.981 | 0.911 | 0.503 | 92.15 | 92.00 | 21.6 | 100 % | 100 % | 100 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
