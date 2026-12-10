# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| 2020-rfp | original_gnn | 22 | 6.1 % | 2.11 | 291 | 1995 | 1352 | 0.0 |
| 2020-rfp | ours_gnn | 22 | 33.7 % | 2.03 | 521 | 4646 | 1295 | 0.0 |
| 2020-dd | original_gnn | 22 | 6.0 % | 2.02 | 290 | 2073 | 1285 | 0.0 |
| 2020-dd | ours_gnn | 22 | 34.8 % | 1.92 | 500 | 4347 | 1353 | 0.0 |
| 2013-op | original_gnn | 22 | 6.4 % | 0.82 | 156 | 479 | 1357 | 0.0 |
| 2013-op | ours_gnn | 22 | 39.9 % | 0.60 | 470 | 1429 | 3361 | 0.0 |
| 2020-ptc | original_gnn | 22 | 3.8 % | 3.16 | 358 | 2570 | 1549 | 0.0 |
| 2020-ptc | ours_gnn | 22 | 30.2 % | 2.40 | 439 | 4067 | 921 | 0.0 |
| RTF | original_gnn | 22 | 5.3 % | 1.70 | 261 | 1682 | 1402 | 0.0 |
| RTF | ours_gnn | 22 | 27.9 % | 1.59 | 427 | 3295 | 1924 | 0.0 |
| 2020-id | original_gnn | 22 | 1.7 % | 4.61 | 300 | 2162 | 1293 | 0.0 |
| 2020-id | ours_gnn | 22 | 26.6 % | 2.87 | 445 | 4310 | 903 | 0.0 |
| 2020-pl | original_gnn | 22 | 1.2 % | 7.42 | 239 | 1751 | 971 | 0.0 |
| 2020-pl | ours_gnn | 22 | 11.9 % | 2.85 | 380 | 3469 | 888 | 0.0 |
| 2013-i | original_gnn | 22 | 0.5 % | 1.18 | 142 | 387 | 1291 | 0.0 |
| 2013-i | ours_gnn | 22 | 32.8 % | 0.83 | 358 | 1494 | 2414 | 0.0 |
| 2019 | original_gnn | 22 | 2.0 % | 5.68 | 355 | 2732 | 1337 | 0.0 |
| 2019 | ours_gnn | 22 | 12.1 % | 2.79 | 373 | 3608 | 733 | 0.0 |
| 2017 | original_gnn | 22 | 1.4 % | 3.45 | 308 | 2119 | 1433 | 0.0 |
| 2017 | ours_gnn | 22 | 14.8 % | 2.03 | 557 | 4932 | 1469 | 0.0 |
| Mean over the logs | original_gnn | | 3.4 % (highest 6.4 %) | | | | | |
| Mean over the logs | ours_gnn | | 26.5 % (highest 39.9 %) | | | | | |
