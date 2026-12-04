# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast | 22 | 1.4 % | 2.51 | 224 | 1494 | 719 | 0.0 |
| BPIC15_1f | gnn_v2b | 22 | 2.1 % | 3.45 | 228 | 1582 | 913 | 0.0 |
| BPIC15_1f | gnn_v2b_share30 | 22 | 2.8 % | 4.37 | 206 | 1513 | 693 | 0.0 |
| BPIC15_1f | gnn_v2b_uniform | 22 | 1.7 % | 3.13 | 226 | 1495 | 898 | 0.0 |
| BPIC15_2f | gnn_v1_fast | 22 | 1.1 % | 3.24 | 176 | 1196 | 410 | 0.0 |
| BPIC15_2f | gnn_v2b | 22 | 1.6 % | 4.35 | 196 | 1357 | 672 | 0.0 |
| BPIC15_2f | gnn_v2b_share30 | 22 | 2.0 % | 4.19 | 212 | 1538 | 778 | 0.0 |
| BPIC15_2f | gnn_v2b_uniform | 22 | 1.1 % | 3.56 | 175 | 1198 | 539 | 0.0 |
| BPIC15_4f | gnn_v1_fast | 22 | 1.6 % | 2.71 | 258 | 1964 | 779 | 0.0 |
| BPIC15_4f | gnn_v2b | 22 | 2.2 % | 3.62 | 194 | 1481 | 616 | 0.0 |
| BPIC15_4f | gnn_v2b_share30 | 22 | 2.3 % | 3.70 | 181 | 1400 | 635 | 0.0 |
| BPIC15_4f | gnn_v2b_uniform | 22 | 1.6 % | 2.77 | 221 | 1677 | 804 | 0.0 |
| BPIC15_5f | gnn_v1_fast | 22 | 1.4 % | 2.82 | 197 | 1394 | 551 | 0.0 |
| BPIC15_5f | gnn_v2b | 22 | 1.9 % | 3.55 | 226 | 1636 | 810 | 0.0 |
| BPIC15_5f | gnn_v2b_share30 | 22 | 2.1 % | 3.85 | 220 | 1611 | 764 | 0.0 |
| BPIC15_5f | gnn_v2b_uniform | 22 | 1.6 % | 3.36 | 195 | 1357 | 655 | 0.0 |
| Receipt | gnn_v1_fast | 22 | 2.4 % | 1.36 | 304 | 1768 | 1921 | 0.0 |
| Receipt | gnn_v2b | 22 | 3.8 % | 1.92 | 383 | 2111 | 2106 | 0.0 |
| Receipt | gnn_v2b_share30 | 22 | 4.2 % | 2.19 | 297 | 1762 | 1623 | 0.0 |
| Receipt | gnn_v2b_uniform | 22 | 2.9 % | 1.57 | 330 | 1812 | 2090 | 0.0 |
| HospBilling | gnn_v1_fast | 22 | 2.5 % | 1.09 | 239 | 1297 | 1363 | 0.0 |
| HospBilling | gnn_v2b | 22 | 3.6 % | 1.51 | 267 | 1447 | 1517 | 0.0 |
| HospBilling | gnn_v2b_share30 | 22 | 4.6 % | 1.81 | 249 | 1425 | 1228 | 0.0 |
| HospBilling | gnn_v2b_uniform | 22 | 2.3 % | 1.02 | 255 | 1196 | 1608 | 0.0 |
| Mean over the logs | gnn_v1_fast | | 1.7 % (highest 2.5 %) | | | | | |
| Mean over the logs | gnn_v2b | | 2.5 % (highest 3.8 %) | | | | | |
| Mean over the logs | gnn_v2b_share30 | | 3.0 % (highest 4.6 %) | | | | | |
| Mean over the logs | gnn_v2b_uniform | | 1.9 % (highest 2.9 %) | | | | | |
