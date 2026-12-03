# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| 2020-rfp | original_gnn | 22 | 3.4 % | 3.00 | 128 | 396 | 1008 | 0.0 |
| 2020-rfp | ours_gnn | 22 | 6.9 % | 3.39 | 171 | 1058 | 915 | 0.0 |
| 2020-dd | original_gnn | 22 | 3.4 % | 2.84 | 124 | 440 | 944 | 0.0 |
| 2020-dd | ours_gnn | 22 | 7.3 % | 3.09 | 192 | 1084 | 1107 | 0.0 |
| 2013-op | original_gnn | 22 | 4.0 % | 1.16 | 60 | 107 | 594 | 0.0 |
| 2013-op | ours_gnn | 22 | 5.2 % | 0.24 | 497 | 86 | 2922 | 0.0 |
| 2020-ptc | original_gnn | 22 | 2.5 % | 4.44 | 146 | 558 | 1023 | 0.0 |
| 2020-ptc | ours_gnn | 22 | 6.4 % | 4.88 | 185 | 1292 | 837 | 0.0 |
| RTF | original_gnn | 22 | 2.7 % | 2.18 | 92 | 265 | 799 | 0.0 |
| RTF | ours_gnn | 22 | 8.0 % | 2.62 | 185 | 1044 | 1228 | 0.0 |
| 2020-id | original_gnn | 22 | 2.0 % | 14.76 | 83 | 451 | 429 | 0.0 |
| 2020-id | ours_gnn | 22 | 4.5 % | 5.05 | 207 | 1366 | 799 | 0.0 |
| 2020-pl | original_gnn | 22 | 1.8 % | 55.51 | 20 | 166 | 29 | 0.0 |
| 2020-pl | ours_gnn | 22 | 3.6 % | 6.97 | 236 | 1536 | 808 | 0.0 |
| 2013-i | original_gnn | 22 | 0.2 % | 1.32 | 57 | 63 | 600 | 0.0 |
| 2013-i | ours_gnn | 22 | 5.8 % | 0.69 | 239 | 234 | 1934 | 0.0 |
| 2019 | original_gnn | 22 | 3.3 % | 26.62 | 74 | 492 | 273 | 0.0 |
| 2019 | ours_gnn | 22 | 4.3 % | 6.86 | 227 | 1564 | 877 | 0.0 |
| 2017 | original_gnn | 22 | 1.0 % | 6.50 | 91 | 359 | 632 | 0.0 |
| 2017 | ours_gnn | 22 | 2.0 % | 4.88 | 221 | 1350 | 1153 | 0.0 |
| Mean over the logs | original_gnn | | 2.4 % (highest 4.0 %) | | | | | |
| Mean over the logs | ours_gnn | | 5.4 % (highest 8.0 %) | | | | | |
