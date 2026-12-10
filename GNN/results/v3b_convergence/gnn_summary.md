# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v2_full | 22 | 2.3 % | 3.15 | 447 | 3212 | 2402 | 0.0 |
| BPIC15_1f | gnn_v3b | 22 | 2.4 % | 3.21 | 448 | 2929 | 2170 | 0.0 |
| BPIC15_1f | gnn_v3b_action | 22 | 2.4 % | 3.14 | 457 | 2996 | 2383 | 0.0 |
| BPIC15_1f | gnn_v3b_detail | 22 | 2.6 % | 3.31 | 474 | 3169 | 2297 | 0.0 |
| BPIC15_2f | gnn_v2_full | 22 | 2.1 % | 3.17 | 398 | 2794 | 2140 | 0.0 |
| BPIC15_2f | gnn_v3b | 22 | 2.2 % | 3.49 | 362 | 2473 | 1571 | 0.0 |
| BPIC15_2f | gnn_v3b_action | 22 | 2.3 % | 3.13 | 428 | 2845 | 1959 | 0.0 |
| BPIC15_2f | gnn_v3b_detail | 22 | 2.3 % | 3.51 | 386 | 2684 | 1644 | 0.0 |
| BPIC15_4f | gnn_v2_full | 22 | 2.5 % | 2.81 | 532 | 3640 | 2994 | 0.0 |
| BPIC15_4f | gnn_v3b | 22 | 2.6 % | 3.02 | 524 | 3525 | 2527 | 0.0 |
| BPIC15_4f | gnn_v3b_action | 22 | 2.5 % | 2.83 | 514 | 3553 | 2791 | 0.0 |
| BPIC15_4f | gnn_v3b_detail | 22 | 2.7 % | 2.96 | 537 | 3699 | 2742 | 0.0 |
| BPIC15_5f | gnn_v2_full | 22 | 2.3 % | 3.24 | 423 | 3170 | 2024 | 0.0 |
| BPIC15_5f | gnn_v3b | 22 | 2.5 % | 3.60 | 410 | 2847 | 1856 | 0.0 |
| BPIC15_5f | gnn_v3b_action | 22 | 2.4 % | 3.25 | 435 | 2959 | 2100 | 0.0 |
| BPIC15_5f | gnn_v3b_detail | 22 | 2.6 % | 3.58 | 426 | 3119 | 1847 | 0.0 |
| Receipt | gnn_v2_full | 22 | 4.7 % | 2.15 | 1340 | 7332 | 10164 | 0.0 |
| Receipt | gnn_v3b | 22 | 4.7 % | 2.37 | 1300 | 7296 | 9524 | 0.0 |
| Receipt | gnn_v3b_action | 22 | 4.3 % | 2.12 | 1292 | 7116 | 9326 | 0.0 |
| Receipt | gnn_v3b_detail | 22 | 4.5 % | 2.18 | 1254 | 7296 | 8854 | 0.0 |
| HospBilling | gnn_v2_full | 22 | 5.8 % | 2.19 | 1825 | 8738 | 14429 | 0.0 |
| HospBilling | gnn_v3b | 22 | 4.9 % | 1.48 | 1951 | 9097 | 15773 | 0.0 |
| HospBilling | gnn_v3b_action | 22 | 4.7 % | 1.51 | 1846 | 8764 | 15269 | 0.0 |
| HospBilling | gnn_v3b_detail | 22 | 5.3 % | 1.61 | 1941 | 9397 | 15548 | 0.0 |
| Mean over the logs | gnn_v2_full | | 3.3 % (highest 5.8 %) | | | | | |
| Mean over the logs | gnn_v3b | | 3.2 % (highest 4.9 %) | | | | | |
| Mean over the logs | gnn_v3b_action | | 3.1 % (highest 4.7 %) | | | | | |
| Mean over the logs | gnn_v3b_detail | | 3.3 % (highest 5.3 %) | | | | | |
