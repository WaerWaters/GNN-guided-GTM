| Log Name | Discovery Method | F1-score | Fitness | Precision | Generalization | Simplicity | Objective Fitness | Time (s) |
|---|---|---|---|---|---|---|---|---|
| 2020-rfp | Original GTM | 0.99 | 0.98 | 1.00 | **0.89** | **0.65** | 0.93 | 23.5 |
|  | GTM with F1 + F2 fix | 0.99 | 0.98 | 1.00 | 0.86 | 0.60 | 0.93 | **9.6** |
| 2020-dd | Original GTM | 0.99 | 0.98 | 1.00 | 0.89 | 0.63 | 0.93 | **12.9** |
|  | GTM with F1 + F2 fix | 0.99 | **0.99** | 1.00 | **0.90** | **0.65** | 0.93 | 16.1 |
| 2013-op | Original GTM | 0.98 | **0.98** | 0.99 | 0.96 | 0.80 | 0.96 | 1.5 |
|  | GTM with F1 + F2 fix | 0.98 | 0.97 | 0.99 | 0.96 | 0.80 | 0.96 | 1.5 |
| 2013-cp | Original GTM | 0.98 | 0.97 | 0.99 | 0.94 | 0.80 | 0.95 | **2.8** |
|  | GTM with F1 + F2 fix | 0.98 | 0.97 | **1.00** | **0.95** | **0.82** | **0.96** | 2.9 |
| 2020-ptc | Original GTM | 0.99 | 0.99 | 1.00 | 0.92 | 0.55 | 0.93 | **33.6** |
|  | GTM with F1 + F2 fix | **1.00** | 0.99 | 1.00 | 0.92 | **0.56** | 0.93 | 44.6 |
| RTF | Original GTM | **0.98** | 0.95 | 1.00 | 0.99 | 0.80 | 0.93 | **5.7** |
|  | GTM with F1 + F2 fix | 0.97 | 0.95 | 1.00 | 0.99 | **0.82** | **0.94** | 8.5 |
| 2020-id | Original GTM | 0.71 | **0.94** | 0.56 | **0.91** | **0.64** | 0.77 | 60.0 |
|  | GTM with F1 + F2 fix | **0.96** | 0.93 | **0.99** | 0.88 | 0.63 | **0.88** | 60.0 |
| Sepsis | Original GTM | 0.97 | 0.98 | 0.96 | 0.94 | 0.69 | 0.93 | 52.6 |
|  | GTM with F1 + F2 fix | **0.99** | **0.99** | **0.99** | 0.94 | 0.69 | **0.94** | **52.1** |
| 2020-pl | Original GTM | 0.68 | **0.94** | 0.53 | 0.88 | **0.61** | 0.71 | 60.1 |
|  | GTM with F1 + F2 fix | **0.78** | 0.89 | **0.71** | **0.89** | 0.60 | **0.74** | **60.0** |
| 2013-i | Original GTM | **0.98** | **0.97** | 0.98 | **0.96** | 0.79 | **0.95** | 32.2 |
|  | GTM with F1 + F2 fix | 0.97 | 0.95 | **0.99** | 0.95 | 0.79 | 0.94 | **31.8** |
| 2012 | Original GTM | **0.95** | 0.92 | **0.98** | 0.92 | **0.68** | **0.89** | 60.0 |
|  | GTM with F1 + F2 fix | 0.85 | **0.94** | 0.80 | 0.92 | 0.66 | 0.84 | 60.0 |
| 2019 | Original GTM | 0.59 | 0.93 | 0.42 | **0.91** | **0.61** | 0.77 | 60.0 |
|  | GTM with F1 + F2 fix | **0.96** | 0.93 | **0.99** | 0.89 | 0.56 | **0.89** | 60.0 |
| 2017 | Original GTM | 0.88 | **0.98** | 0.80 | 0.99 | **0.66** | 0.87 | 60.0 |
|  | GTM with F1 + F2 fix | **0.89** | 0.97 | 0.80 | 0.99 | 0.62 | 0.87 | 60.0 |
| Average over all event logs | Original GTM | 0.90 | 0.96 | 0.86 | 0.93 | **0.69** | 0.89 | **35.8** |
|  | GTM with F1 + F2 fix | **0.95** | 0.96 | **0.94** | 0.93 | 0.68 | **0.90** | 35.9 |
| Median over all event logs | Original GTM | **0.98** | 0.97 | 0.98 | 0.92 | **0.66** | 0.93 | **33.6** |
|  | GTM with F1 + F2 fix | 0.97 | 0.97 | **0.99** | 0.92 | 0.65 | 0.93 | 44.6 |

Original GTM = original tau counting with the 20-node size cap (the unmodified code); GTM with F1 + F2 fix = fixed tau counting, no size cap. Same seeds, 60 s time limit, stagnation limit 50. Each cell is the median over the runs of that log (runs per log: original [5], F1 + F2 [5]). Average / Median over all event logs = mean / median of the per-log medians over 13 logs. Bold = better of the two as printed (time: lower); equal values are not bolded.
