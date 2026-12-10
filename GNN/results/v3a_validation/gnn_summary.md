# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v2_full | 22 | 2.7 % | 3.99 | 198 | 1486 | 760 | 0.0 |
| BPIC15_1f | gnn_v2_joint | 22 | 2.8 % | 4.06 | 208 | 1498 | 803 | 0.0 |
| BPIC15_1f | gnn_v2b2 | 22 | 2.7 % | 3.99 | 191 | 1438 | 675 | 0.0 |
| BPIC15_1f | gnn_v3a | 22 | 2.9 % | 4.31 | 206 | 1549 | 758 | 0.0 |
| BPIC15_2f | gnn_v2_full | 22 | 2.0 % | 3.71 | 190 | 1350 | 789 | 0.0 |
| BPIC15_2f | gnn_v2_joint | 22 | 2.3 % | 4.18 | 210 | 1531 | 811 | 0.0 |
| BPIC15_2f | gnn_v2b2 | 22 | 2.1 % | 3.74 | 197 | 1424 | 813 | 0.0 |
| BPIC15_2f | gnn_v3a | 22 | 2.2 % | 3.89 | 198 | 1448 | 775 | 0.0 |
| BPIC15_4f | gnn_v2_full | 22 | 2.5 % | 3.31 | 180 | 1286 | 658 | 0.0 |
| BPIC15_4f | gnn_v2_joint | 22 | 2.8 % | 3.53 | 186 | 1300 | 765 | 0.0 |
| BPIC15_4f | gnn_v2b2 | 22 | 2.7 % | 3.50 | 190 | 1401 | 728 | 0.0 |
| BPIC15_4f | gnn_v3a | 22 | 2.5 % | 3.46 | 179 | 1299 | 721 | 0.0 |
| BPIC15_5f | gnn_v2_full | 22 | 2.1 % | 3.58 | 215 | 1628 | 832 | 0.0 |
| BPIC15_5f | gnn_v2_joint | 22 | 2.5 % | 4.20 | 212 | 1568 | 871 | 0.0 |
| BPIC15_5f | gnn_v2b2 | 22 | 2.4 % | 3.84 | 225 | 1705 | 818 | 0.0 |
| BPIC15_5f | gnn_v3a | 22 | 2.3 % | 3.94 | 201 | 1558 | 715 | 0.0 |
| Receipt | gnn_v2_full | 22 | 5.0 % | 2.38 | 304 | 1846 | 1587 | 0.0 |
| Receipt | gnn_v2_joint | 22 | 5.5 % | 2.66 | 301 | 1938 | 1530 | 0.0 |
| Receipt | gnn_v2b2 | 22 | 5.1 % | 2.34 | 304 | 1859 | 1529 | 0.0 |
| Receipt | gnn_v3a | 22 | 5.4 % | 2.63 | 290 | 1922 | 1537 | 0.0 |
| HospBilling | gnn_v2_full | 22 | 3.8 % | 1.83 | 233 | 1334 | 1091 | 0.0 |
| HospBilling | gnn_v2_joint | 22 | 6.1 % | 2.16 | 211 | 1241 | 982 | 0.0 |
| HospBilling | gnn_v2b2 | 22 | 5.5 % | 2.81 | 255 | 1433 | 1306 | 0.0 |
| HospBilling | gnn_v3a | 22 | 4.5 % | 1.99 | 250 | 1404 | 1249 | 0.0 |
| Mean over the logs | gnn_v2_full | | 3.0 % (highest 5.0 %) | | | | | |
| Mean over the logs | gnn_v2_joint | | 3.7 % (highest 6.1 %) | | | | | |
| Mean over the logs | gnn_v2b2 | | 3.4 % (highest 5.5 %) | | | | | |
| Mean over the logs | gnn_v3a | | 3.3 % (highest 5.4 %) | | | | | |
