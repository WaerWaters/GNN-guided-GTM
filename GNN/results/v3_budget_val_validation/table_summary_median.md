| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.994 | 0.990 | 1.000 | 0.928 | 0.421 | 92.23 | 92.25 | 23.8 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.991 | 0.990 | 0.992 | 0.915 | 0.423 | 91.96 | 92.15 | 23.3 | 100 % | 100 % | 100 % |
| BPIC15_2f | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.981 | 0.994 | 0.968 | 0.920 | 0.392 | 91.54 | 91.17 | 31.3 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.981 | 0.994 | 0.968 | 0.925 | 0.392 | 91.55 | 91.17 | 31.2 | 100 % | 100 % | 100 % |
| BPIC15_4f | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.972 | 0.995 | 0.950 | 0.938 | 0.417 | 91.13 | 91.43 | 21.1 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.972 | 0.995 | 0.950 | 0.939 | 0.417 | 91.13 | 91.43 | 19.5 | 100 % | 100 % | 100 % |
| BPIC15_5f | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.996 | 0.993 | 0.999 | 0.924 | 0.404 | 92.44 | 92.19 | 28.3 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.995 | 0.993 | 0.998 | 0.924 | 0.403 | 92.25 | 92.19 | 28.4 | 100 % | 100 % | 100 % |
| Receipt | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.988 | 0.977 | 0.998 | 0.836 | 0.668 | 92.89 | 92.06 | 10.3 | 95 % | 95 % | 95 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.987 | 0.976 | 0.998 | 0.821 | 0.659 | 92.69 | 91.39 | 10.6 | 100 % | 100 % | 100 % |
| HospBilling | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) | 22 | 0.990 | 0.980 | 1.000 | 0.952 | 0.708 | 93.76 | 93.80 | 10.7 | 100 % | 100 % | 100 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model | 22 | 0.990 | 0.980 | 1.000 | 0.952 | 0.729 | 93.88 | 93.88 | 10.0 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v3_reserve: GNN v3 with the first final choice (A with a reserve) |  | 0.987 | 0.988 | 0.986 | 0.916 | 0.502 | 92.33 | 92.15 | 20.9 | 99 % | 99 % | 99 % |
|  | gnn_v3: GNN v3: GNN v2 + A + always two mutations, second-step detail model |  | 0.986 | 0.988 | 0.984 | 0.913 | 0.504 | 92.25 | 92.04 | 20.5 | 100 % | 100 % | 100 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
