# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v2_full | 22 | 2.3 % | 2.98 | 465 | 3121 | 2592 | 0.0 |
| BPIC15_1f | gnn_v3c_k2 | 22 | 5.3 % | 3.24 | 989 | 8996 | 2751 | 0.0 |
| BPIC15_1f | gnn_v3d | 22 | 4.1 % | 2.92 | 835 | 7922 | 2765 | 0.0 |
| BPIC15_1f | gnn_v3d_action | 22 | 4.4 % | 3.16 | 836 | 7869 | 2758 | 0.0 |
| BPIC15_1f | gnn_v3d_detail | 22 | 5.5 % | 3.39 | 975 | 8962 | 2589 | 0.0 |
| BPIC15_2f | gnn_v2_full | 22 | 2.1 % | 2.94 | 421 | 2694 | 2413 | 0.0 |
| BPIC15_2f | gnn_v3c_k2 | 22 | 5.0 % | 3.28 | 909 | 7991 | 2399 | 0.0 |
| BPIC15_2f | gnn_v3d | 22 | 3.4 % | 3.15 | 641 | 6099 | 2016 | 0.0 |
| BPIC15_2f | gnn_v3d_action | 22 | 3.8 % | 3.42 | 649 | 6276 | 2105 | 0.0 |
| BPIC15_2f | gnn_v3d_detail | 22 | 5.1 % | 3.38 | 897 | 8189 | 2090 | 0.0 |
| BPIC15_4f | gnn_v2_full | 22 | 2.5 % | 2.81 | 537 | 3516 | 3099 | 0.0 |
| BPIC15_4f | gnn_v3c_k2 | 22 | 5.7 % | 2.78 | 1214 | 10190 | 3796 | 0.0 |
| BPIC15_4f | gnn_v3d | 22 | 4.3 % | 2.71 | 937 | 8391 | 3436 | 0.0 |
| BPIC15_4f | gnn_v3d_action | 22 | 4.2 % | 2.70 | 910 | 8388 | 3247 | 0.0 |
| BPIC15_4f | gnn_v3d_detail | 22 | 5.7 % | 2.90 | 1164 | 10233 | 3262 | 0.0 |
| BPIC15_5f | gnn_v2_full | 22 | 2.4 % | 3.20 | 436 | 3245 | 2054 | 0.0 |
| BPIC15_5f | gnn_v3c_k2 | 22 | 5.0 % | 2.91 | 1022 | 8805 | 2773 | 0.0 |
| BPIC15_5f | gnn_v3d | 22 | 3.8 % | 2.99 | 746 | 7042 | 2412 | 0.0 |
| BPIC15_5f | gnn_v3d_action | 22 | 3.9 % | 3.05 | 757 | 7226 | 2402 | 0.0 |
| BPIC15_5f | gnn_v3d_detail | 22 | 5.2 % | 3.25 | 967 | 8844 | 2299 | 0.0 |
| Receipt | gnn_v2_full | 22 | 4.4 % | 1.93 | 1363 | 7545 | 10136 | 0.0 |
| Receipt | gnn_v3c_k2 | 22 | 10.5 % | 2.32 | 2742 | 21713 | 12709 | 0.0 |
| Receipt | gnn_v3d | 22 | 9.4 % | 2.18 | 2736 | 22041 | 12841 | 0.0 |
| Receipt | gnn_v3d_action | 22 | 10.5 % | 3.16 | 2735 | 21834 | 12440 | 0.0 |
| Receipt | gnn_v3d_detail | 22 | 10.5 % | 2.22 | 2848 | 23675 | 11839 | 0.0 |
| HospBilling | gnn_v2_full | 22 | 5.4 % | 1.61 | 1992 | 9655 | 16043 | 0.0 |
| HospBilling | gnn_v3c_k2 | 22 | 11.6 % | 1.81 | 3821 | 27466 | 20716 | 0.0 |
| HospBilling | gnn_v3d | 22 | 11.6 % | 1.81 | 3809 | 28704 | 19849 | 0.0 |
| HospBilling | gnn_v3d_action | 22 | 11.3 % | 2.00 | 3536 | 27104 | 17123 | 0.0 |
| HospBilling | gnn_v3d_detail | 22 | 12.3 % | 1.94 | 3785 | 28093 | 20623 | 0.0 |
| Mean over the logs | gnn_v2_full | | 3.2 % (highest 5.4 %) | | | | | |
| Mean over the logs | gnn_v3c_k2 | | 7.2 % (highest 11.6 %) | | | | | |
| Mean over the logs | gnn_v3d | | 6.1 % (highest 11.6 %) | | | | | |
| Mean over the logs | gnn_v3d_action | | 6.3 % (highest 11.3 %) | | | | | |
| Mean over the logs | gnn_v3d_detail | | 7.4 % (highest 12.3 %) | | | | | |
