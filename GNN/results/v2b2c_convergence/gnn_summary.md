# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast | 22 | 1.7 % | 2.63 | 391 | 2552 | 1890 | 0.0 |
| BPIC15_1f | gnn_v2b2 | 22 | 2.4 % | 3.55 | 399 | 2949 | 2038 | 0.0 |
| BPIC15_1f | gnn_v2b2c | 22 | 2.7 % | 3.49 | 461 | 3369 | 2032 | 0.0 |
| BPIC15_1f | gnn_v2b2c_action | 22 | 2.6 % | 3.41 | 466 | 3057 | 2424 | 0.0 |
| BPIC15_1f | gnn_v2b2c_detail | 22 | 2.7 % | 3.65 | 447 | 3093 | 2141 | 0.0 |
| BPIC15_2f | gnn_v1_fast | 22 | 1.3 % | 2.96 | 271 | 1891 | 936 | 0.0 |
| BPIC15_2f | gnn_v2b2 | 22 | 2.4 % | 3.82 | 381 | 2734 | 1961 | 0.0 |
| BPIC15_2f | gnn_v2b2c | 22 | 2.5 % | 3.67 | 419 | 2891 | 1817 | 0.0 |
| BPIC15_2f | gnn_v2b2c_action | 22 | 2.6 % | 3.82 | 419 | 3002 | 1712 | 0.0 |
| BPIC15_2f | gnn_v2b2c_detail | 22 | 2.2 % | 3.66 | 361 | 2588 | 1857 | 0.0 |
| BPIC15_4f | gnn_v1_fast | 22 | 1.7 % | 2.54 | 412 | 3102 | 1665 | 0.0 |
| BPIC15_4f | gnn_v2b2 | 22 | 2.5 % | 3.10 | 485 | 3192 | 2863 | 0.0 |
| BPIC15_4f | gnn_v2b2c | 22 | 2.8 % | 3.17 | 530 | 3414 | 2705 | 0.0 |
| BPIC15_4f | gnn_v2b2c_action | 22 | 2.5 % | 3.10 | 486 | 3145 | 2704 | 0.0 |
| BPIC15_4f | gnn_v2b2c_detail | 22 | 2.7 % | 3.26 | 490 | 3437 | 2607 | 0.0 |
| BPIC15_5f | gnn_v1_fast | 22 | 1.5 % | 2.36 | 384 | 2501 | 1692 | 0.0 |
| BPIC15_5f | gnn_v2b2 | 22 | 2.4 % | 3.52 | 412 | 3024 | 1944 | 0.0 |
| BPIC15_5f | gnn_v2b2c | 22 | 2.6 % | 3.74 | 425 | 3292 | 1716 | 0.0 |
| BPIC15_5f | gnn_v2b2c_action | 22 | 2.6 % | 3.51 | 453 | 3127 | 2056 | 0.0 |
| BPIC15_5f | gnn_v2b2c_detail | 22 | 2.4 % | 3.66 | 395 | 2906 | 1857 | 0.0 |
| Receipt | gnn_v1_fast | 22 | 3.6 % | 2.31 | 991 | 6448 | 7145 | 0.0 |
| Receipt | gnn_v2b2 | 22 | 4.4 % | 2.12 | 1254 | 6869 | 9351 | 0.0 |
| Receipt | gnn_v2b2c | 22 | 5.0 % | 2.81 | 1179 | 6586 | 8620 | 0.0 |
| Receipt | gnn_v2b2c_action | 22 | 4.8 % | 2.41 | 1212 | 7120 | 8862 | 0.0 |
| Receipt | gnn_v2b2c_detail | 22 | 4.9 % | 2.35 | 1259 | 6909 | 9710 | 0.0 |
| HospBilling | gnn_v1_fast | 22 | 3.1 % | 1.27 | 1534 | 7629 | 13870 | 0.0 |
| HospBilling | gnn_v2b2 | 22 | 5.5 % | 1.81 | 1851 | 8799 | 14794 | 0.0 |
| HospBilling | gnn_v2b2c | 22 | 5.5 % | 1.69 | 1956 | 8785 | 16049 | 0.0 |
| HospBilling | gnn_v2b2c_action | 22 | 5.5 % | 1.76 | 1881 | 8797 | 15285 | 0.0 |
| HospBilling | gnn_v2b2c_detail | 22 | 5.7 % | 1.81 | 1899 | 8918 | 15765 | 0.0 |
| Mean over the logs | gnn_v1_fast | | 2.1 % (highest 3.6 %) | | | | | |
| Mean over the logs | gnn_v2b2 | | 3.3 % (highest 5.5 %) | | | | | |
| Mean over the logs | gnn_v2b2c | | 3.5 % (highest 5.5 %) | | | | | |
| Mean over the logs | gnn_v2b2c_action | | 3.4 % (highest 5.5 %) | | | | | |
| Mean over the logs | gnn_v2b2c_detail | | 3.4 % (highest 5.7 %) | | | | | |
