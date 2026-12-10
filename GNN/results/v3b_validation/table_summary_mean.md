| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective (full log) | Objective (filtered log) | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.979 | 0.988 | 0.971 | 0.921 | 0.422 | 91.29 | 91.57 | 26.5 | 100 % | 95 % | 95 % |
|  | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) | 22 | 0.986 | 0.988 | 0.984 | 0.932 | 0.427 | 91.62 | 91.87 | 29.2 | 100 % | 100 % | 100 % |
|  | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) | 22 | 0.981 | 0.988 | 0.975 | 0.932 | 0.423 | 91.36 | 91.66 | 28.6 | 100 % | 100 % | 95 % |
|  | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) | 22 | 0.992 | 0.988 | 0.996 | 0.932 | 0.416 | 92.04 | 92.08 | 28.1 | 100 % | 100 % | 100 % |
| BPIC15_2f | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.983 | 0.993 | 0.973 | 0.927 | 0.393 | 91.64 | 91.42 | 30.0 | 100 % | 100 % | 100 % |
|  | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) | 22 | 0.984 | 0.992 | 0.976 | 0.929 | 0.399 | 91.63 | 91.46 | 40.8 | 100 % | 100 % | 100 % |
|  | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) | 22 | 0.973 | 0.993 | 0.958 | 0.929 | 0.398 | 91.13 | 91.11 | 38.4 | 95 % | 91 % | 91 % |
|  | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) | 22 | 0.986 | 0.992 | 0.980 | 0.929 | 0.403 | 91.73 | 91.62 | 39.7 | 100 % | 100 % | 100 % |
| BPIC15_4f | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.973 | 0.993 | 0.954 | 0.940 | 0.414 | 91.18 | 91.35 | 22.2 | 100 % | 100 % | 100 % |
|  | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) | 22 | 0.965 | 0.993 | 0.940 | 0.952 | 0.408 | 90.81 | 90.87 | 26.7 | 100 % | 91 % | 86 % |
|  | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) | 22 | 0.977 | 0.994 | 0.960 | 0.944 | 0.414 | 91.42 | 91.58 | 22.1 | 100 % | 100 % | 100 % |
|  | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) | 22 | 0.974 | 0.993 | 0.957 | 0.950 | 0.410 | 91.27 | 91.31 | 26.9 | 100 % | 100 % | 100 % |
| BPIC15_5f | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.981 | 0.992 | 0.971 | 0.933 | 0.409 | 91.51 | 91.55 | 31.4 | 100 % | 100 % | 100 % |
|  | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) | 22 | 0.995 | 0.992 | 0.998 | 0.936 | 0.419 | 92.25 | 92.16 | 36.9 | 100 % | 100 % | 100 % |
|  | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) | 22 | 0.983 | 0.992 | 0.974 | 0.933 | 0.407 | 91.61 | 92.18 | 33.1 | 100 % | 100 % | 100 % |
|  | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) | 22 | 0.987 | 0.991 | 0.983 | 0.933 | 0.403 | 91.88 | 91.45 | 32.4 | 100 % | 100 % | 100 % |
| Receipt | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.974 | 0.960 | 0.988 | 0.798 | 0.685 | 91.61 | 91.65 | 13.5 | 100 % | 100 % | 100 % |
|  | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) | 22 | 0.957 | 0.946 | 0.970 | 0.794 | 0.741 | 90.66 | 90.45 | 11.4 | 100 % | 100 % | 68 % |
|  | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) | 22 | 0.958 | 0.954 | 0.962 | 0.815 | 0.648 | 90.31 | 91.28 | 13.9 | 100 % | 100 % | 82 % |
|  | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) | 22 | 0.968 | 0.956 | 0.980 | 0.797 | 0.701 | 91.31 | 90.97 | 13.7 | 100 % | 100 % | 91 % |
| HospBilling | gnn_v2_full: GNN v2 + final choice on the full log | 22 | 0.990 | 0.979 | 1.000 | 0.945 | 0.693 | 93.63 | 93.68 | 10.4 | 100 % | 100 % | 100 % |
|  | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) | 22 | 0.989 | 0.978 | 1.000 | 0.942 | 0.684 | 93.55 | 93.47 | 11.0 | 100 % | 100 % | 100 % |
|  | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) | 22 | 0.989 | 0.978 | 1.000 | 0.937 | 0.695 | 93.64 | 93.65 | 10.9 | 100 % | 100 % | 100 % |
|  | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) | 22 | 0.989 | 0.979 | 1.000 | 0.950 | 0.696 | 93.59 | 93.59 | 11.4 | 100 % | 100 % | 100 % |
| Average over all event logs | gnn_v2_full: GNN v2 + final choice on the full log |  | 0.980 | 0.984 | 0.976 | 0.911 | 0.503 | 91.81 | 91.87 | 22.3 | 100 % | 99 % | 99 % |
|  | gnn_v3b: GNN v3b: both models retrained on GNN v2's trees (+ final choice on the full log) |  | 0.979 | 0.981 | 0.978 | 0.914 | 0.513 | 91.75 | 91.71 | 26.0 | 100 % | 98 % | 92 % |
|  | gnn_v3b_action: GNN v3b's action model with GNN v2's detail model (+ final choice) |  | 0.977 | 0.983 | 0.971 | 0.915 | 0.498 | 91.58 | 91.91 | 24.5 | 99 % | 98 % | 95 % |
|  | gnn_v3b_detail: GNN v2's action model with GNN v3b's detail model (+ final choice) |  | 0.983 | 0.983 | 0.983 | 0.915 | 0.505 | 91.97 | 91.84 | 25.4 | 100 % | 100 % | 98 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Objective (full log) = GTM's objective of the final tree on the whole log (comparable between versions); Objective (filtered log) = on the version's own filtered log (comparable only within a version). Average = mean of the per-log values.
