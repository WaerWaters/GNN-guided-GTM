# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v2_full | 22 | 2.4 % | 3.59 | 399 | 2889 | 2122 | 0.0 |
| BPIC15_1f | gnn_v2_joint | 22 | 2.9 % | 4.17 | 421 | 3081 | 1878 | 0.0 |
| BPIC15_1f | gnn_v2b2 | 22 | 2.8 % | 3.83 | 434 | 3268 | 1947 | 0.0 |
| BPIC15_1f | gnn_v3a | 22 | 2.8 % | 3.98 | 427 | 3120 | 1942 | 0.0 |
| BPIC15_2f | gnn_v2_full | 22 | 2.2 % | 3.54 | 370 | 2598 | 1923 | 0.0 |
| BPIC15_2f | gnn_v2_joint | 22 | 2.3 % | 3.73 | 374 | 2658 | 1792 | 0.0 |
| BPIC15_2f | gnn_v2b2 | 22 | 2.2 % | 3.60 | 374 | 2748 | 1832 | 0.0 |
| BPIC15_2f | gnn_v3a | 22 | 2.4 % | 3.87 | 366 | 2518 | 1820 | 0.0 |
| BPIC15_4f | gnn_v2_full | 22 | 2.6 % | 3.06 | 507 | 3293 | 2658 | 0.0 |
| BPIC15_4f | gnn_v2_joint | 22 | 2.8 % | 3.42 | 486 | 3364 | 2545 | 0.0 |
| BPIC15_4f | gnn_v2b2 | 22 | 2.6 % | 3.31 | 466 | 3206 | 2538 | 0.0 |
| BPIC15_4f | gnn_v3a | 22 | 2.8 % | 3.44 | 483 | 3324 | 2543 | 0.0 |
| BPIC15_5f | gnn_v2_full | 22 | 2.4 % | 3.55 | 404 | 2898 | 1938 | 0.0 |
| BPIC15_5f | gnn_v2_joint | 22 | 2.6 % | 3.79 | 421 | 2989 | 1917 | 0.0 |
| BPIC15_5f | gnn_v2b2 | 22 | 2.4 % | 3.68 | 386 | 2863 | 1862 | 0.0 |
| BPIC15_5f | gnn_v3a | 22 | 2.7 % | 3.97 | 397 | 2726 | 1859 | 0.0 |
| Receipt | gnn_v2_full | 22 | 4.6 % | 2.26 | 1216 | 6417 | 9067 | 0.0 |
| Receipt | gnn_v2_joint | 22 | 5.3 % | 2.78 | 1162 | 7017 | 8408 | 0.0 |
| Receipt | gnn_v2b2 | 22 | 4.8 % | 2.43 | 1223 | 6780 | 9020 | 0.0 |
| Receipt | gnn_v3a | 22 | 5.9 % | 3.33 | 1099 | 7060 | 7961 | 0.0 |
| HospBilling | gnn_v2_full | 22 | 5.5 % | 2.00 | 1691 | 8605 | 13151 | 0.0 |
| HospBilling | gnn_v2_joint | 22 | 7.1 % | 2.83 | 1806 | 8246 | 15852 | 0.0 |
| HospBilling | gnn_v2b2 | 22 | 6.0 % | 2.09 | 1763 | 9197 | 13471 | 0.0 |
| HospBilling | gnn_v3a | 22 | 6.1 % | 2.15 | 1693 | 7945 | 14799 | 0.0 |
| Mean over the logs | gnn_v2_full | | 3.3 % (highest 5.5 %) | | | | | |
| Mean over the logs | gnn_v2_joint | | 3.9 % (highest 7.1 %) | | | | | |
| Mean over the logs | gnn_v2b2 | | 3.5 % (highest 6.0 %) | | | | | |
| Mean over the logs | gnn_v3a | | 3.8 % (highest 6.1 %) | | | | | |
