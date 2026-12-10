| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.984 | 0.989 | 0.982 | 0.930 | 0.418 | 91.52 | 91.85 | 25.6 | 100 % | 95 % | 95 % |
|  | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) | 22 | 0.986 | 0.988 | 0.983 | 0.934 | 0.424 | 91.58 | 91.93 | 26.9 | 100 % | 100 % | 100 % |
|  | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) | 22 | 0.984 | 0.989 | 0.977 | 0.933 | 0.419 | 91.52 | 91.88 | 27.6 | 100 % | 100 % | 95 % |
|  | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) | 22 | 0.994 | 0.988 | 1.000 | 0.933 | 0.413 | 92.18 | 92.21 | 28.6 | 100 % | 100 % | 100 % |
| BPIC15_2f | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.981 | 0.994 | 0.968 | 0.930 | 0.391 | 91.54 | 91.16 | 28.3 | 100 % | 100 % | 100 % |
|  | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) | 22 | 0.983 | 0.992 | 0.972 | 0.930 | 0.398 | 91.57 | 91.31 | 39.4 | 100 % | 100 % | 100 % |
|  | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) | 22 | 0.987 | 0.993 | 0.982 | 0.930 | 0.398 | 91.74 | 91.87 | 36.7 | 95 % | 91 % | 91 % |
|  | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) | 22 | 0.985 | 0.992 | 0.978 | 0.930 | 0.405 | 91.62 | 91.67 | 39.2 | 100 % | 100 % | 100 % |
| BPIC15_4f | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.972 | 0.994 | 0.950 | 0.939 | 0.416 | 91.12 | 91.42 | 21.5 | 100 % | 100 % | 100 % |
|  | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) | 22 | 0.970 | 0.994 | 0.947 | 0.953 | 0.408 | 91.09 | 91.39 | 25.8 | 100 % | 91 % | 86 % |
|  | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) | 22 | 0.972 | 0.994 | 0.950 | 0.951 | 0.414 | 91.12 | 91.42 | 21.0 | 100 % | 100 % | 100 % |
|  | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) | 22 | 0.971 | 0.993 | 0.949 | 0.953 | 0.406 | 91.12 | 91.41 | 27.6 | 100 % | 100 % | 100 % |
| BPIC15_5f | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.981 | 0.993 | 0.971 | 0.935 | 0.409 | 91.53 | 91.89 | 30.3 | 100 % | 100 % | 100 % |
|  | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) | 22 | 0.995 | 0.992 | 0.999 | 0.936 | 0.422 | 92.22 | 92.16 | 36.3 | 100 % | 100 % | 100 % |
|  | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) | 22 | 0.986 | 0.993 | 0.984 | 0.936 | 0.407 | 91.79 | 92.22 | 30.8 | 100 % | 100 % | 100 % |
|  | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) | 22 | 0.983 | 0.993 | 0.971 | 0.935 | 0.404 | 91.60 | 91.13 | 31.7 | 100 % | 100 % | 100 % |
| Receipt | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.970 | 0.957 | 0.991 | 0.792 | 0.679 | 91.29 | 92.03 | 11.6 | 100 % | 100 % | 100 % |
|  | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) | 22 | 0.961 | 0.950 | 0.977 | 0.794 | 0.752 | 90.54 | 90.83 | 10.8 | 100 % | 100 % | 68 % |
|  | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) | 22 | 0.963 | 0.953 | 0.983 | 0.828 | 0.646 | 90.55 | 91.57 | 12.2 | 100 % | 100 % | 82 % |
|  | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) | 22 | 0.970 | 0.958 | 0.988 | 0.792 | 0.673 | 91.38 | 91.35 | 12.9 | 100 % | 100 % | 91 % |
| HospBilling | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.990 | 0.980 | 1.000 | 0.954 | 0.702 | 93.66 | 93.69 | 10.2 | 100 % | 100 % | 100 % |
|  | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) | 22 | 0.989 | 0.978 | 1.000 | 0.951 | 0.685 | 93.58 | 93.59 | 10.9 | 100 % | 100 % | 100 % |
|  | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) | 22 | 0.989 | 0.979 | 1.000 | 0.953 | 0.701 | 93.64 | 93.71 | 11.3 | 100 % | 100 % | 100 % |
|  | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) | 22 | 0.990 | 0.980 | 1.000 | 0.955 | 0.701 | 93.68 | 93.77 | 11.0 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v2_full: GNN v2 + final choice on the full log |  | 0.980 | 0.984 | 0.977 | 0.913 | 0.502 | 91.78 | 92.01 | 21.2 | 100 % | 99 % | 99 % |
|  | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) |  | 0.981 | 0.983 | 0.980 | 0.916 | 0.515 | 91.76 | 91.87 | 25.0 | 100 % | 98 % | 92 % |
|  | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) |  | 0.980 | 0.984 | 0.979 | 0.922 | 0.497 | 91.73 | 92.11 | 23.3 | 99 % | 98 % | 95 % |
|  | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) |  | 0.982 | 0.984 | 0.981 | 0.916 | 0.500 | 91.93 | 91.92 | 25.2 | 100 % | 100 % | 98 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
