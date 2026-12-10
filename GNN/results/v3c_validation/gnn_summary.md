# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v2_full | 22 | 2.5 % | 3.57 | 206 | 1580 | 817 | 0.0 |
| BPIC15_1f | gnn_v3c | 22 | 4.0 % | 2.66 | 408 | 2499 | 687 | 0.0 |
| BPIC15_1f | gnn_v3c_k2 | 22 | 5.4 % | 3.69 | 425 | 3960 | 972 | 0.0 |
| BPIC15_2f | gnn_v2_full | 22 | 1.9 % | 3.45 | 186 | 1338 | 830 | 0.0 |
| BPIC15_2f | gnn_v3c | 22 | 3.2 % | 2.53 | 434 | 2480 | 861 | 0.0 |
| BPIC15_2f | gnn_v3c_k2 | 22 | 4.6 % | 3.60 | 427 | 3818 | 953 | 0.0 |
| BPIC15_4f | gnn_v2_full | 22 | 2.4 % | 3.02 | 199 | 1406 | 764 | 0.0 |
| BPIC15_4f | gnn_v3c | 22 | 3.6 % | 2.12 | 354 | 1959 | 703 | 0.0 |
| BPIC15_4f | gnn_v3c_k2 | 22 | 5.3 % | 3.06 | 377 | 3259 | 987 | 0.0 |
| BPIC15_5f | gnn_v2_full | 22 | 2.3 % | 3.48 | 228 | 1730 | 801 | 0.0 |
| BPIC15_5f | gnn_v3c | 22 | 3.2 % | 2.38 | 424 | 2456 | 794 | 0.0 |
| BPIC15_5f | gnn_v3c_k2 | 22 | 4.6 % | 3.17 | 457 | 3972 | 1086 | 0.0 |
| Receipt | gnn_v2_full | 22 | 5.1 % | 2.26 | 301 | 1825 | 1532 | 0.0 |
| Receipt | gnn_v3c | 22 | 7.8 % | 1.68 | 540 | 2977 | 1210 | 0.0 |
| Receipt | gnn_v3c_k2 | 22 | 10.6 % | 2.49 | 526 | 4774 | 1503 | 0.0 |
| HospBilling | gnn_v2_full | 22 | 4.2 % | 1.73 | 266 | 1546 | 1311 | 0.0 |
| HospBilling | gnn_v3c | 22 | 6.8 % | 1.40 | 537 | 2752 | 1269 | 0.0 |
| HospBilling | gnn_v3c_k2 | 22 | 9.4 % | 1.96 | 544 | 4685 | 1629 | 0.0 |
| Mean over the logs | gnn_v2_full | | 3.0 % (highest 5.1 %) | | | | | |
| Mean over the logs | gnn_v3c | | 4.8 % (highest 7.8 %) | | | | | |
| Mean over the logs | gnn_v3c_k2 | | 6.7 % (highest 10.6 %) | | | | | |
