# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v3 | 22 | 5.5 % | 3.74 | 412 | 3894 | 875 | 0.0 |
| BPIC15_1f | gnn_v3_h16l2 | 22 | 4.0 % | 3.06 | 383 | 4053 | 687 | 0.0 |
| BPIC15_1f | gnn_v3_h32l3 | 22 | 4.3 % | 2.79 | 490 | 4575 | 935 | 0.0 |
| BPIC15_1f | gnn_v3_h48l4 | 22 | 5.8 % | 4.00 | 444 | 4281 | 925 | 0.0 |
| BPIC15_1f | gnn_v3_h64l6 | 22 | 8.1 % | 4.86 | 535 | 4515 | 1190 | 0.0 |
| BPIC15_1f | gnn_v3_h96l4 | 22 | 9.5 % | 5.63 | 527 | 4411 | 1228 | 0.0 |
| BPIC15_2f | gnn_v3 | 22 | 4.8 % | 3.73 | 443 | 4146 | 934 | 0.0 |
| BPIC15_2f | gnn_v3_h16l2 | 22 | 3.4 % | 3.31 | 423 | 4699 | 682 | 0.0 |
| BPIC15_2f | gnn_v3_h32l3 | 22 | 4.1 % | 3.59 | 375 | 3884 | 676 | 0.0 |
| BPIC15_2f | gnn_v3_h48l4 | 22 | 5.1 % | 4.33 | 426 | 4131 | 891 | 0.0 |
| BPIC15_2f | gnn_v3_h64l6 | 22 | 7.4 % | 5.23 | 497 | 4426 | 951 | 0.0 |
| BPIC15_2f | gnn_v3_h96l4 | 22 | 8.6 % | 6.21 | 568 | 4909 | 1243 | 0.0 |
| BPIC15_4f | gnn_v3 | 22 | 5.6 % | 3.25 | 403 | 3630 | 873 | 0.0 |
| BPIC15_4f | gnn_v3_h16l2 | 22 | 4.1 % | 3.05 | 348 | 3824 | 556 | 0.0 |
| BPIC15_4f | gnn_v3_h32l3 | 22 | 4.3 % | 2.74 | 376 | 3655 | 750 | 0.0 |
| BPIC15_4f | gnn_v3_h48l4 | 22 | 5.6 % | 3.67 | 345 | 3434 | 719 | 0.0 |
| BPIC15_4f | gnn_v3_h64l6 | 22 | 8.3 % | 4.66 | 399 | 3580 | 781 | 0.0 |
| BPIC15_4f | gnn_v3_h96l4 | 22 | 9.5 % | 5.34 | 489 | 4236 | 1047 | 0.0 |
| BPIC15_5f | gnn_v3 | 22 | 4.8 % | 3.56 | 398 | 3651 | 828 | 0.0 |
| BPIC15_5f | gnn_v3_h16l2 | 22 | 3.4 % | 2.97 | 432 | 4670 | 711 | 0.0 |
| BPIC15_5f | gnn_v3_h32l3 | 22 | 3.8 % | 3.13 | 399 | 4007 | 751 | 0.0 |
| BPIC15_5f | gnn_v3_h48l4 | 22 | 5.3 % | 3.89 | 467 | 4432 | 910 | 0.0 |
| BPIC15_5f | gnn_v3_h64l6 | 22 | 7.4 % | 5.06 | 520 | 4699 | 981 | 0.0 |
| BPIC15_5f | gnn_v3_h96l4 | 22 | 8.9 % | 5.86 | 587 | 4985 | 1218 | 0.0 |
| Receipt | gnn_v3 | 22 | 11.0 % | 2.51 | 510 | 4790 | 1294 | 0.0 |
| Receipt | gnn_v3_h16l2 | 22 | 8.2 % | 1.84 | 542 | 5149 | 1382 | 0.0 |
| Receipt | gnn_v3_h32l3 | 22 | 10.1 % | 2.21 | 851 | 7343 | 2353 | 0.0 |
| Receipt | gnn_v3_h48l4 | 22 | 11.2 % | 2.29 | 597 | 5242 | 1584 | 0.0 |
| Receipt | gnn_v3_h64l6 | 22 | 15.2 % | 3.32 | 630 | 5460 | 1516 | 0.0 |
| Receipt | gnn_v3_h96l4 | 22 | 18.0 % | 4.34 | 703 | 6117 | 1923 | 0.0 |
| HospBilling | gnn_v3 | 22 | 10.1 % | 2.00 | 505 | 4495 | 1484 | 0.0 |
| HospBilling | gnn_v3_h16l2 | 22 | 8.4 % | 1.60 | 588 | 5179 | 1799 | 0.0 |
| HospBilling | gnn_v3_h32l3 | 22 | 9.2 % | 1.74 | 593 | 4941 | 1711 | 0.0 |
| HospBilling | gnn_v3_h48l4 | 22 | 10.3 % | 1.94 | 601 | 4956 | 1790 | 0.0 |
| HospBilling | gnn_v3_h64l6 | 22 | 14.0 % | 2.52 | 651 | 5232 | 1923 | 0.0 |
| HospBilling | gnn_v3_h96l4 | 22 | 16.0 % | 3.10 | 547 | 4540 | 1521 | 0.0 |
| Mean over the logs | gnn_v3 | | 7.0 % (highest 11.0 %) | | | | | |
| Mean over the logs | gnn_v3_h16l2 | | 5.3 % (highest 8.4 %) | | | | | |
| Mean over the logs | gnn_v3_h32l3 | | 6.0 % (highest 10.1 %) | | | | | |
| Mean over the logs | gnn_v3_h48l4 | | 7.2 % (highest 11.2 %) | | | | | |
| Mean over the logs | gnn_v3_h64l6 | | 10.1 % (highest 15.2 %) | | | | | |
| Mean over the logs | gnn_v3_h96l4 | | 11.7 % (highest 18.0 %) | | | | | |
