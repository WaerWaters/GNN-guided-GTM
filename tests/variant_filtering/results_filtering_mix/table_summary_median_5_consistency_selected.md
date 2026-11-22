| Log Name | Discovery Method | F1-score | Fitness | Precision | Generalization | Simplicity | Objective Fitness | Time (s) | Consistency (F1 ≥ 0.85) |
|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | Baseline GTM | 0.99 | 0.99 | 1.00 | 0.89 | 0.63 | 0.94 | 11.4 | 100 % |
|  | Mix | 0.99 | 0.98 | 1.00 | 0.88 | 0.63 | 0.94 | 9.4 | 100 % |
| 2020-dd | Baseline GTM | 0.99 | 0.98 | 1.00 | 0.89 | 0.68 | 0.94 | 9.3 | 100 % |
|  | Mix | 0.99 | 0.99 | 1.00 | 0.88 | 0.59 | 0.94 | 4.9 | 100 % |
| 2013-op | Baseline GTM | 0.98 | 0.98 | 0.99 | 0.96 | 0.82 | 0.96 | 1.6 | 100 % |
|  | Mix | 0.98 | 0.98 | 0.99 | 0.97 | 0.82 | 0.96 | 1.0 | 100 % |
| 2020-ptc | Baseline GTM | 0.99 | 0.99 | 1.00 | 0.92 | 0.54 | 0.93 | 23.5 | 100 % |
|  | Mix | 0.99 | 0.99 | 1.00 | 0.92 | 0.59 | 0.93 | 19.0 | 100 % |
| RTF | Baseline GTM | 0.95 | 0.92 | 1.00 | 0.99 | 0.83 | 0.92 | 5.9 | 100 % |
|  | Mix | 0.97 | 0.93 | 1.00 | 0.99 | 0.85 | 0.94 | 1.9 | 100 % |
| 2020-id | Baseline GTM | 0.97 | 0.98 | 0.96 | 0.91 | 0.63 | 0.89 | 60.0 | 100 % |
|  | Mix | 0.86 | 0.98 | 0.77 | 0.93 | 0.61 | 0.89 | 60.0 | 60 % |
| 2020-pl | Baseline GTM | 0.95 | 0.92 | 0.99 | 0.88 | 0.60 | 0.85 | 60.1 | 100 % |
|  | Mix | 0.95 | 0.91 | 0.99 | 0.88 | 0.61 | 0.85 | 60.1 | 100 % |
| 2013-i | Baseline GTM | 0.96 | 0.94 | 0.99 | 0.95 | 0.82 | 0.94 | 33.0 | 100 % |
|  | Mix | 0.96 | 0.94 | 0.99 | 0.95 | 0.82 | 0.94 | 34.3 | 100 % |
| 2019 | Baseline GTM | 0.60 | 0.97 | 0.44 | 0.93 | 0.61 | 0.80 | 60.0 | 40 % |
|  | Mix | 0.98 | 0.97 | 1.00 | 0.94 | 0.57 | 0.91 | 60.0 | 80 % |
| 2017 | Baseline GTM | 0.89 | 0.99 | 0.80 | 0.99 | 0.64 | 0.88 | 60.0 | 100 % |
|  | Mix | 0.89 | 0.99 | 0.80 | 0.99 | 0.64 | 0.88 | 60.0 | 100 % |
| Average over all event logs | Baseline GTM | 0.93 | 0.96 | 0.92 | 0.93 | 0.68 | 0.90 | 32.5 | 94 % |
|  | Mix | 0.96 | 0.97 | 0.95 | 0.93 | 0.67 | 0.92 | 31.1 | 94 % |

Consistency = share of a version's runs on that log that reached F1 >= 0.85 on the full log (seeds 0-4, the same runs as the other columns; the other cells are the median over those runs). Average over all event logs: mean of the per-log values.
