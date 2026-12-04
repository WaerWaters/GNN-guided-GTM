# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast | 22 | 1.4 % | 1.95 | 442 | 2737 | 2112 | 0.0 |
| BPIC15_1f | gnn_v2b2_head | 22 | 2.4 % | 3.19 | 453 | 3249 | 2391 | 0.0 |
| BPIC15_1f | gnn_v2b2_head_s30 | 22 | 2.6 % | 3.47 | 446 | 3390 | 2163 | 0.0 |
| BPIC15_1f | gnn_v2b2_s30 | 22 | 2.4 % | 3.12 | 460 | 3226 | 2327 | 0.0 |
| BPIC15_1f | gnn_v2b2_s50 | 22 | 2.6 % | 3.38 | 460 | 3279 | 2273 | 0.0 |
| BPIC15_1f | gnn_v2b2_s70 | 22 | 2.8 % | 3.60 | 471 | 3650 | 2045 | 0.0 |
| BPIC15_1f | gnn_v2b_share30 | 22 | 2.5 % | 3.17 | 467 | 3466 | 2200 | 0.0 |
| BPIC15_2f | gnn_v1_fast | 22 | 1.3 % | 2.75 | 298 | 2013 | 1087 | 0.0 |
| BPIC15_2f | gnn_v2b2_head | 22 | 2.2 % | 3.17 | 419 | 2893 | 2221 | 0.0 |
| BPIC15_2f | gnn_v2b2_head_s30 | 22 | 2.3 % | 3.44 | 404 | 3138 | 1824 | 0.0 |
| BPIC15_2f | gnn_v2b2_s30 | 22 | 2.2 % | 3.12 | 419 | 2968 | 1836 | 0.0 |
| BPIC15_2f | gnn_v2b2_s50 | 22 | 2.3 % | 3.28 | 417 | 2980 | 1883 | 0.0 |
| BPIC15_2f | gnn_v2b2_s70 | 22 | 2.5 % | 3.66 | 420 | 3080 | 1718 | 0.0 |
| BPIC15_2f | gnn_v2b_share30 | 22 | 2.1 % | 3.23 | 401 | 2674 | 1871 | 0.0 |
| BPIC15_4f | gnn_v1_fast | 22 | 1.6 % | 2.10 | 465 | 3369 | 2131 | 0.0 |
| BPIC15_4f | gnn_v2b2_head | 22 | 2.5 % | 2.66 | 565 | 3677 | 3120 | 0.0 |
| BPIC15_4f | gnn_v2b2_head_s30 | 22 | 2.5 % | 2.73 | 554 | 3501 | 3298 | 0.0 |
| BPIC15_4f | gnn_v2b2_s30 | 22 | 2.3 % | 2.72 | 510 | 3575 | 2745 | 0.0 |
| BPIC15_4f | gnn_v2b2_s50 | 22 | 2.7 % | 3.12 | 520 | 3789 | 2577 | 0.0 |
| BPIC15_4f | gnn_v2b2_s70 | 22 | 2.9 % | 3.33 | 523 | 3923 | 2447 | 0.0 |
| BPIC15_4f | gnn_v2b_share30 | 22 | 2.6 % | 2.97 | 525 | 3711 | 2627 | 0.0 |
| BPIC15_5f | gnn_v1_fast | 22 | 1.3 % | 1.90 | 415 | 2858 | 1931 | 0.0 |
| BPIC15_5f | gnn_v2b2_head | 22 | 2.3 % | 3.08 | 464 | 3279 | 2276 | 0.0 |
| BPIC15_5f | gnn_v2b2_head_s30 | 22 | 2.4 % | 3.25 | 451 | 3280 | 2192 | 0.0 |
| BPIC15_5f | gnn_v2b2_s30 | 22 | 2.2 % | 3.12 | 419 | 3158 | 2002 | 0.0 |
| BPIC15_5f | gnn_v2b2_s50 | 22 | 2.4 % | 3.47 | 412 | 3344 | 1820 | 0.0 |
| BPIC15_5f | gnn_v2b2_s70 | 22 | 2.6 % | 3.68 | 420 | 3444 | 1600 | 0.0 |
| BPIC15_5f | gnn_v2b_share30 | 22 | 2.1 % | 2.94 | 431 | 2970 | 2156 | 0.0 |
| Receipt | gnn_v1_fast | 22 | 2.3 % | 1.15 | 1242 | 6632 | 10435 | 0.0 |
| Receipt | gnn_v2b2_head | 22 | 4.6 % | 2.11 | 1330 | 7411 | 10008 | 0.0 |
| Receipt | gnn_v2b2_head_s30 | 22 | 4.8 % | 2.25 | 1334 | 7596 | 9956 | 0.0 |
| Receipt | gnn_v2b2_s30 | 22 | 4.0 % | 1.85 | 1316 | 7076 | 9350 | 0.0 |
| Receipt | gnn_v2b2_s50 | 22 | 3.8 % | 1.63 | 1416 | 6861 | 10466 | 0.0 |
| Receipt | gnn_v2b2_s70 | 22 | 4.5 % | 2.02 | 1348 | 7606 | 9620 | 0.0 |
| Receipt | gnn_v2b_share30 | 22 | 4.2 % | 1.98 | 1298 | 7240 | 9213 | 0.0 |
| HospBilling | gnn_v1_fast | 22 | 2.9 % | 1.14 | 1617 | 8106 | 14636 | 0.0 |
| HospBilling | gnn_v2b2_head | 22 | 5.3 % | 1.86 | 1926 | 9304 | 15695 | 0.0 |
| HospBilling | gnn_v2b2_head_s30 | 22 | 5.5 % | 1.60 | 2062 | 9369 | 16969 | 0.0 |
| HospBilling | gnn_v2b2_s30 | 22 | 4.4 % | 1.34 | 1952 | 9157 | 16233 | 0.0 |
| HospBilling | gnn_v2b2_s50 | 22 | 5.3 % | 3.91 | 1697 | 8319 | 13652 | 0.0 |
| HospBilling | gnn_v2b2_s70 | 22 | 5.2 % | 1.69 | 1869 | 9758 | 15100 | 0.0 |
| HospBilling | gnn_v2b_share30 | 22 | 4.6 % | 1.45 | 1911 | 8991 | 16110 | 0.0 |
| Mean over the logs | gnn_v1_fast | | 1.8 % (highest 2.9 %) | | | | | |
| Mean over the logs | gnn_v2b2_head | | 3.2 % (highest 5.3 %) | | | | | |
| Mean over the logs | gnn_v2b2_head_s30 | | 3.4 % (highest 5.5 %) | | | | | |
| Mean over the logs | gnn_v2b2_s30 | | 2.9 % (highest 4.4 %) | | | | | |
| Mean over the logs | gnn_v2b2_s50 | | 3.2 % (highest 5.3 %) | | | | | |
| Mean over the logs | gnn_v2b2_s70 | | 3.4 % (highest 5.2 %) | | | | | |
| Mean over the logs | gnn_v2b_share30 | | 3.0 % (highest 4.6 %) | | | | | |
