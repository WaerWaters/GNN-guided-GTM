# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v3 | 22 | 5.4 % | 3.53 | 435 | 4063 | 935 | 0.0 |
| BPIC15_1f | gnn_v3_direct | 22 | 6.7 % | 3.55 | 435 | 4058 | 948 | 0.0 |
| BPIC15_2f | gnn_v3 | 22 | 5.0 % | 3.80 | 446 | 4137 | 943 | 0.0 |
| BPIC15_2f | gnn_v3_direct | 22 | 6.0 % | 3.72 | 456 | 4219 | 970 | 0.0 |
| BPIC15_4f | gnn_v3 | 22 | 5.7 % | 3.28 | 391 | 3601 | 843 | 0.0 |
| BPIC15_4f | gnn_v3_direct | 22 | 6.7 % | 3.13 | 400 | 3662 | 867 | 0.0 |
| BPIC15_5f | gnn_v3 | 22 | 4.8 % | 3.28 | 458 | 4179 | 929 | 0.0 |
| BPIC15_5f | gnn_v3_direct | 22 | 5.9 % | 3.33 | 458 | 4179 | 929 | 0.0 |
| Receipt | gnn_v3 | 22 | 11.1 % | 2.43 | 567 | 5201 | 1539 | 0.0 |
| Receipt | gnn_v3_direct | 22 | 16.3 % | 2.50 | 575 | 5249 | 1567 | 0.0 |
| HospBilling | gnn_v3 | 22 | 10.6 % | 2.03 | 532 | 4712 | 1592 | 0.0 |
| HospBilling | gnn_v3_direct | 22 | 16.3 % | 2.31 | 531 | 4742 | 1554 | 0.0 |
| Mean over the logs | gnn_v3 | | 7.1 % (highest 11.1 %) | | | | | |
| Mean over the logs | gnn_v3_direct | | 9.7 % (highest 16.3 %) | | | | | |
