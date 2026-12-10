# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v3 | 22 | 5.5 % | 3.44 | 940 | 8676 | 2445 | 0.0 |
| BPIC15_1f | gnn_v3_h16l2 | 22 | 3.7 % | 2.55 | 863 | 8620 | 2072 | 0.0 |
| BPIC15_1f | gnn_v3_h32l3 | 22 | 4.3 % | 2.64 | 961 | 8998 | 2236 | 0.0 |
| BPIC15_1f | gnn_v3_h48l4 | 22 | 5.7 % | 3.63 | 926 | 8574 | 2340 | 0.0 |
| BPIC15_1f | gnn_v3_h64l6 | 22 | 8.2 % | 4.69 | 1032 | 8773 | 2601 | 0.0 |
| BPIC15_1f | gnn_v3_h96l4 | 22 | 9.7 % | 5.33 | 1073 | 9009 | 2573 | 0.0 |
| BPIC15_2f | gnn_v3 | 22 | 5.1 % | 3.33 | 892 | 7907 | 2182 | 0.0 |
| BPIC15_2f | gnn_v3_h16l2 | 22 | 3.6 % | 2.97 | 712 | 7684 | 1331 | 0.0 |
| BPIC15_2f | gnn_v3_h32l3 | 22 | 4.2 % | 3.09 | 801 | 7868 | 1889 | 0.0 |
| BPIC15_2f | gnn_v3_h48l4 | 22 | 5.4 % | 3.79 | 844 | 7828 | 2035 | 0.0 |
| BPIC15_2f | gnn_v3_h64l6 | 22 | 7.9 % | 4.99 | 932 | 8257 | 1951 | 0.0 |
| BPIC15_2f | gnn_v3_h96l4 | 22 | 9.1 % | 5.96 | 904 | 7718 | 2180 | 0.0 |
| BPIC15_4f | gnn_v3 | 22 | 5.7 % | 2.99 | 1129 | 9757 | 3186 | 0.0 |
| BPIC15_4f | gnn_v3_h16l2 | 22 | 4.1 % | 2.55 | 950 | 9816 | 2214 | 0.0 |
| BPIC15_4f | gnn_v3_h32l3 | 22 | 5.0 % | 2.67 | 1093 | 9883 | 2939 | 0.0 |
| BPIC15_4f | gnn_v3_h48l4 | 22 | 6.1 % | 3.27 | 1093 | 9836 | 2983 | 0.0 |
| BPIC15_4f | gnn_v3_h64l6 | 22 | 8.5 % | 4.21 | 1188 | 10289 | 2967 | 0.0 |
| BPIC15_4f | gnn_v3_h96l4 | 22 | 10.0 % | 5.06 | 1167 | 9813 | 3006 | 0.0 |
| BPIC15_5f | gnn_v3 | 22 | 5.2 % | 3.27 | 938 | 8490 | 2213 | 0.0 |
| BPIC15_5f | gnn_v3_h16l2 | 22 | 3.7 % | 2.83 | 765 | 8282 | 1470 | 0.0 |
| BPIC15_5f | gnn_v3_h32l3 | 22 | 4.1 % | 2.88 | 840 | 8342 | 1877 | 0.0 |
| BPIC15_5f | gnn_v3_h48l4 | 22 | 5.5 % | 3.61 | 891 | 8535 | 1970 | 0.0 |
| BPIC15_5f | gnn_v3_h64l6 | 22 | 7.9 % | 4.69 | 992 | 8790 | 2163 | 0.0 |
| BPIC15_5f | gnn_v3_h96l4 | 22 | 9.2 % | 5.28 | 1023 | 8507 | 2393 | 0.0 |
| Receipt | gnn_v3 | 22 | 10.5 % | 2.29 | 2698 | 22652 | 11507 | 0.0 |
| Receipt | gnn_v3_h16l2 | 22 | 8.1 % | 1.81 | 2631 | 22833 | 10928 | 0.0 |
| Receipt | gnn_v3_h32l3 | 22 | 9.1 % | 1.98 | 2781 | 22184 | 11206 | 0.0 |
| Receipt | gnn_v3_h48l4 | 22 | 11.4 % | 2.67 | 2669 | 21528 | 11303 | 0.0 |
| Receipt | gnn_v3_h64l6 | 22 | 16.0 % | 4.26 | 2600 | 21023 | 9738 | 0.0 |
| Receipt | gnn_v3_h96l4 | 22 | 17.3 % | 4.02 | 2672 | 21581 | 10767 | 0.0 |
| HospBilling | gnn_v3 | 22 | 12.6 % | 2.02 | 3666 | 27544 | 19991 | 0.0 |
| HospBilling | gnn_v3_h16l2 | 22 | 9.9 % | 1.98 | 3440 | 25978 | 19042 | 0.0 |
| HospBilling | gnn_v3_h32l3 | 22 | 10.5 % | 1.96 | 3645 | 26417 | 18682 | 0.0 |
| HospBilling | gnn_v3_h48l4 | 22 | 12.9 % | 2.15 | 3636 | 26589 | 20214 | 0.0 |
| HospBilling | gnn_v3_h64l6 | 22 | 17.1 % | 3.25 | 3591 | 26664 | 17581 | 0.0 |
| HospBilling | gnn_v3_h96l4 | 22 | 18.5 % | 3.04 | 3601 | 25763 | 19307 | 0.0 |
| Mean over the logs | gnn_v3 | | 7.4 % (highest 12.6 %) | | | | | |
| Mean over the logs | gnn_v3_h16l2 | | 5.5 % (highest 9.9 %) | | | | | |
| Mean over the logs | gnn_v3_h32l3 | | 6.2 % (highest 10.5 %) | | | | | |
| Mean over the logs | gnn_v3_h48l4 | | 7.8 % (highest 12.9 %) | | | | | |
| Mean over the logs | gnn_v3_h64l6 | | 10.9 % (highest 17.1 %) | | | | | |
| Mean over the logs | gnn_v3_h96l4 | | 12.3 % (highest 18.5 %) | | | | | |
