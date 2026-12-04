# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast | 22 | 1.8 % | 2.59 | 252 | 1697 | 891 | 0.0 |
| BPIC15_1f | gnn_v2b2_head | 22 | 2.7 % | 3.42 | 199 | 1548 | 713 | 0.0 |
| BPIC15_1f | gnn_v2b2_head_s30 | 22 | 3.0 % | 3.87 | 182 | 1470 | 563 | 0.0 |
| BPIC15_1f | gnn_v2b2_s30 | 22 | 2.5 % | 3.41 | 199 | 1473 | 734 | 0.0 |
| BPIC15_1f | gnn_v2b2_s50 | 22 | 2.6 % | 3.52 | 198 | 1462 | 692 | 0.0 |
| BPIC15_1f | gnn_v2b2_s70 | 22 | 2.9 % | 3.79 | 179 | 1386 | 564 | 0.0 |
| BPIC15_1f | gnn_v2b_share30 | 22 | 2.5 % | 3.25 | 202 | 1461 | 663 | 0.0 |
| BPIC15_2f | gnn_v1_fast | 22 | 1.1 % | 2.82 | 200 | 1334 | 486 | 0.0 |
| BPIC15_2f | gnn_v2b2_head | 22 | 2.1 % | 3.47 | 187 | 1397 | 795 | 0.0 |
| BPIC15_2f | gnn_v2b2_head_s30 | 22 | 2.2 % | 3.70 | 180 | 1359 | 681 | 0.0 |
| BPIC15_2f | gnn_v2b2_s30 | 22 | 2.1 % | 3.35 | 244 | 1714 | 925 | 0.0 |
| BPIC15_2f | gnn_v2b2_s50 | 22 | 2.3 % | 3.77 | 243 | 1891 | 820 | 0.0 |
| BPIC15_2f | gnn_v2b2_s70 | 22 | 2.6 % | 4.24 | 231 | 1793 | 713 | 0.0 |
| BPIC15_2f | gnn_v2b_share30 | 22 | 2.0 % | 3.60 | 214 | 1556 | 785 | 0.0 |
| BPIC15_4f | gnn_v1_fast | 22 | 1.6 % | 2.24 | 239 | 1791 | 650 | 0.0 |
| BPIC15_4f | gnn_v2b2_head | 22 | 2.5 % | 2.93 | 191 | 1357 | 773 | 0.0 |
| BPIC15_4f | gnn_v2b2_head_s30 | 22 | 2.6 % | 2.90 | 194 | 1416 | 726 | 0.0 |
| BPIC15_4f | gnn_v2b2_s30 | 22 | 2.5 % | 3.12 | 181 | 1405 | 602 | 0.0 |
| BPIC15_4f | gnn_v2b2_s50 | 22 | 2.7 % | 3.12 | 192 | 1399 | 670 | 0.0 |
| BPIC15_4f | gnn_v2b2_s70 | 22 | 2.7 % | 3.48 | 198 | 1552 | 671 | 0.0 |
| BPIC15_4f | gnn_v2b_share30 | 22 | 2.6 % | 3.41 | 179 | 1418 | 542 | 0.0 |
| BPIC15_5f | gnn_v1_fast | 22 | 1.4 % | 2.42 | 194 | 1480 | 566 | 0.0 |
| BPIC15_5f | gnn_v2b2_head | 22 | 2.4 % | 3.36 | 223 | 1705 | 822 | 0.0 |
| BPIC15_5f | gnn_v2b2_head_s30 | 22 | 2.5 % | 3.50 | 198 | 1529 | 729 | 0.0 |
| BPIC15_5f | gnn_v2b2_s30 | 22 | 2.3 % | 3.40 | 208 | 1504 | 692 | 0.0 |
| BPIC15_5f | gnn_v2b2_s50 | 22 | 2.3 % | 3.60 | 190 | 1502 | 620 | 0.0 |
| BPIC15_5f | gnn_v2b2_s70 | 22 | 2.8 % | 4.20 | 235 | 1920 | 703 | 0.0 |
| BPIC15_5f | gnn_v2b_share30 | 22 | 2.2 % | 3.32 | 199 | 1495 | 649 | 0.0 |
| Receipt | gnn_v1_fast | 22 | 2.6 % | 1.19 | 309 | 1808 | 1808 | 0.0 |
| Receipt | gnn_v2b2_head | 22 | 4.8 % | 1.95 | 301 | 1703 | 1684 | 0.0 |
| Receipt | gnn_v2b2_head_s30 | 22 | 5.4 % | 2.25 | 266 | 1750 | 1352 | 0.0 |
| Receipt | gnn_v2b2_s30 | 22 | 4.0 % | 1.78 | 374 | 2022 | 2015 | 0.0 |
| Receipt | gnn_v2b2_s50 | 22 | 4.9 % | 1.99 | 321 | 2000 | 1515 | 0.0 |
| Receipt | gnn_v2b2_s70 | 22 | 5.2 % | 2.12 | 306 | 1810 | 1587 | 0.0 |
| Receipt | gnn_v2b_share30 | 22 | 4.0 % | 1.60 | 336 | 1875 | 1796 | 0.0 |
| HospBilling | gnn_v1_fast | 22 | 2.4 % | 0.85 | 235 | 1275 | 1436 | 0.0 |
| HospBilling | gnn_v2b2_head | 22 | 5.3 % | 1.69 | 245 | 1381 | 1261 | 0.0 |
| HospBilling | gnn_v2b2_head_s30 | 22 | 5.6 % | 1.68 | 307 | 1668 | 1661 | 0.0 |
| HospBilling | gnn_v2b2_s30 | 22 | 4.4 % | 1.43 | 250 | 1330 | 1329 | 0.0 |
| HospBilling | gnn_v2b2_s50 | 22 | 5.6 % | 1.79 | 234 | 1310 | 1168 | 0.0 |
| HospBilling | gnn_v2b2_s70 | 22 | 4.9 % | 1.55 | 236 | 1347 | 1128 | 0.0 |
| HospBilling | gnn_v2b_share30 | 22 | 4.3 % | 1.54 | 252 | 1410 | 1263 | 0.0 |
| Mean over the logs | gnn_v1_fast | | 1.8 % (highest 2.6 %) | | | | | |
| Mean over the logs | gnn_v2b2_head | | 3.3 % (highest 5.3 %) | | | | | |
| Mean over the logs | gnn_v2b2_head_s30 | | 3.5 % (highest 5.6 %) | | | | | |
| Mean over the logs | gnn_v2b2_s30 | | 3.0 % (highest 4.4 %) | | | | | |
| Mean over the logs | gnn_v2b2_s50 | | 3.4 % (highest 5.6 %) | | | | | |
| Mean over the logs | gnn_v2b2_s70 | | 3.5 % (highest 5.2 %) | | | | | |
| Mean over the logs | gnn_v2b_share30 | | 2.9 % (highest 4.3 %) | | | | | |
