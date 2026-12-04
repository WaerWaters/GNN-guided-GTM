# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| 2020-rfp | gnn_v1 | 22 | 6.9 % | 3.39 | 171 | 1058 | 915 | 0.0 |
| 2020-rfp | gnn_v1_fast | 22 | 2.4 % | 0.96 | 170 | 1037 | 968 | 0.0 |
| 2020-dd | gnn_v1 | 22 | 7.3 % | 3.09 | 192 | 1084 | 1107 | 0.0 |
| 2020-dd | gnn_v1_fast | 22 | 2.7 % | 0.90 | 199 | 1151 | 1142 | 0.0 |
| 2013-op | gnn_v1 | 22 | 5.2 % | 0.24 | 497 | 86 | 2922 | 0.0 |
| 2013-op | gnn_v1_fast | 22 | 3.0 % | 0.11 | 499 | 88 | 2936 | 0.0 |
| 2020-ptc | gnn_v1 | 22 | 6.4 % | 4.88 | 185 | 1292 | 837 | 0.0 |
| 2020-ptc | gnn_v1_fast | 22 | 2.2 % | 1.44 | 164 | 1146 | 693 | 0.0 |
| RTF | gnn_v1 | 22 | 8.0 % | 2.62 | 185 | 1044 | 1228 | 0.0 |
| RTF | gnn_v1_fast | 22 | 3.8 % | 0.75 | 181 | 978 | 1296 | 0.0 |
| 2020-id | gnn_v1 | 22 | 4.5 % | 5.05 | 207 | 1366 | 799 | 0.0 |
| 2020-id | gnn_v1_fast | 22 | 1.5 % | 1.41 | 208 | 1427 | 792 | 0.0 |
| 2020-pl | gnn_v1 | 22 | 3.6 % | 6.97 | 236 | 1536 | 808 | 0.0 |
| 2020-pl | gnn_v1_fast | 22 | 1.4 % | 2.29 | 248 | 1686 | 861 | 0.0 |
| 2013-i | gnn_v1 | 22 | 5.8 % | 0.69 | 239 | 234 | 1934 | 0.0 |
| 2013-i | gnn_v1_fast | 22 | 2.9 % | 0.28 | 237 | 234 | 1915 | 0.0 |
| 2019 | gnn_v1 | 22 | 4.3 % | 6.86 | 227 | 1564 | 877 | 0.0 |
| 2019 | gnn_v1_fast | 22 | 1.4 % | 1.68 | 223 | 1520 | 869 | 0.0 |
| 2017 | gnn_v1 | 22 | 2.0 % | 4.88 | 221 | 1350 | 1153 | 0.0 |
| 2017 | gnn_v1_fast | 22 | 0.7 % | 1.38 | 252 | 1430 | 1427 | 0.0 |
| Mean over the logs | gnn_v1 | | 5.4 % (highest 8.0 %) | | | | | |
| Mean over the logs | gnn_v1_fast | | 2.2 % (highest 3.8 %) | | | | | |
