# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v2_full | 22 | 2.5 % | 3.47 | 185 | 1423 | 697 | 0.0 |
| BPIC15_1f | gnn_v3c_k2 | 22 | 5.6 % | 3.49 | 436 | 4048 | 1005 | 0.0 |
| BPIC15_1f | gnn_v3d | 22 | 4.0 % | 3.03 | 383 | 3792 | 1023 | 0.0 |
| BPIC15_1f | gnn_v3d_action | 22 | 4.0 % | 3.01 | 404 | 3955 | 1130 | 0.0 |
| BPIC15_1f | gnn_v3d_detail | 22 | 5.3 % | 3.36 | 411 | 3877 | 860 | 0.0 |
| BPIC15_2f | gnn_v2_full | 22 | 2.0 % | 3.43 | 177 | 1273 | 771 | 0.0 |
| BPIC15_2f | gnn_v3c_k2 | 22 | 4.7 % | 3.63 | 394 | 3626 | 875 | 0.0 |
| BPIC15_2f | gnn_v3d | 22 | 3.4 % | 3.47 | 368 | 3670 | 1078 | 0.0 |
| BPIC15_2f | gnn_v3d_action | 22 | 3.4 % | 3.32 | 387 | 3822 | 1122 | 0.0 |
| BPIC15_2f | gnn_v3d_detail | 22 | 4.7 % | 3.43 | 464 | 4194 | 1013 | 0.0 |
| BPIC15_4f | gnn_v2_full | 22 | 2.4 % | 2.92 | 190 | 1371 | 716 | 0.0 |
| BPIC15_4f | gnn_v3c_k2 | 22 | 5.2 % | 2.78 | 415 | 3574 | 1045 | 0.0 |
| BPIC15_4f | gnn_v3d | 22 | 4.4 % | 3.08 | 310 | 3073 | 799 | 0.0 |
| BPIC15_4f | gnn_v3d_action | 22 | 4.0 % | 2.96 | 319 | 3246 | 834 | 0.0 |
| BPIC15_4f | gnn_v3d_detail | 22 | 5.5 % | 3.13 | 412 | 3805 | 849 | 0.0 |
| BPIC15_5f | gnn_v2_full | 22 | 2.1 % | 3.17 | 201 | 1492 | 764 | 0.0 |
| BPIC15_5f | gnn_v3c_k2 | 22 | 4.8 % | 3.18 | 426 | 3785 | 974 | 0.0 |
| BPIC15_5f | gnn_v3d | 22 | 3.7 % | 3.24 | 416 | 4182 | 1141 | 0.0 |
| BPIC15_5f | gnn_v3d_action | 22 | 3.6 % | 2.99 | 440 | 4156 | 1252 | 0.0 |
| BPIC15_5f | gnn_v3d_detail | 22 | 4.6 % | 3.22 | 417 | 3908 | 855 | 0.0 |
| Receipt | gnn_v2_full | 22 | 4.7 % | 2.00 | 277 | 1660 | 1409 | 0.0 |
| Receipt | gnn_v3c_k2 | 22 | 10.9 % | 2.43 | 517 | 4781 | 1483 | 0.0 |
| Receipt | gnn_v3d | 22 | 9.9 % | 2.08 | 557 | 5016 | 1679 | 0.0 |
| Receipt | gnn_v3d_action | 22 | 10.3 % | 2.23 | 526 | 4663 | 1545 | 0.0 |
| Receipt | gnn_v3d_detail | 22 | 11.0 % | 2.32 | 490 | 4596 | 1241 | 0.0 |
| HospBilling | gnn_v2_full | 22 | 4.4 % | 1.88 | 234 | 1384 | 1101 | 0.0 |
| HospBilling | gnn_v3c_k2 | 22 | 9.2 % | 1.94 | 461 | 4008 | 1364 | 0.0 |
| HospBilling | gnn_v3d | 22 | 8.3 % | 1.66 | 514 | 4358 | 1694 | 0.0 |
| HospBilling | gnn_v3d_action | 22 | 8.7 % | 1.75 | 616 | 5144 | 1898 | 0.0 |
| HospBilling | gnn_v3d_detail | 22 | 10.4 % | 2.09 | 542 | 4773 | 1542 | 0.0 |
| Mean over the logs | gnn_v2_full | | 3.0 % (highest 4.7 %) | | | | | |
| Mean over the logs | gnn_v3c_k2 | | 6.7 % (highest 10.9 %) | | | | | |
| Mean over the logs | gnn_v3d | | 5.6 % (highest 9.9 %) | | | | | |
| Mean over the logs | gnn_v3d_action | | 5.7 % (highest 10.3 %) | | | | | |
| Mean over the logs | gnn_v3d_detail | | 6.9 % (highest 11.0 %) | | | | | |
