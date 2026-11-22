| Log Name | Discovery Method | F1-score | Fitness | Precision | Generalization | Simplicity | Objective Fitness | Time (s) | Consistency (F1 ≥ 0.85) |
|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | Baseline GTM | 0.99 | 0.98 | 1.00 | 0.88 | 0.63 | 0.93 | 12.5 | 100 % |
|  | Mix | 0.99 | 0.98 | 1.00 | 0.88 | 0.63 | 0.94 | 8.6 | 100 % |
| 2020-dd | Baseline GTM | 0.99 | 0.98 | 0.99 | 0.89 | 0.67 | 0.93 | 10.3 | 100 % |
|  | Mix | 0.99 | 0.98 | 1.00 | 0.89 | 0.65 | 0.94 | 6.1 | 100 % |
| 2013-op | Baseline GTM | 0.98 | 0.98 | 0.99 | 0.96 | 0.82 | 0.96 | 1.6 | 100 % |
|  | Mix | 0.98 | 0.98 | 0.99 | 0.96 | 0.81 | 0.96 | 1.1 | 100 % |
| 2020-ptc | Baseline GTM | 0.99 | 0.99 | 1.00 | 0.91 | 0.54 | 0.93 | 26.2 | 100 % |
|  | Mix | 0.99 | 0.98 | 1.00 | 0.91 | 0.59 | 0.93 | 21.1 | 100 % |
| RTF | Baseline GTM | 0.95 | 0.93 | 0.97 | 0.98 | 0.82 | 0.92 | 6.1 | 100 % |
|  | Mix | 0.95 | 0.93 | 0.97 | 0.99 | 0.83 | 0.92 | 2.1 | 100 % |
| 2020-id | Baseline GTM | 0.95 | 0.97 | 0.94 | 0.92 | 0.63 | 0.89 | 60.0 | 100 % |
|  | Mix | 0.85 | 0.97 | 0.78 | 0.92 | 0.61 | 0.88 | 60.0 | 64 % |
| 2020-pl | Baseline GTM | 0.88 | 0.91 | 0.88 | 0.88 | 0.60 | 0.82 | 60.1 | 73 % |
|  | Mix | 0.87 | 0.91 | 0.85 | 0.88 | 0.61 | 0.80 | 60.1 | 64 % |
| 2013-i | Baseline GTM | 0.97 | 0.96 | 0.98 | 0.95 | 0.81 | 0.95 | 40.7 | 100 % |
|  | Mix | 0.97 | 0.96 | 0.98 | 0.95 | 0.81 | 0.95 | 40.4 | 100 % |
| 2019 | Baseline GTM | 0.84 | 0.95 | 0.80 | 0.91 | 0.60 | 0.85 | 60.4 | 64 % |
|  | Mix | 0.90 | 0.98 | 0.87 | 0.92 | 0.56 | 0.89 | 60.2 | 82 % |
| 2017 | Baseline GTM | 0.90 | 0.99 | 0.83 | 0.99 | 0.63 | 0.88 | 59.8 | 100 % |
|  | Mix | 0.90 | 0.99 | 0.83 | 0.99 | 0.64 | 0.88 | 59.8 | 100 % |
| Average over all event logs | Baseline GTM | 0.94 | 0.96 | 0.94 | 0.93 | 0.67 | 0.91 | 33.8 | 94 % |
|  | Mix | 0.94 | 0.97 | 0.93 | 0.93 | 0.67 | 0.91 | 32.0 | 91 % |

Consistency = share of a version's runs on that log that reached F1 >= 0.85 on the full log (seeds 0-10, the same runs as the other columns; the other cells are the mean over those runs). Average over all event logs: mean of the per-log values.
