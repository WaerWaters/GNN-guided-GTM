# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast | 22 | 1.4 % | 2.43 | 346 | 2227 | 1519 | 0.0 |
| BPIC15_1f | gnn_v2b | 22 | 2.1 % | 3.32 | 372 | 2467 | 1822 | 0.0 |
| BPIC15_1f | gnn_v2b_share30 | 22 | 2.5 % | 4.11 | 368 | 2859 | 1590 | 0.0 |
| BPIC15_1f | gnn_v2b_uniform | 22 | 1.5 % | 2.78 | 331 | 2160 | 1637 | 0.0 |
| BPIC15_2f | gnn_v1_fast | 22 | 1.0 % | 3.50 | 212 | 1303 | 643 | 0.0 |
| BPIC15_2f | gnn_v2b | 22 | 1.6 % | 4.25 | 242 | 1676 | 983 | 0.0 |
| BPIC15_2f | gnn_v2b_share30 | 22 | 1.9 % | 3.66 | 314 | 2122 | 1370 | 0.0 |
| BPIC15_2f | gnn_v2b_uniform | 22 | 1.1 % | 3.60 | 199 | 1380 | 678 | 0.0 |
| BPIC15_4f | gnn_v1_fast | 22 | 1.7 % | 2.68 | 373 | 2724 | 1546 | 0.0 |
| BPIC15_4f | gnn_v2b | 22 | 2.1 % | 3.36 | 368 | 2784 | 1791 | 0.0 |
| BPIC15_4f | gnn_v2b_share30 | 22 | 2.4 % | 3.75 | 384 | 2914 | 1861 | 0.0 |
| BPIC15_4f | gnn_v2b_uniform | 22 | 1.8 % | 2.91 | 360 | 2677 | 1658 | 0.0 |
| BPIC15_5f | gnn_v1_fast | 22 | 1.5 % | 2.57 | 346 | 2312 | 1435 | 0.0 |
| BPIC15_5f | gnn_v2b | 22 | 2.2 % | 3.83 | 345 | 2418 | 1538 | 0.0 |
| BPIC15_5f | gnn_v2b_share30 | 22 | 2.2 % | 3.77 | 362 | 2612 | 1509 | 0.0 |
| BPIC15_5f | gnn_v2b_uniform | 22 | 1.5 % | 2.90 | 307 | 2074 | 1307 | 0.0 |
| Receipt | gnn_v1_fast | 22 | 2.3 % | 1.34 | 1048 | 5273 | 8364 | 0.0 |
| Receipt | gnn_v2b | 22 | 3.3 % | 1.89 | 1071 | 5770 | 7594 | 0.0 |
| Receipt | gnn_v2b_share30 | 22 | 4.0 % | 2.13 | 1124 | 6123 | 7548 | 0.0 |
| Receipt | gnn_v2b_uniform | 22 | 2.8 % | 1.71 | 1012 | 5165 | 7595 | 0.0 |
| HospBilling | gnn_v1_fast | 22 | 2.8 % | 1.21 | 1399 | 6777 | 12699 | 0.0 |
| HospBilling | gnn_v2b | 22 | 3.8 % | 1.51 | 1530 | 7186 | 12692 | 0.0 |
| HospBilling | gnn_v2b_share30 | 22 | 4.9 % | 2.59 | 1428 | 6923 | 11419 | 0.0 |
| HospBilling | gnn_v2b_uniform | 22 | 2.9 % | 1.19 | 1499 | 6720 | 13732 | 0.0 |
| Mean over the logs | gnn_v1_fast | | 1.8 % (highest 2.8 %) | | | | | |
| Mean over the logs | gnn_v2b | | 2.5 % (highest 3.8 %) | | | | | |
| Mean over the logs | gnn_v2b_share30 | | 3.0 % (highest 4.9 %) | | | | | |
| Mean over the logs | gnn_v2b_uniform | | 1.9 % (highest 2.9 %) | | | | | |
