# The GNN chooser's time

Means over the seeds. Share = the GNN's seconds (scoring, sampling, model loading and the log's context) / the run's seconds.

| Log | Version | Runs | Share of the run | ms per call | Calls | Trees scored | From the cache | Fallbacks |
|---|---|---|---|---|---|---|---|---|
| 2020-rfp | control_type | 22 | 2.4 % | 1.27 | 1135 | 5944 | 9764 | 0.0 |
| 2020-rfp | control_uniform | 22 | 2.1 % | 1.03 | 1202 | 5966 | 10482 | 0.0 |
| 2020-rfp | gnn_tree_t01 | 22 | 6.1 % | 3.20 | 1161 | 6016 | 10105 | 0.0 |
| 2020-dd | control_type | 22 | 2.6 % | 1.16 | 1333 | 5955 | 11954 | 0.0 |
| 2020-dd | control_uniform | 22 | 2.2 % | 0.95 | 1369 | 6058 | 12384 | 0.0 |
| 2020-dd | gnn_tree_t01 | 22 | 6.5 % | 3.09 | 1267 | 6334 | 11131 | 0.0 |
| 2013-op | control_type | 22 | 2.1 % | 0.21 | 6835 | 352 | 64024 | 0.0 |
| 2013-op | control_uniform | 22 | 2.0 % | 0.20 | 7036 | 496 | 64735 | 0.0 |
| 2013-op | gnn_tree_t01 | 22 | 2.3 % | 0.21 | 7196 | 301 | 65275 | 0.0 |
| 2020-ptc | control_type | 22 | 1.9 % | 1.73 | 683 | 4160 | 4597 | 0.0 |
| 2020-ptc | control_uniform | 22 | 1.5 % | 1.33 | 706 | 3759 | 5298 | 0.0 |
| 2020-ptc | gnn_tree_t01 | 22 | 5.6 % | 4.62 | 737 | 4369 | 5487 | 0.0 |
| RTF | control_type | 22 | 3.9 % | 1.14 | 2211 | 9501 | 23198 | 0.0 |
| RTF | control_uniform | 22 | 3.0 % | 0.87 | 2168 | 9028 | 23139 | 0.0 |
| RTF | gnn_tree_t01 | 22 | 8.7 % | 2.71 | 2066 | 8194 | 21271 | 0.0 |
| 2020-id | control_type | 22 | 1.5 % | 1.90 | 472 | 3030 | 2440 | 0.0 |
| 2020-id | control_uniform | 22 | 1.2 % | 1.45 | 500 | 3006 | 2715 | 0.0 |
| 2020-id | gnn_tree_t01 | 22 | 4.3 % | 4.98 | 531 | 3092 | 3352 | 0.0 |
| 2020-pl | control_type | 22 | 1.0 % | 2.61 | 242 | 1580 | 671 | 0.0 |
| 2020-pl | control_uniform | 22 | 1.0 % | 2.36 | 261 | 1749 | 784 | 0.0 |
| 2020-pl | gnn_tree_t01 | 22 | 3.9 % | 7.71 | 303 | 2024 | 1204 | 0.0 |
| 2013-i | control_type | 22 | 1.9 % | 0.25 | 4723 | 718 | 45416 | 0.0 |
| 2013-i | control_uniform | 22 | 1.8 % | 0.23 | 4860 | 665 | 46301 | 0.0 |
| 2013-i | gnn_tree_t01 | 22 | 2.6 % | 0.33 | 5033 | 645 | 47165 | 0.0 |
| 2019 | control_type | 22 | 1.4 % | 2.11 | 423 | 2795 | 1956 | 0.0 |
| 2019 | control_uniform | 22 | 1.2 % | 1.69 | 441 | 2824 | 2290 | 0.0 |
| 2019 | gnn_tree_t01 | 22 | 5.0 % | 6.89 | 444 | 3029 | 2481 | 0.0 |
| 2017 | control_type | 22 | 0.6 % | 1.59 | 246 | 1463 | 1270 | 0.0 |
| 2017 | control_uniform | 22 | 0.5 % | 1.14 | 246 | 1334 | 1218 | 0.0 |
| 2017 | gnn_tree_t01 | 22 | 2.1 % | 5.08 | 252 | 1535 | 1352 | 0.0 |
| Mean over the logs | control_type | | 1.9 % (highest 3.9 %) | | | | | |
| Mean over the logs | control_uniform | | 1.6 % (highest 3.0 %) | | | | | |
| Mean over the logs | gnn_tree_t01 | | 4.7 % (highest 8.7 %) | | | | | |
