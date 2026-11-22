| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective Fitness | Time (s) | Consistency (F1 ≥ 0.85) |
|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | Baseline GTM | 11 | 0.99 | 0.98 | 1.00 | 0.88 | 0.63 | 0.93 | 12.5 | 100 % |
|  | Mix | 11 | 0.99 | 0.98 | 1.00 | 0.88 | 0.63 | 0.94 | 8.6 | 100 % |
| 2020-dd | Baseline GTM | 11 | 0.99 | 0.98 | 0.99 | 0.89 | 0.67 | 0.93 | 10.3 | 100 % |
|  | Mix | 11 | 0.99 | 0.98 | 1.00 | 0.89 | 0.65 | 0.94 | 6.1 | 100 % |
| 2013-op | Baseline GTM | 11 | 0.98 | 0.98 | 0.99 | 0.96 | 0.82 | 0.96 | 1.6 | 100 % |
|  | Mix | 11 | 0.98 | 0.98 | 0.99 | 0.96 | 0.81 | 0.96 | 1.1 | 100 % |
| 2020-ptc | Baseline GTM | 11 | 0.99 | 0.99 | 1.00 | 0.91 | 0.54 | 0.93 | 26.2 | 100 % |
|  | Mix | 11 | 0.99 | 0.98 | 1.00 | 0.91 | 0.59 | 0.93 | 21.1 | 100 % |
| RTF | Baseline GTM | 11 | 0.95 | 0.93 | 0.97 | 0.98 | 0.82 | 0.92 | 6.1 | 100 % |
|  | Mix | 11 | 0.95 | 0.93 | 0.97 | 0.99 | 0.83 | 0.92 | 2.1 | 100 % |
| 2020-id | Baseline GTM | 20 | 0.91 | 0.97 | 0.87 | 0.92 | 0.63 | 0.89 | 60.0 | 85 % |
|  | Mix | 20 | 0.87 | 0.97 | 0.82 | 0.93 | 0.60 | 0.89 | 60.0 | 70 % |
| 2020-pl | Baseline GTM | 11 | 0.88 | 0.91 | 0.88 | 0.88 | 0.60 | 0.82 | 60.1 | 73 % |
|  | Mix | 11 | 0.87 | 0.91 | 0.85 | 0.88 | 0.61 | 0.80 | 60.1 | 64 % |
| 2013-i | Baseline GTM | 11 | 0.97 | 0.96 | 0.98 | 0.95 | 0.81 | 0.95 | 40.7 | 100 % |
|  | Mix | 11 | 0.97 | 0.96 | 0.98 | 0.95 | 0.81 | 0.95 | 40.4 | 100 % |
| 2019 | Baseline GTM | 11 | 0.84 | 0.95 | 0.80 | 0.91 | 0.60 | 0.85 | 60.4 | 64 % |
|  | Mix | 11 | 0.90 | 0.98 | 0.87 | 0.92 | 0.56 | 0.89 | 60.2 | 82 % |
| 2017 | Baseline GTM | 11 | 0.90 | 0.99 | 0.83 | 0.99 | 0.63 | 0.88 | 59.8 | 100 % |
|  | Mix | 11 | 0.90 | 0.99 | 0.83 | 0.99 | 0.64 | 0.88 | 59.8 | 100 % |
| Average over all event logs | Baseline GTM |  | 0.94 | 0.96 | 0.93 | 0.93 | 0.67 | 0.91 | 33.8 | 92 % |
|  | Mix |  | 0.94 | 0.97 | 0.93 | 0.93 | 0.67 | 0.91 | 32.0 | 92 % |

Each cell is the MEAN over the runs of that log and version. Seeds 0-10 of the second variant-filtering test; for 2020-id the runs of the first test are added (runs from the first test: 2020-id: Baseline GTM 9, Mix 9; its 'coverage' version keeps the same variants as Mix there). Consistency = share of runs with F1 >= 0.85 on the full log. Average over all event logs: mean of the per-log values.
