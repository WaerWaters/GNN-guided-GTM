# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| 2020-rfp | original_gnn | 22 | 1.6 % | 1.45 | 669 | 603 | 7248 | 0.0 |
| 2020-rfp | ours_gnn | 22 | 6.2 % | 3.13 | 1194 | 6447 | 10471 | 0.0 |
| 2020-dd | original_gnn | 22 | 1.9 % | 1.68 | 672 | 899 | 7006 | 0.0 |
| 2020-dd | ours_gnn | 22 | 6.2 % | 2.99 | 1295 | 5871 | 11593 | 0.0 |
| 2013-op | original_gnn | 22 | 1.5 % | 0.45 | 1960 | 428 | 23084 | 0.0 |
| 2013-op | ours_gnn | 22 | 2.3 % | 0.21 | 7261 | 276 | 66108 | 0.0 |
| 2020-ptc | original_gnn | 22 | 1.7 % | 3.34 | 306 | 698 | 2767 | 0.0 |
| 2020-ptc | ours_gnn | 22 | 5.3 % | 4.27 | 758 | 4400 | 5621 | 0.0 |
| RTF | original_gnn | 22 | 1.9 % | 1.53 | 729 | 1003 | 7693 | 0.0 |
| RTF | ours_gnn | 22 | 8.6 % | 2.42 | 2269 | 8355 | 23490 | 0.0 |
| 2020-id | original_gnn | 22 | 2.1 % | 16.82 | 75 | 427 | 359 | 0.0 |
| 2020-id | ours_gnn | 22 | 4.3 % | 4.71 | 555 | 3447 | 3434 | 0.0 |
| 2020-pl | original_gnn | 22 | 1.7 % | 59.64 | 17 | 142 | 27 | 0.0 |
| 2020-pl | ours_gnn | 22 | 4.0 % | 7.82 | 311 | 2112 | 1334 | 0.0 |
| 2013-i | original_gnn | 22 | 0.2 % | 1.25 | 77 | 68 | 842 | 0.0 |
| 2013-i | ours_gnn | 22 | 2.5 % | 0.31 | 5095 | 665 | 47993 | 0.0 |
| 2019 | original_gnn | 22 | 3.1 % | 25.42 | 74 | 484 | 274 | 0.0 |
| 2019 | ours_gnn | 22 | 4.8 % | 6.49 | 455 | 3201 | 2510 | 0.0 |
| 2017 | original_gnn | 22 | 1.0 % | 6.76 | 91 | 360 | 628 | 0.0 |
| 2017 | ours_gnn | 22 | 2.1 % | 4.86 | 256 | 1560 | 1321 | 0.0 |
| Mean over the logs | original_gnn | | 1.7 % (highest 3.1 %) | | | | | |
| Mean over the logs | ours_gnn | | 4.6 % (highest 8.6 %) | | | | | |
