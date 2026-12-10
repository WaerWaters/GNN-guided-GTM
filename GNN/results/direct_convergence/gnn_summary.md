# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v3 | 22 | 5.3 % | 3.58 | 870 | 8018 | 2185 | 0.0 |
| BPIC15_1f | gnn_v3_direct | 22 | 6.6 % | 3.58 | 1081 | 9745 | 2906 | 0.0 |
| BPIC15_2f | gnn_v3 | 22 | 5.2 % | 3.84 | 800 | 7304 | 1843 | 0.0 |
| BPIC15_2f | gnn_v3_direct | 22 | 6.2 % | 3.56 | 1024 | 9249 | 2446 | 0.0 |
| BPIC15_4f | gnn_v3 | 22 | 5.6 % | 3.19 | 1033 | 8886 | 2950 | 0.0 |
| BPIC15_4f | gnn_v3_direct | 22 | 6.8 % | 3.10 | 1299 | 11060 | 3917 | 0.0 |
| BPIC15_5f | gnn_v3 | 22 | 5.1 % | 3.36 | 891 | 7864 | 2114 | 0.0 |
| BPIC15_5f | gnn_v3_direct | 22 | 6.3 % | 3.36 | 1112 | 9802 | 2708 | 0.0 |
| Receipt | gnn_v3 | 22 | 10.9 % | 2.50 | 2546 | 21361 | 10433 | 0.0 |
| Receipt | gnn_v3_direct | 22 | 15.6 % | 2.45 | 3726 | 30514 | 16778 | 0.0 |
| HospBilling | gnn_v3 | 22 | 13.0 % | 2.17 | 3516 | 25573 | 19720 | 0.0 |
| HospBilling | gnn_v3_direct | 22 | 19.9 % | 2.20 | 5354 | 37041 | 32793 | 0.0 |
| Mean over the logs | gnn_v3 | | 7.5 % (highest 13.0 %) | | | | | |
| Mean over the logs | gnn_v3_direct | | 10.2 % (highest 19.9 %) | | | | | |
