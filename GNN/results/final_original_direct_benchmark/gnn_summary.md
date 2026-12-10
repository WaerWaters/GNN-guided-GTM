# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| 2020-rfp | original_gnn | 22 | 5.9 % | 1.94 | 279 | 1925 | 1273 | 0.0 |
| 2020-rfp | ours_gnn | 22 | 18.2 % | 1.93 | 584 | 5060 | 1563 | 0.0 |
| 2020-dd | original_gnn | 22 | 6.0 % | 1.92 | 279 | 2014 | 1203 | 0.0 |
| 2020-dd | ours_gnn | 22 | 18.4 % | 1.81 | 544 | 4713 | 1501 | 0.0 |
| 2013-op | original_gnn | 22 | 6.0 % | 0.73 | 169 | 525 | 1470 | 0.0 |
| 2013-op | ours_gnn | 22 | 21.3 % | 0.61 | 480 | 1608 | 3352 | 0.0 |
| 2020-ptc | original_gnn | 22 | 3.7 % | 2.98 | 333 | 2381 | 1446 | 0.0 |
| 2020-ptc | ours_gnn | 22 | 12.9 % | 2.55 | 376 | 3507 | 680 | 0.0 |
| RTF | original_gnn | 22 | 5.4 % | 1.67 | 264 | 1780 | 1341 | 0.0 |
| RTF | ours_gnn | 22 | 18.3 % | 1.60 | 423 | 3077 | 2006 | 0.0 |
| 2020-id | original_gnn | 22 | 1.7 % | 4.54 | 221 | 1647 | 874 | 0.0 |
| 2020-id | ours_gnn | 22 | 8.8 % | 2.75 | 387 | 3728 | 755 | 0.0 |
| 2020-pl | original_gnn | 22 | 1.1 % | 8.17 | 80 | 645 | 245 | 0.0 |
| 2020-pl | ours_gnn | 22 | 5.1 % | 2.84 | 363 | 3309 | 808 | 0.0 |
| 2013-i | original_gnn | 22 | 0.5 % | 1.13 | 144 | 401 | 1304 | 0.0 |
| 2013-i | ours_gnn | 22 | 15.0 % | 0.81 | 368 | 1584 | 2467 | 0.0 |
| 2019 | original_gnn | 22 | 2.0 % | 5.98 | 196 | 1580 | 633 | 0.0 |
| 2019 | ours_gnn | 22 | 6.4 % | 2.60 | 355 | 3464 | 720 | 0.0 |
| 2017 | original_gnn | 22 | 1.3 % | 3.11 | 230 | 1632 | 1007 | 0.0 |
| 2017 | ours_gnn | 22 | 3.5 % | 2.37 | 630 | 5672 | 1711 | 0.0 |
| Mean over the logs | original_gnn | | 3.4 % (highest 6.0 %) | | | | | |
| Mean over the logs | ours_gnn | | 12.8 % (highest 21.3 %) | | | | | |
