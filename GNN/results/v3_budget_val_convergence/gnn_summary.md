# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v3 | 22 | 5.1 % | 3.10 | 968 | 8563 | 2692 | 0.0 |
| BPIC15_1f | gnn_v3_reserve | 22 | 5.6 % | 3.36 | 985 | 8894 | 2613 | 0.0 |
| BPIC15_2f | gnn_v3 | 22 | 5.2 % | 3.41 | 897 | 7944 | 2258 | 0.0 |
| BPIC15_2f | gnn_v3_reserve | 22 | 5.1 % | 3.50 | 874 | 8083 | 2114 | 0.0 |
| BPIC15_4f | gnn_v3 | 22 | 5.7 % | 2.91 | 1155 | 10129 | 3200 | 0.0 |
| BPIC15_4f | gnn_v3_reserve | 22 | 5.6 % | 2.87 | 1159 | 10054 | 3202 | 0.0 |
| BPIC15_5f | gnn_v3 | 22 | 5.2 % | 3.19 | 957 | 8674 | 2285 | 0.0 |
| BPIC15_5f | gnn_v3_reserve | 22 | 5.0 % | 3.18 | 947 | 8584 | 2250 | 0.0 |
| Receipt | gnn_v3 | 22 | 10.7 % | 2.31 | 2716 | 22314 | 11608 | 0.0 |
| Receipt | gnn_v3_reserve | 22 | 10.6 % | 2.30 | 2789 | 22999 | 11575 | 0.0 |
| HospBilling | gnn_v3 | 22 | 12.0 % | 1.84 | 3841 | 27788 | 21971 | 0.0 |
| HospBilling | gnn_v3_reserve | 22 | 12.4 % | 1.97 | 3728 | 27354 | 21484 | 0.0 |
| Mean over the logs | gnn_v3 | | 7.3 % (highest 12.0 %) | | | | | |
| Mean over the logs | gnn_v3_reserve | | 7.4 % (highest 12.4 %) | | | | | |
