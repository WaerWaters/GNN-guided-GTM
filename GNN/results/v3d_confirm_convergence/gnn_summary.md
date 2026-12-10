# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v3c_k2 | 44 | 5.3 % | 3.33 | 953 | 8355 | 2703 | 0.0 |
| BPIC15_1f | gnn_v3d_detail | 44 | 5.3 % | 3.48 | 907 | 8326 | 2340 | 0.0 |
| BPIC15_2f | gnn_v3c_k2 | 44 | 4.9 % | 3.34 | 870 | 7524 | 2300 | 0.0 |
| BPIC15_2f | gnn_v3d_detail | 44 | 5.0 % | 3.59 | 821 | 7492 | 1895 | 0.0 |
| BPIC15_4f | gnn_v3c_k2 | 44 | 5.4 % | 2.98 | 1093 | 9178 | 3523 | 0.0 |
| BPIC15_4f | gnn_v3d_detail | 44 | 5.6 % | 3.08 | 1083 | 9343 | 3077 | 0.0 |
| BPIC15_5f | gnn_v3c_k2 | 44 | 5.0 % | 3.25 | 921 | 8011 | 2530 | 0.0 |
| BPIC15_5f | gnn_v3d_detail | 44 | 5.1 % | 3.30 | 914 | 8154 | 2263 | 0.0 |
| Receipt | gnn_v3c_k2 | 44 | 10.5 % | 2.45 | 2596 | 20552 | 11620 | 0.0 |
| Receipt | gnn_v3d_detail | 44 | 10.5 % | 2.38 | 2637 | 22035 | 10957 | 0.0 |
| HospBilling | gnn_v3c_k2 | 44 | 11.9 % | 1.95 | 3617 | 26338 | 19676 | 0.0 |
| HospBilling | gnn_v3d_detail | 44 | 12.2 % | 2.15 | 3448 | 25862 | 18724 | 0.0 |
| Mean over the logs | gnn_v3c_k2 | | 7.2 % (highest 11.9 %) | | | | | |
| Mean over the logs | gnn_v3d_detail | | 7.3 % (highest 12.2 %) | | | | | |
