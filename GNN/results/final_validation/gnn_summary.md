# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_bo | 22 | 4.8 % | 4.46 | 253 | 740 | 721 | 0.0 |
| BPIC15_1f | gnn_old | 22 | 3.9 % | 8.62 | 214 | 1403 | 760 | 0.0 |
| BPIC15_2f | gnn_bo | 22 | 3.0 % | 5.82 | 184 | 615 | 387 | 0.0 |
| BPIC15_2f | gnn_old | 22 | 2.8 % | 10.52 | 153 | 1062 | 296 | 0.0 |
| BPIC15_3f | gnn_bo | 22 | 3.9 % | 4.78 | 172 | 609 | 413 | 0.0 |
| BPIC15_3f | gnn_old | 22 | 3.9 % | 8.01 | 184 | 1488 | 552 | 0.0 |
| BPIC15_4f | gnn_bo | 22 | 5.1 % | 4.63 | 221 | 749 | 618 | 0.0 |
| BPIC15_4f | gnn_old | 22 | 4.2 % | 8.48 | 232 | 1810 | 694 | 0.0 |
| BPIC15_5f | gnn_bo | 22 | 4.1 % | 4.83 | 228 | 755 | 550 | 0.0 |
| BPIC15_5f | gnn_old | 22 | 3.6 % | 9.06 | 186 | 1343 | 508 | 0.0 |
| Receipt | gnn_bo | 22 | 6.7 % | 2.45 | 364 | 859 | 1430 | 0.0 |
| Receipt | gnn_old | 22 | 6.7 % | 4.58 | 307 | 1790 | 1834 | 0.0 |
| HospBilling | gnn_bo | 22 | 6.8 % | 2.12 | 216 | 560 | 844 | 0.0 |
| HospBilling | gnn_old | 22 | 6.6 % | 3.63 | 242 | 1279 | 1524 | 0.0 |
| Mean over the logs | gnn_bo | | 4.9 % (highest 6.8 %) | | | | | |
| Mean over the logs | gnn_old | | 4.5 % (highest 6.7 %) | | | | | |
