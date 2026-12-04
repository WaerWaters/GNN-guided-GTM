# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast | 22 | 1.6 % | 2.48 | 237 | 1504 | 849 | 0.0 |
| BPIC15_1f | gnn_v2a | 22 | 1.7 % | 2.88 | 249 | 1626 | 961 | 0.0 |
| BPIC15_2f | gnn_v1_fast | 22 | 1.0 % | 3.15 | 161 | 1041 | 377 | 0.0 |
| BPIC15_2f | gnn_v2a | 22 | 0.8 % | 3.21 | 147 | 902 | 299 | 0.0 |
| BPIC15_4f | gnn_v1_fast | 22 | 1.6 % | 2.55 | 225 | 1713 | 691 | 0.0 |
| BPIC15_4f | gnn_v2a | 22 | 1.6 % | 2.36 | 280 | 1955 | 872 | 0.0 |
| BPIC15_5f | gnn_v1_fast | 22 | 1.5 % | 2.70 | 193 | 1388 | 525 | 0.0 |
| BPIC15_5f | gnn_v2a | 22 | 1.4 % | 2.65 | 223 | 1494 | 655 | 0.0 |
| Receipt | gnn_v1_fast | 22 | 2.4 % | 1.24 | 262 | 1663 | 1501 | 0.0 |
| Receipt | gnn_v2a | 22 | 2.5 % | 1.29 | 335 | 1993 | 1914 | 0.0 |
| HospBilling | gnn_v1_fast | 22 | 3.0 % | 1.21 | 228 | 1226 | 1350 | 0.0 |
| HospBilling | gnn_v2a | 22 | 2.1 % | 0.82 | 234 | 1189 | 1471 | 0.0 |
| Mean over the logs | gnn_v1_fast | | 1.8 % (highest 3.0 %) | | | | | |
| Mean over the logs | gnn_v2a | | 1.7 % (highest 2.5 %) | | | | | |
