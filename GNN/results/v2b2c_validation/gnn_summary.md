# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast | 22 | 1.6 % | 2.61 | 261 | 1744 | 951 | 0.0 |
| BPIC15_1f | gnn_v2b2 | 22 | 2.7 % | 3.81 | 202 | 1511 | 760 | 0.0 |
| BPIC15_1f | gnn_v2b2c | 22 | 2.9 % | 3.94 | 225 | 1721 | 678 | 0.0 |
| BPIC15_1f | gnn_v2b2c_action | 22 | 2.9 % | 4.09 | 198 | 1577 | 556 | 0.0 |
| BPIC15_1f | gnn_v2b2c_detail | 22 | 2.7 % | 3.63 | 228 | 1527 | 900 | 0.0 |
| BPIC15_2f | gnn_v1_fast | 22 | 1.2 % | 3.22 | 190 | 1326 | 474 | 0.0 |
| BPIC15_2f | gnn_v2b2 | 22 | 2.0 % | 3.48 | 202 | 1400 | 909 | 0.0 |
| BPIC15_2f | gnn_v2b2c | 22 | 2.4 % | 4.11 | 243 | 1847 | 818 | 0.0 |
| BPIC15_2f | gnn_v2b2c_action | 22 | 2.5 % | 4.05 | 249 | 1786 | 881 | 0.0 |
| BPIC15_2f | gnn_v2b2c_detail | 22 | 2.0 % | 3.78 | 196 | 1468 | 796 | 0.0 |
| BPIC15_4f | gnn_v1_fast | 22 | 1.9 % | 3.01 | 224 | 1706 | 634 | 0.0 |
| BPIC15_4f | gnn_v2b2 | 22 | 2.5 % | 3.24 | 181 | 1331 | 709 | 0.0 |
| BPIC15_4f | gnn_v2b2c | 22 | 2.9 % | 3.74 | 194 | 1476 | 512 | 0.0 |
| BPIC15_4f | gnn_v2b2c_action | 22 | 2.6 % | 3.62 | 183 | 1391 | 597 | 0.0 |
| BPIC15_4f | gnn_v2b2c_detail | 22 | 2.6 % | 3.48 | 163 | 1178 | 657 | 0.0 |
| BPIC15_5f | gnn_v1_fast | 22 | 1.3 % | 2.59 | 186 | 1357 | 530 | 0.0 |
| BPIC15_5f | gnn_v2b2 | 22 | 2.3 % | 3.71 | 214 | 1560 | 814 | 0.0 |
| BPIC15_5f | gnn_v2b2c | 22 | 2.6 % | 3.83 | 223 | 1651 | 718 | 0.0 |
| BPIC15_5f | gnn_v2b2c_action | 22 | 2.4 % | 3.76 | 218 | 1709 | 747 | 0.0 |
| BPIC15_5f | gnn_v2b2c_detail | 22 | 2.2 % | 3.71 | 222 | 1666 | 919 | 0.0 |
| Receipt | gnn_v1_fast | 22 | 2.7 % | 1.38 | 332 | 1903 | 2000 | 0.0 |
| Receipt | gnn_v2b2 | 22 | 5.1 % | 2.34 | 265 | 1578 | 1398 | 0.0 |
| Receipt | gnn_v2b2c | 22 | 5.1 % | 2.39 | 279 | 1686 | 1349 | 0.0 |
| Receipt | gnn_v2b2c_action | 22 | 5.2 % | 2.37 | 236 | 1555 | 1188 | 0.0 |
| Receipt | gnn_v2b2c_detail | 22 | 5.3 % | 2.41 | 241 | 1573 | 1190 | 0.0 |
| HospBilling | gnn_v1_fast | 22 | 2.8 % | 1.09 | 242 | 1336 | 1385 | 0.0 |
| HospBilling | gnn_v2b2 | 22 | 5.5 % | 1.88 | 265 | 1514 | 1312 | 0.0 |
| HospBilling | gnn_v2b2c | 22 | 5.0 % | 1.63 | 289 | 1501 | 1551 | 0.0 |
| HospBilling | gnn_v2b2c_action | 22 | 5.2 % | 1.81 | 254 | 1387 | 1269 | 0.0 |
| HospBilling | gnn_v2b2c_detail | 22 | 5.4 % | 1.81 | 260 | 1447 | 1343 | 0.0 |
| Mean over the logs | gnn_v1_fast | | 1.9 % (highest 2.8 %) | | | | | |
| Mean over the logs | gnn_v2b2 | | 3.4 % (highest 5.5 %) | | | | | |
| Mean over the logs | gnn_v2b2c | | 3.5 % (highest 5.1 %) | | | | | |
| Mean over the logs | gnn_v2b2c_action | | 3.5 % (highest 5.2 %) | | | | | |
| Mean over the logs | gnn_v2b2c_detail | | 3.4 % (highest 5.4 %) | | | | | |
