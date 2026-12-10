# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v2_full | 22 | 2.5 % | 3.47 | 203 | 1517 | 790 | 0.0 |
| BPIC15_1f | gnn_v3c | 22 | 4.2 % | 2.61 | 411 | 2517 | 694 | 0.0 |
| BPIC15_1f | gnn_v3c_k2 | 22 | 5.3 % | 3.32 | 395 | 3603 | 928 | 0.0 |
| BPIC15_1f | gnn_v3c_k3 | 22 | 7.3 % | 4.00 | 502 | 5897 | 942 | 0.0 |
| BPIC15_1f | gnn_v3c_ts | 22 | 5.4 % | 2.81 | 496 | 3750 | 810 | 0.0 |
| BPIC15_2f | gnn_v2_full | 22 | 2.0 % | 3.39 | 180 | 1329 | 746 | 0.0 |
| BPIC15_2f | gnn_v3c | 22 | 3.3 % | 2.42 | 448 | 2515 | 813 | 0.0 |
| BPIC15_2f | gnn_v3c_k2 | 22 | 4.7 % | 3.26 | 487 | 4253 | 1154 | 0.0 |
| BPIC15_2f | gnn_v3c_k3 | 22 | 6.8 % | 4.30 | 598 | 7079 | 984 | 0.0 |
| BPIC15_2f | gnn_v3c_ts | 22 | 5.0 % | 3.12 | 585 | 4652 | 1046 | 0.0 |
| BPIC15_4f | gnn_v2_full | 22 | 2.6 % | 3.27 | 171 | 1249 | 708 | 0.0 |
| BPIC15_4f | gnn_v3c | 22 | 3.6 % | 1.96 | 382 | 2050 | 836 | 0.0 |
| BPIC15_4f | gnn_v3c_k2 | 22 | 5.5 % | 2.92 | 395 | 3394 | 1010 | 0.0 |
| BPIC15_4f | gnn_v3c_k3 | 22 | 7.5 % | 3.68 | 502 | 5590 | 1070 | 0.0 |
| BPIC15_4f | gnn_v3c_ts | 22 | 5.9 % | 2.68 | 467 | 3421 | 881 | 0.0 |
| BPIC15_5f | gnn_v2_full | 22 | 2.1 % | 3.20 | 188 | 1458 | 709 | 0.0 |
| BPIC15_5f | gnn_v3c | 22 | 3.4 % | 2.31 | 466 | 2709 | 837 | 0.0 |
| BPIC15_5f | gnn_v3c_k2 | 22 | 4.6 % | 3.13 | 461 | 4207 | 998 | 0.0 |
| BPIC15_5f | gnn_v3c_k3 | 22 | 6.4 % | 3.93 | 496 | 5801 | 867 | 0.0 |
| BPIC15_5f | gnn_v3c_ts | 22 | 4.9 % | 2.83 | 496 | 3760 | 850 | 0.0 |
| Receipt | gnn_v2_full | 22 | 4.7 % | 1.94 | 274 | 1539 | 1528 | 0.0 |
| Receipt | gnn_v3c | 22 | 8.1 % | 1.60 | 507 | 2787 | 1072 | 0.0 |
| Receipt | gnn_v3c_k2 | 22 | 10.8 % | 2.37 | 460 | 4278 | 1217 | 0.0 |
| Receipt | gnn_v3c_k3 | 22 | 15.2 % | 2.82 | 643 | 7141 | 1602 | 0.0 |
| Receipt | gnn_v3c_ts | 22 | 10.9 % | 1.85 | 697 | 4975 | 1673 | 0.0 |
| HospBilling | gnn_v2_full | 22 | 4.6 % | 2.09 | 261 | 1537 | 1230 | 0.0 |
| HospBilling | gnn_v3c | 22 | 6.4 % | 1.16 | 568 | 2849 | 1421 | 0.0 |
| HospBilling | gnn_v3c_k2 | 22 | 9.6 % | 1.91 | 611 | 5125 | 1974 | 0.0 |
| HospBilling | gnn_v3c_k3 | 22 | 13.7 % | 2.26 | 671 | 6981 | 1803 | 0.0 |
| HospBilling | gnn_v3c_ts | 22 | 10.6 % | 1.74 | 718 | 5166 | 1597 | 0.0 |
| Mean over the logs | gnn_v2_full | | 3.1 % (highest 4.7 %) | | | | | |
| Mean over the logs | gnn_v3c | | 4.8 % (highest 8.1 %) | | | | | |
| Mean over the logs | gnn_v3c_k2 | | 6.7 % (highest 10.8 %) | | | | | |
| Mean over the logs | gnn_v3c_k3 | | 9.5 % (highest 15.2 %) | | | | | |
| Mean over the logs | gnn_v3c_ts | | 7.1 % (highest 10.9 %) | | | | | |
