# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v2_full | 22 | 2.3 % | 3.27 | 427 | 3189 | 2060 | 0.0 |
| BPIC15_1f | gnn_v3c | 22 | 3.5 % | 2.26 | 941 | 5132 | 2121 | 0.0 |
| BPIC15_1f | gnn_v3c_k2 | 22 | 5.1 % | 3.23 | 950 | 8431 | 2767 | 0.0 |
| BPIC15_2f | gnn_v2_full | 22 | 2.1 % | 3.21 | 385 | 2580 | 2063 | 0.0 |
| BPIC15_2f | gnn_v3c | 22 | 3.3 % | 2.32 | 842 | 4443 | 1905 | 0.0 |
| BPIC15_2f | gnn_v3c_k2 | 22 | 4.9 % | 3.36 | 863 | 7539 | 2304 | 0.0 |
| BPIC15_4f | gnn_v2_full | 22 | 2.4 % | 2.84 | 495 | 3230 | 2850 | 0.0 |
| BPIC15_4f | gnn_v3c | 22 | 3.7 % | 2.03 | 1075 | 5455 | 2747 | 0.0 |
| BPIC15_4f | gnn_v3c_k2 | 22 | 5.5 % | 2.87 | 1146 | 9536 | 3559 | 0.0 |
| BPIC15_5f | gnn_v2_full | 22 | 2.3 % | 3.25 | 424 | 3064 | 1991 | 0.0 |
| BPIC15_5f | gnn_v3c | 22 | 3.4 % | 2.19 | 915 | 4851 | 2106 | 0.0 |
| BPIC15_5f | gnn_v3c_k2 | 22 | 5.0 % | 3.11 | 954 | 8222 | 2626 | 0.0 |
| Receipt | gnn_v2_full | 22 | 4.3 % | 2.06 | 1274 | 7133 | 9456 | 0.0 |
| Receipt | gnn_v3c | 22 | 7.4 % | 1.85 | 2614 | 11930 | 8648 | 0.0 |
| Receipt | gnn_v3c_k2 | 22 | 10.2 % | 2.34 | 2622 | 21369 | 11468 | 0.0 |
| HospBilling | gnn_v2_full | 22 | 5.2 % | 1.76 | 1795 | 8831 | 14348 | 0.0 |
| HospBilling | gnn_v3c | 22 | 8.7 % | 1.58 | 3608 | 15307 | 12849 | 0.0 |
| HospBilling | gnn_v3c_k2 | 22 | 12.4 % | 2.47 | 3468 | 25091 | 18983 | 0.0 |
| Mean over the logs | gnn_v2_full | | 3.1 % (highest 5.2 %) | | | | | |
| Mean over the logs | gnn_v3c | | 5.0 % (highest 8.7 %) | | | | | |
| Mean over the logs | gnn_v3c_k2 | | 7.2 % (highest 12.4 %) | | | | | |
