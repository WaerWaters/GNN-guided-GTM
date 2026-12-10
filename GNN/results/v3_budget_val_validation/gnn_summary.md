# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v3 | 22 | 5.3 % | 3.30 | 409 | 3802 | 907 | 0.0 |
| BPIC15_1f | gnn_v3_reserve | 22 | 5.5 % | 3.52 | 411 | 3849 | 903 | 0.0 |
| BPIC15_2f | gnn_v3 | 22 | 5.1 % | 3.69 | 463 | 4398 | 902 | 0.0 |
| BPIC15_2f | gnn_v3_reserve | 22 | 4.7 % | 3.46 | 462 | 4274 | 949 | 0.0 |
| BPIC15_4f | gnn_v3 | 22 | 5.6 % | 2.98 | 396 | 3546 | 846 | 0.0 |
| BPIC15_4f | gnn_v3_reserve | 22 | 5.6 % | 3.15 | 408 | 3783 | 833 | 0.0 |
| BPIC15_5f | gnn_v3 | 22 | 4.8 % | 3.22 | 432 | 3992 | 879 | 0.0 |
| BPIC15_5f | gnn_v3_reserve | 22 | 4.7 % | 3.16 | 454 | 4105 | 1014 | 0.0 |
| Receipt | gnn_v3 | 22 | 11.5 % | 2.43 | 507 | 4758 | 1241 | 0.0 |
| Receipt | gnn_v3_reserve | 22 | 11.2 % | 2.42 | 478 | 4540 | 1208 | 0.0 |
| HospBilling | gnn_v3 | 22 | 10.0 % | 1.88 | 553 | 4886 | 1643 | 0.0 |
| HospBilling | gnn_v3_reserve | 22 | 9.4 % | 1.97 | 537 | 4750 | 1591 | 0.0 |
| Mean over the logs | gnn_v3 | | 7.1 % (highest 11.5 %) | | | | | |
| Mean over the logs | gnn_v3_reserve | | 6.8 % (highest 11.2 %) | | | | | |
