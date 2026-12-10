# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v3c_k2 | 44 | 5.1 % | 3.38 | 423 | 3810 | 1006 | 0.0 |
| BPIC15_1f | gnn_v3d_detail | 44 | 5.3 % | 3.66 | 429 | 4073 | 899 | 0.0 |
| BPIC15_2f | gnn_v3c_k2 | 44 | 4.7 % | 3.48 | 510 | 4456 | 1208 | 0.0 |
| BPIC15_2f | gnn_v3d_detail | 44 | 4.7 % | 3.66 | 477 | 4347 | 1021 | 0.0 |
| BPIC15_4f | gnn_v3c_k2 | 44 | 5.3 % | 3.05 | 393 | 3362 | 1035 | 0.0 |
| BPIC15_4f | gnn_v3d_detail | 44 | 5.3 % | 3.18 | 392 | 3626 | 788 | 0.0 |
| BPIC15_5f | gnn_v3c_k2 | 44 | 4.6 % | 3.32 | 419 | 3720 | 993 | 0.0 |
| BPIC15_5f | gnn_v3d_detail | 44 | 4.6 % | 3.37 | 430 | 3988 | 892 | 0.0 |
| Receipt | gnn_v3c_k2 | 44 | 10.6 % | 2.47 | 518 | 4697 | 1530 | 0.0 |
| Receipt | gnn_v3d_detail | 44 | 10.7 % | 2.44 | 500 | 4690 | 1283 | 0.0 |
| HospBilling | gnn_v3c_k2 | 44 | 9.5 % | 2.09 | 514 | 4333 | 1606 | 0.0 |
| HospBilling | gnn_v3d_detail | 44 | 9.8 % | 2.05 | 535 | 4729 | 1529 | 0.0 |
| Mean over the logs | gnn_v3c_k2 | | 6.6 % (highest 10.6 %) | | | | | |
| Mean over the logs | gnn_v3d_detail | | 6.7 % (highest 10.7 %) | | | | | |
