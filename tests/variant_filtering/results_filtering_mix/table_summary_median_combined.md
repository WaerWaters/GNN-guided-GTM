| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective Fitness | Time (s) | Consistency (F1 ≥ 0.85) |
|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | Baseline GTM | 11 | 0.99 | 0.98 | 1.00 | 0.88 | 0.63 | 0.94 | 11.4 | 100 % |
|  | Mix | 11 | 0.99 | 0.98 | 1.00 | 0.88 | 0.62 | 0.94 | 9.2 | 100 % |
| 2020-dd | Baseline GTM | 11 | 0.99 | 0.98 | 1.00 | 0.89 | 0.68 | 0.94 | 9.6 | 100 % |
|  | Mix | 11 | 0.99 | 0.98 | 1.00 | 0.89 | 0.63 | 0.94 | 4.9 | 100 % |
| 2013-op | Baseline GTM | 11 | 0.98 | 0.98 | 0.99 | 0.96 | 0.82 | 0.96 | 1.6 | 100 % |
|  | Mix | 11 | 0.98 | 0.98 | 0.99 | 0.96 | 0.82 | 0.96 | 1.0 | 100 % |
| 2020-ptc | Baseline GTM | 11 | 0.99 | 0.99 | 1.00 | 0.92 | 0.54 | 0.93 | 26.0 | 100 % |
|  | Mix | 11 | 0.99 | 0.99 | 1.00 | 0.92 | 0.59 | 0.93 | 20.9 | 100 % |
| RTF | Baseline GTM | 11 | 0.95 | 0.92 | 1.00 | 0.99 | 0.83 | 0.92 | 6.2 | 100 % |
|  | Mix | 11 | 0.97 | 0.93 | 1.00 | 0.99 | 0.85 | 0.93 | 2.0 | 100 % |
| 2020-id | Baseline GTM | 20 | 0.96 | 0.97 | 0.97 | 0.92 | 0.64 | 0.89 | 60.0 | 85 % |
|  | Mix | 20 | 0.94 | 0.98 | 0.90 | 0.93 | 0.60 | 0.90 | 60.0 | 70 % |
| 2020-pl | Baseline GTM | 11 | 0.95 | 0.91 | 0.99 | 0.88 | 0.60 | 0.83 | 60.1 | 73 % |
|  | Mix | 11 | 0.93 | 0.91 | 0.99 | 0.88 | 0.61 | 0.82 | 60.1 | 64 % |
| 2013-i | Baseline GTM | 11 | 0.96 | 0.94 | 0.99 | 0.95 | 0.82 | 0.94 | 35.5 | 100 % |
|  | Mix | 11 | 0.96 | 0.94 | 0.99 | 0.95 | 0.82 | 0.94 | 34.3 | 100 % |
| 2019 | Baseline GTM | 11 | 0.96 | 0.97 | 1.00 | 0.92 | 0.60 | 0.87 | 60.0 | 64 % |
|  | Mix | 11 | 0.98 | 0.98 | 1.00 | 0.93 | 0.56 | 0.91 | 60.0 | 82 % |
| 2017 | Baseline GTM | 11 | 0.89 | 0.99 | 0.80 | 0.99 | 0.64 | 0.87 | 60.0 | 100 % |
|  | Mix | 11 | 0.89 | 0.99 | 0.80 | 0.99 | 0.64 | 0.87 | 60.0 | 100 % |
| Average over all event logs | Baseline GTM |  | 0.96 | 0.96 | 0.97 | 0.93 | 0.68 | 0.91 | 33.0 | 92 % |
|  | Mix |  | 0.96 | 0.97 | 0.97 | 0.93 | 0.67 | 0.91 | 31.3 | 92 % |

Each cell is the MEDIAN over the runs of that log and version. Seeds 0-10 of the second variant-filtering test; for 2020-id the runs of the first test are added (runs from the first test: 2020-id: Baseline GTM 9, Mix 9; its 'coverage' version keeps the same variants as Mix there). Consistency = share of runs with F1 >= 0.85 on the full log. Average over all event logs: mean of the per-log values.
