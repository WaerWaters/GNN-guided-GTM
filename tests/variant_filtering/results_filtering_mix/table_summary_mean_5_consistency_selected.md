| Log Name | Discovery Method | F1-score | Fitness | Precision | Generalization | Simplicity | Objective Fitness | Time (s) | Consistency (F1 ≥ 0.85) |
|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | Baseline GTM | 0.99 | 0.99 | 1.00 | 0.89 | 0.63 | 0.94 | 11.3 | 100 % |
|  | Mix | 0.99 | 0.99 | 1.00 | 0.88 | 0.64 | 0.94 | 9.3 | 100 % |
| 2020-dd | Baseline GTM | 0.99 | 0.98 | 1.00 | 0.88 | 0.66 | 0.94 | 9.7 | 100 % |
|  | Mix | 0.99 | 0.98 | 1.00 | 0.89 | 0.64 | 0.94 | 6.4 | 100 % |
| 2013-op | Baseline GTM | 0.98 | 0.98 | 0.99 | 0.96 | 0.82 | 0.96 | 1.6 | 100 % |
|  | Mix | 0.98 | 0.98 | 0.99 | 0.96 | 0.81 | 0.96 | 1.1 | 100 % |
| 2020-ptc | Baseline GTM | 0.99 | 0.99 | 1.00 | 0.91 | 0.53 | 0.93 | 22.5 | 100 % |
|  | Mix | 0.99 | 0.98 | 1.00 | 0.91 | 0.59 | 0.93 | 18.6 | 100 % |
| RTF | Baseline GTM | 0.95 | 0.93 | 0.97 | 0.97 | 0.83 | 0.92 | 6.2 | 100 % |
|  | Mix | 0.96 | 0.94 | 0.98 | 0.99 | 0.84 | 0.93 | 1.9 | 100 % |
| 2020-id | Baseline GTM | 0.95 | 0.97 | 0.93 | 0.92 | 0.63 | 0.89 | 60.0 | 100 % |
|  | Mix | 0.82 | 0.98 | 0.74 | 0.92 | 0.61 | 0.88 | 60.0 | 60 % |
| 2020-pl | Baseline GTM | 0.95 | 0.91 | 0.99 | 0.87 | 0.60 | 0.84 | 60.1 | 100 % |
|  | Mix | 0.94 | 0.90 | 0.99 | 0.87 | 0.61 | 0.84 | 60.1 | 100 % |
| 2013-i | Baseline GTM | 0.97 | 0.96 | 0.98 | 0.95 | 0.81 | 0.94 | 37.4 | 100 % |
|  | Mix | 0.97 | 0.96 | 0.98 | 0.95 | 0.81 | 0.94 | 38.1 | 100 % |
| 2019 | Baseline GTM | 0.72 | 0.96 | 0.63 | 0.92 | 0.60 | 0.83 | 60.5 | 40 % |
|  | Mix | 0.91 | 0.97 | 0.89 | 0.92 | 0.56 | 0.88 | 60.1 | 80 % |
| 2017 | Baseline GTM | 0.90 | 0.99 | 0.83 | 0.98 | 0.63 | 0.88 | 59.5 | 100 % |
|  | Mix | 0.90 | 0.99 | 0.83 | 0.98 | 0.64 | 0.88 | 59.5 | 100 % |
| Average over all event logs | Baseline GTM | 0.94 | 0.97 | 0.93 | 0.93 | 0.67 | 0.91 | 32.9 | 94 % |
|  | Mix | 0.95 | 0.97 | 0.94 | 0.93 | 0.67 | 0.91 | 31.5 | 94 % |

Consistency = share of a version's runs on that log that reached F1 >= 0.85 on the full log (seeds 0-4, the same runs as the other columns; the other cells are the mean over those runs). Average over all event logs: mean of the per-log values.
