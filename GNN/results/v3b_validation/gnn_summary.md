# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v2_full | 22 | 2.6 % | 3.54 | 189 | 1480 | 733 | 0.0 |
| BPIC15_1f | gnn_v3b | 22 | 2.6 % | 3.66 | 205 | 1424 | 723 | 0.0 |
| BPIC15_1f | gnn_v3b_action | 22 | 2.5 % | 3.44 | 205 | 1419 | 825 | 0.0 |
| BPIC15_1f | gnn_v3b_detail | 22 | 2.7 % | 3.69 | 201 | 1439 | 613 | 0.0 |
| BPIC15_2f | gnn_v2_full | 22 | 1.9 % | 3.24 | 178 | 1256 | 744 | 0.0 |
| BPIC15_2f | gnn_v3b | 22 | 2.0 % | 3.76 | 217 | 1575 | 705 | 0.0 |
| BPIC15_2f | gnn_v3b_action | 22 | 2.0 % | 3.34 | 230 | 1587 | 964 | 0.0 |
| BPIC15_2f | gnn_v3b_detail | 22 | 2.0 % | 3.64 | 223 | 1638 | 784 | 0.0 |
| BPIC15_4f | gnn_v2_full | 22 | 2.3 % | 2.95 | 174 | 1250 | 717 | 0.0 |
| BPIC15_4f | gnn_v3b | 22 | 2.6 % | 3.27 | 207 | 1527 | 683 | 0.0 |
| BPIC15_4f | gnn_v3b_action | 22 | 2.3 % | 3.13 | 162 | 1175 | 620 | 0.0 |
| BPIC15_4f | gnn_v3b_detail | 22 | 2.5 % | 3.10 | 211 | 1575 | 736 | 0.0 |
| BPIC15_5f | gnn_v2_full | 22 | 2.2 % | 3.29 | 207 | 1597 | 765 | 0.0 |
| BPIC15_5f | gnn_v3b | 22 | 2.2 % | 3.63 | 226 | 1643 | 777 | 0.0 |
| BPIC15_5f | gnn_v3b_action | 22 | 2.1 % | 3.23 | 217 | 1585 | 835 | 0.0 |
| BPIC15_5f | gnn_v3b_detail | 22 | 2.3 % | 3.58 | 207 | 1559 | 695 | 0.0 |
| Receipt | gnn_v2_full | 22 | 5.2 % | 2.22 | 318 | 1936 | 1712 | 0.0 |
| Receipt | gnn_v3b | 22 | 4.5 % | 1.94 | 268 | 1489 | 1454 | 0.0 |
| Receipt | gnn_v3b_action | 22 | 4.8 % | 2.26 | 283 | 1709 | 1349 | 0.0 |
| Receipt | gnn_v3b_detail | 22 | 4.7 % | 2.06 | 316 | 1889 | 1588 | 0.0 |
| HospBilling | gnn_v2_full | 22 | 3.8 % | 1.60 | 247 | 1416 | 1171 | 0.0 |
| HospBilling | gnn_v3b | 22 | 3.7 % | 1.61 | 247 | 1426 | 1172 | 0.0 |
| HospBilling | gnn_v3b_action | 22 | 3.6 % | 1.44 | 270 | 1421 | 1464 | 0.0 |
| HospBilling | gnn_v3b_detail | 22 | 3.7 % | 1.58 | 269 | 1428 | 1383 | 0.0 |
| Mean over the logs | gnn_v2_full | | 3.0 % (highest 5.2 %) | | | | | |
| Mean over the logs | gnn_v3b | | 2.9 % (highest 4.5 %) | | | | | |
| Mean over the logs | gnn_v3b_action | | 2.9 % (highest 4.8 %) | | | | | |
| Mean over the logs | gnn_v3b_detail | | 3.0 % (highest 4.7 %) | | | | | |
