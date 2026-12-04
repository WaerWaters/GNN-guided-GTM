# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast | 22 | 1.7 % | 2.44 | 412 | 2565 | 2043 | 0.0 |
| BPIC15_1f | gnn_v2a | 22 | 1.5 % | 2.46 | 368 | 2364 | 1626 | 0.0 |
| BPIC15_2f | gnn_v1_fast | 22 | 1.1 % | 3.04 | 229 | 1575 | 700 | 0.0 |
| BPIC15_2f | gnn_v2a | 22 | 0.9 % | 3.12 | 170 | 991 | 435 | 0.0 |
| BPIC15_4f | gnn_v1_fast | 22 | 1.4 % | 1.92 | 443 | 3100 | 2071 | 0.0 |
| BPIC15_4f | gnn_v2a | 22 | 1.6 % | 2.25 | 422 | 3076 | 1712 | 0.0 |
| BPIC15_5f | gnn_v1_fast | 22 | 1.4 % | 2.05 | 398 | 2644 | 1806 | 0.0 |
| BPIC15_5f | gnn_v2a | 22 | 1.5 % | 2.63 | 345 | 2232 | 1338 | 0.0 |
| Receipt | gnn_v1_fast | 22 | 2.7 % | 1.61 | 1082 | 6383 | 8367 | 0.0 |
| Receipt | gnn_v2a | 22 | 2.2 % | 1.22 | 1122 | 6203 | 8937 | 0.0 |
| HospBilling | gnn_v1_fast | 22 | 2.4 % | 0.94 | 1547 | 7900 | 13896 | 0.0 |
| HospBilling | gnn_v2a | 22 | 2.5 % | 1.01 | 1565 | 6826 | 14485 | 0.0 |
| Mean over the logs | gnn_v1_fast | | 1.8 % (highest 2.7 %) | | | | | |
| Mean over the logs | gnn_v2a | | 1.7 % (highest 2.5 %) | | | | | |
