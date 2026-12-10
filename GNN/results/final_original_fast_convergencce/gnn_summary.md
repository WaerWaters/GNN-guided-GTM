# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| 2020-rfp | original_gnn | 22 | 6.2 % | 2.08 | 292 | 2001 | 1360 | 0.0 |
| 2020-rfp | ours_gnn | 22 | 33.6 % | 2.03 | 484 | 4317 | 1251 | 0.0 |
| 2020-dd | original_gnn | 22 | 6.0 % | 1.97 | 273 | 1967 | 1182 | 0.0 |
| 2020-dd | ours_gnn | 22 | 35.0 % | 1.73 | 571 | 4928 | 1476 | 0.0 |
| 2013-op | original_gnn | 22 | 6.2 % | 0.77 | 158 | 527 | 1351 | 0.0 |
| 2013-op | ours_gnn | 22 | 38.7 % | 0.61 | 482 | 1668 | 3412 | 0.0 |
| 2020-ptc | original_gnn | 22 | 3.8 % | 3.10 | 340 | 2478 | 1432 | 0.0 |
| 2020-ptc | ours_gnn | 22 | 30.6 % | 2.47 | 425 | 3978 | 882 | 0.0 |
| RTF | original_gnn | 22 | 5.6 % | 1.71 | 244 | 1640 | 1251 | 0.0 |
| RTF | ours_gnn | 22 | 37.3 % | 1.65 | 425 | 3222 | 1906 | 0.0 |
| 2020-id | original_gnn | 22 | 1.8 % | 4.58 | 318 | 2320 | 1318 | 0.0 |
| 2020-id | ours_gnn | 22 | 25.1 % | 2.74 | 384 | 3755 | 741 | 0.0 |
| 2020-pl | original_gnn | 22 | 1.2 % | 7.16 | 243 | 1762 | 1022 | 0.0 |
| 2020-pl | ours_gnn | 22 | 12.5 % | 2.87 | 381 | 3495 | 895 | 0.0 |
| 2013-i | original_gnn | 22 | 0.5 % | 1.15 | 146 | 404 | 1320 | 0.0 |
| 2013-i | ours_gnn | 22 | 34.4 % | 0.85 | 374 | 1648 | 2515 | 0.0 |
| 2019 | original_gnn | 22 | 2.0 % | 5.93 | 354 | 2680 | 1370 | 0.0 |
| 2019 | ours_gnn | 22 | 18.8 % | 2.75 | 388 | 3707 | 837 | 0.0 |
| 2017 | original_gnn | 22 | 1.3 % | 3.16 | 299 | 2029 | 1430 | 0.0 |
| 2017 | ours_gnn | 22 | 23.5 % | 2.23 | 652 | 5905 | 1751 | 0.0 |
| Mean over the logs | original_gnn | | 3.5 % (highest 6.2 %) | | | | | |
| Mean over the logs | ours_gnn | | 28.9 % (highest 38.7 %) | | | | | |
