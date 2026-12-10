# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| 2020-rfp | original_gnn | 22 | 4.4 % | 1.41 | 1860 | 6188 | 15801 | 0.0 |
| 2020-rfp | ours_gnn | 22 | 17.9 % | 1.87 | 5628 | 40904 | 29811 | 0.0 |
| 2020-dd | original_gnn | 22 | 4.4 % | 1.46 | 1834 | 6869 | 14856 | 0.0 |
| 2020-dd | ours_gnn | 22 | 18.9 % | 2.18 | 5647 | 39728 | 32761 | 0.0 |
| 2013-op | original_gnn | 22 | 4.2 % | 0.54 | 4622 | 3378 | 52036 | 0.0 |
| 2013-op | ours_gnn | 22 | 16.7 % | 0.61 | 17033 | 26801 | 176046 | 0.0 |
| 2020-ptc | original_gnn | 22 | 3.5 % | 2.73 | 758 | 4566 | 4258 | 0.0 |
| 2020-ptc | ours_gnn | 22 | 12.4 % | 2.65 | 2940 | 25489 | 10618 | 0.0 |
| RTF | original_gnn | 22 | 4.6 % | 1.45 | 1901 | 8579 | 14168 | 0.0 |
| RTF | ours_gnn | 22 | 25.9 % | 1.67 | 9618 | 49670 | 81113 | 0.0 |
| 2020-id | original_gnn | 22 | 1.8 % | 4.75 | 225 | 1714 | 873 | 0.0 |
| 2020-id | ours_gnn | 22 | 9.3 % | 2.75 | 2010 | 18156 | 6854 | 0.0 |
| 2020-pl | original_gnn | 22 | 1.1 % | 7.84 | 82 | 662 | 263 | 0.0 |
| 2020-pl | ours_gnn | 22 | 6.8 % | 2.62 | 1516 | 12792 | 5492 | 0.0 |
| 2013-i | original_gnn | 22 | 0.5 % | 1.14 | 226 | 494 | 2177 | 0.0 |
| 2013-i | ours_gnn | 22 | 12.2 % | 0.64 | 12797 | 14816 | 133110 | 0.0 |
| 2019 | original_gnn | 22 | 2.3 % | 7.26 | 188 | 1550 | 566 | 0.0 |
| 2019 | ours_gnn | 22 | 9.1 % | 2.64 | 2041 | 17444 | 7661 | 0.0 |
| 2017 | original_gnn | 22 | 1.3 % | 3.18 | 240 | 1685 | 1059 | 0.0 |
| 2017 | ours_gnn | 22 | 3.2 % | 2.20 | 844 | 7509 | 2492 | 0.0 |
| Mean over the logs | original_gnn | | 2.8 % (highest 4.6 %) | | | | | |
| Mean over the logs | ours_gnn | | 13.2 % (highest 25.9 %) | | | | | |
