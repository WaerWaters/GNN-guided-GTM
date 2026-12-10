# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v2_full | 22 | 2.5 % | 3.24 | 460 | 3296 | 2254 | 0.0 |
| BPIC15_1f | gnn_v3c | 22 | 3.7 % | 2.27 | 963 | 5378 | 2186 | 0.0 |
| BPIC15_1f | gnn_v3c_k2 | 22 | 5.5 % | 3.42 | 979 | 8791 | 2699 | 0.0 |
| BPIC15_1f | gnn_v3c_k3 | 22 | 7.4 % | 3.98 | 1123 | 13004 | 2421 | 0.0 |
| BPIC15_1f | gnn_v3c_ts | 22 | 5.3 % | 2.82 | 1130 | 8594 | 2351 | 0.0 |
| BPIC15_2f | gnn_v2_full | 22 | 2.1 % | 3.10 | 405 | 2657 | 2288 | 0.0 |
| BPIC15_2f | gnn_v3c | 22 | 3.4 % | 2.31 | 860 | 4768 | 1891 | 0.0 |
| BPIC15_2f | gnn_v3c_k2 | 22 | 5.1 % | 3.30 | 920 | 7974 | 2425 | 0.0 |
| BPIC15_2f | gnn_v3c_k3 | 22 | 7.1 % | 4.41 | 949 | 11416 | 1672 | 0.0 |
| BPIC15_2f | gnn_v3c_ts | 22 | 5.1 % | 2.99 | 1016 | 7887 | 1941 | 0.0 |
| BPIC15_4f | gnn_v2_full | 22 | 2.4 % | 2.85 | 511 | 3532 | 2812 | 0.0 |
| BPIC15_4f | gnn_v3c | 22 | 3.7 % | 1.90 | 1141 | 5726 | 2959 | 0.0 |
| BPIC15_4f | gnn_v3c_k2 | 22 | 5.8 % | 2.97 | 1165 | 9812 | 3666 | 0.0 |
| BPIC15_4f | gnn_v3c_k3 | 22 | 7.9 % | 3.76 | 1261 | 14061 | 3282 | 0.0 |
| BPIC15_4f | gnn_v3c_ts | 22 | 5.8 % | 2.56 | 1353 | 9533 | 3126 | 0.0 |
| BPIC15_5f | gnn_v2_full | 22 | 2.3 % | 3.16 | 422 | 3070 | 2109 | 0.0 |
| BPIC15_5f | gnn_v3c | 22 | 3.5 % | 2.18 | 942 | 5065 | 2135 | 0.0 |
| BPIC15_5f | gnn_v3c_k2 | 22 | 5.1 % | 3.06 | 995 | 8672 | 2613 | 0.0 |
| BPIC15_5f | gnn_v3c_k3 | 22 | 7.3 % | 4.05 | 1076 | 12430 | 2037 | 0.0 |
| BPIC15_5f | gnn_v3c_ts | 22 | 5.1 % | 2.72 | 1114 | 8452 | 2146 | 0.0 |
| Receipt | gnn_v2_full | 22 | 4.6 % | 2.09 | 1334 | 7656 | 9748 | 0.0 |
| Receipt | gnn_v3c | 22 | 6.7 % | 1.39 | 2887 | 12428 | 10167 | 0.0 |
| Receipt | gnn_v3c_k2 | 22 | 10.7 % | 2.37 | 2744 | 22855 | 11861 | 0.0 |
| Receipt | gnn_v3c_k3 | 22 | 14.4 % | 2.78 | 3122 | 32349 | 11348 | 0.0 |
| Receipt | gnn_v3c_ts | 22 | 10.5 % | 1.84 | 3439 | 22090 | 11602 | 0.0 |
| HospBilling | gnn_v2_full | 22 | 5.7 % | 1.98 | 1902 | 9553 | 14918 | 0.0 |
| HospBilling | gnn_v3c | 22 | 8.3 % | 1.27 | 3971 | 16192 | 14877 | 0.0 |
| HospBilling | gnn_v3c_k2 | 22 | 12.6 % | 2.03 | 3849 | 26555 | 22257 | 0.0 |
| HospBilling | gnn_v3c_k3 | 22 | 18.6 % | 2.61 | 4368 | 40384 | 18492 | 0.0 |
| HospBilling | gnn_v3c_ts | 22 | 12.9 % | 1.60 | 4789 | 28247 | 18466 | 0.0 |
| Mean over the logs | gnn_v2_full | | 3.3 % (highest 5.7 %) | | | | | |
| Mean over the logs | gnn_v3c | | 4.9 % (highest 8.3 %) | | | | | |
| Mean over the logs | gnn_v3c_k2 | | 7.5 % (highest 12.6 %) | | | | | |
| Mean over the logs | gnn_v3c_k3 | | 10.5 % (highest 18.6 %) | | | | | |
| Mean over the logs | gnn_v3c_ts | | 7.5 % (highest 12.9 %) | | | | | |
