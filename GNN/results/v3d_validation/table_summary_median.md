| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.987 | 0.991 | 0.982 | 0.909 | 0.423 | 91.74 | 92.06 | 24.3 | 100 % | 100 % | 100 % |
|  | gnn_v3d: GNN v3d: always two, second-step models | 22 | 0.985 | 0.991 | 0.980 | 0.933 | 0.423 | 91.61 | 91.97 | 27.2 | 100 % | 100 % | 95 % |
|  | gnn_v3d_action: GNN v3d, only the second-step action model | 22 | 0.984 | 0.990 | 0.978 | 0.932 | 0.415 | 91.56 | 91.65 | 28.1 | 100 % | 100 % | 95 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 22 | 0.994 | 0.990 | 1.000 | 0.927 | 0.426 | 92.11 | 92.16 | 23.9 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.984 | 0.990 | 0.981 | 0.920 | 0.422 | 91.53 | 91.81 | 23.4 | 100 % | 95 % | 91 % |
| BPIC15_2f | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.981 | 0.994 | 0.968 | 0.920 | 0.392 | 91.55 | 91.17 | 27.9 | 100 % | 100 % | 100 % |
|  | gnn_v3d: GNN v3d: always two, second-step models | 22 | 0.980 | 0.994 | 0.968 | 0.930 | 0.392 | 91.52 | 91.17 | 37.5 | 100 % | 100 % | 100 % |
|  | gnn_v3d_action: GNN v3d, only the second-step action model | 22 | 0.980 | 0.994 | 0.968 | 0.930 | 0.391 | 91.54 | 91.17 | 38.0 | 100 % | 100 % | 100 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 22 | 0.981 | 0.994 | 0.968 | 0.930 | 0.392 | 91.54 | 91.17 | 30.3 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.981 | 0.993 | 0.968 | 0.929 | 0.394 | 91.53 | 91.18 | 29.2 | 100 % | 100 % | 100 % |
| BPIC15_4f | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.972 | 0.994 | 0.950 | 0.938 | 0.416 | 91.13 | 91.41 | 21.5 | 100 % | 100 % | 100 % |
|  | gnn_v3d: GNN v3d: always two, second-step models | 22 | 0.972 | 0.994 | 0.950 | 0.952 | 0.412 | 91.12 | 91.43 | 21.6 | 100 % | 100 % | 100 % |
|  | gnn_v3d_action: GNN v3d, only the second-step action model | 22 | 0.972 | 0.995 | 0.950 | 0.952 | 0.417 | 91.10 | 91.42 | 22.8 | 100 % | 100 % | 100 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 22 | 0.972 | 0.994 | 0.950 | 0.938 | 0.415 | 91.13 | 91.43 | 20.6 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.972 | 0.994 | 0.950 | 0.950 | 0.416 | 91.13 | 91.41 | 19.5 | 100 % | 100 % | 100 % |
| BPIC15_5f | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.996 | 0.993 | 0.999 | 0.924 | 0.404 | 92.44 | 92.19 | 28.0 | 100 % | 100 % | 100 % |
|  | gnn_v3d: GNN v3d: always two, second-step models | 22 | 0.982 | 0.993 | 0.970 | 0.926 | 0.404 | 91.59 | 92.19 | 32.2 | 100 % | 100 % | 95 % |
|  | gnn_v3d_action: GNN v3d, only the second-step action model | 22 | 0.993 | 0.993 | 0.999 | 0.931 | 0.409 | 92.01 | 92.12 | 36.6 | 100 % | 100 % | 100 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 22 | 0.996 | 0.993 | 0.999 | 0.924 | 0.400 | 92.40 | 92.19 | 27.7 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.988 | 0.993 | 0.987 | 0.934 | 0.404 | 91.75 | 91.92 | 29.3 | 100 % | 100 % | 100 % |
| Receipt | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.980 | 0.972 | 0.998 | 0.837 | 0.673 | 91.96 | 91.57 | 10.2 | 100 % | 100 % | 86 % |
|  | gnn_v3d: GNN v3d: always two, second-step models | 22 | 0.985 | 0.971 | 0.998 | 0.830 | 0.675 | 92.69 | 92.01 | 11.5 | 100 % | 100 % | 91 % |
|  | gnn_v3d_action: GNN v3d, only the second-step action model | 22 | 0.971 | 0.959 | 0.985 | 0.823 | 0.667 | 91.27 | 91.57 | 9.8 | 100 % | 100 % | 95 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 22 | 0.988 | 0.979 | 0.999 | 0.831 | 0.686 | 93.02 | 91.81 | 10.1 | 100 % | 100 % | 95 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.970 | 0.957 | 0.989 | 0.807 | 0.696 | 91.37 | 91.86 | 10.9 | 100 % | 100 % | 95 % |
| HospBilling | gnn_v3c_k2: GNN v2 + A, always two mutations | 22 | 0.990 | 0.979 | 1.000 | 0.953 | 0.700 | 93.82 | 93.85 | 9.0 | 100 % | 100 % | 100 % |
|  | gnn_v3d: GNN v3d: always two, second-step models | 22 | 0.989 | 0.979 | 1.000 | 0.954 | 0.688 | 93.67 | 93.79 | 9.6 | 100 % | 100 % | 100 % |
|  | gnn_v3d_action: GNN v3d, only the second-step action model | 22 | 0.991 | 0.981 | 1.000 | 0.956 | 0.676 | 93.66 | 93.73 | 11.4 | 100 % | 100 % | 100 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model | 22 | 0.990 | 0.979 | 1.000 | 0.953 | 0.718 | 93.85 | 93.87 | 11.2 | 100 % | 100 % | 100 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.990 | 0.979 | 1.000 | 0.951 | 0.701 | 93.64 | 93.68 | 9.2 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v3c_k2: GNN v2 + A, always two mutations |  | 0.984 | 0.987 | 0.983 | 0.913 | 0.501 | 92.11 | 92.04 | 20.2 | 100 % | 100 % | 98 % |
|  | gnn_v3d: GNN v3d: always two, second-step models |  | 0.982 | 0.987 | 0.978 | 0.921 | 0.499 | 92.04 | 92.09 | 23.3 | 100 % | 100 % | 97 % |
|  | gnn_v3d_action: GNN v3d, only the second-step action model |  | 0.982 | 0.985 | 0.980 | 0.921 | 0.496 | 91.86 | 91.94 | 24.4 | 100 % | 100 % | 98 % |
|  | gnn_v3d_detail: GNN v3d, only the second-step detail model |  | 0.987 | 0.988 | 0.986 | 0.917 | 0.506 | 92.34 | 92.11 | 20.6 | 100 % | 100 % | 99 % |
|  | gnn_v2_full: GNN v2 + final choice on the full log |  | 0.981 | 0.984 | 0.979 | 0.915 | 0.505 | 91.82 | 91.98 | 20.3 | 100 % | 99 % | 98 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
