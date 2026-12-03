# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| 2020-rfp | gnn_bo | 22 | 8.1 % | 2.28 | 142 | 421 | 504 | 0.0 |
| 2020-rfp | gnn_old | 22 | 7.2 % | 3.77 | 169 | 1078 | 934 | 0.0 |
| 2020-dd | gnn_bo | 22 | 8.4 % | 2.04 | 170 | 483 | 636 | 0.0 |
| 2020-dd | gnn_old | 22 | 7.7 % | 3.41 | 186 | 1082 | 1054 | 0.0 |
| 2013-op | gnn_bo | 22 | 12.0 % | 0.46 | 168 | 89 | 766 | 0.0 |
| 2013-op | gnn_old | 22 | 5.7 % | 0.27 | 492 | 87 | 2875 | 0.0 |
| 2020-ptc | gnn_bo | 22 | 6.9 % | 2.83 | 147 | 455 | 498 | 0.0 |
| 2020-ptc | gnn_old | 22 | 6.6 % | 5.14 | 175 | 1179 | 772 | 0.0 |
| RTF | gnn_bo | 22 | 6.9 % | 1.66 | 181 | 456 | 787 | 0.0 |
| RTF | gnn_old | 22 | 8.0 % | 2.81 | 189 | 958 | 1375 | 0.0 |
| 2020-id | gnn_bo | 22 | 5.2 % | 3.29 | 199 | 636 | 592 | 0.0 |
| 2020-id | gnn_old | 22 | 4.5 % | 5.16 | 204 | 1310 | 820 | 0.0 |
| 2020-pl | gnn_bo | 22 | 4.0 % | 4.55 | 247 | 781 | 684 | 0.0 |
| 2020-pl | gnn_old | 22 | 3.8 % | 7.41 | 246 | 1621 | 892 | 0.0 |
| 2013-i | gnn_bo | 22 | 8.5 % | 0.69 | 184 | 158 | 798 | 0.0 |
| 2013-i | gnn_old | 22 | 6.3 % | 0.80 | 239 | 234 | 1924 | 0.0 |
| 2019 | gnn_bo | 22 | 5.0 % | 5.21 | 213 | 705 | 628 | 0.0 |
| 2019 | gnn_old | 22 | 4.0 % | 7.29 | 207 | 1414 | 790 | 0.0 |
| 2017 | gnn_bo | 22 | 1.3 % | 3.77 | 199 | 571 | 724 | 0.0 |
| 2017 | gnn_old | 22 | 1.9 % | 5.16 | 228 | 1350 | 1115 | 0.0 |
| Mean over the logs | gnn_bo | | 6.6 % (highest 12.0 %) | | | | | |
| Mean over the logs | gnn_old | | 5.6 % (highest 8.0 %) | | | | | |
