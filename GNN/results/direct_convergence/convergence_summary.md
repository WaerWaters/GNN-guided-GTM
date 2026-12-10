# Convergence

Means over the seeds. Objective: GTM's objective (0-100) of the best tree so far on the full log. 'Time to 95 %': seconds until a run had 95 % of its own improvement from its first generation to the end of the run. 'Seconds to 1st generation': start-up (filtering, first population and its evaluation), part of the run's time.

| Log | Version | Runs | Final objective (full log) | Objective after 1st generation | Generations | Seconds | Generations per second | Seconds to 1st generation | Seconds to 1st generation (slowest seed) | Time to 95% (s) | Generation at 95% | Time to 99% (s) | Generation at 99% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | baseline_full | 22 | 91.121 | 72.625 | 155.4 | 58.5 | 2.66 | 1.95 | 2.23 | 36.31 | 85.5 | 46.49 | 116.1 |
| BPIC15_1f | baseline_full_direct | 22 | 91.324 | 72.625 | 220.1 | 58.5 | 3.76 | 1.86 | 1.99 | 27.76 | 88.3 | 38.11 | 130.5 |
| BPIC15_1f | gnn_v3 | 22 | 92.045 | 72.625 | 160.7 | 58.5 | 2.75 | 1.91 | 2.22 | 5.33 | 9.1 | 11.41 | 28 |
| BPIC15_1f | gnn_v3_direct | 22 | 92.092 | 72.625 | 197.8 | 58.5 | 3.38 | 1.78 | 1.95 | 4.4 | 9 | 15.06 | 49 |
| BPIC15_2f | baseline_full | 22 | 78.797 | 59.107 | 50.2 | 58.6 | 0.86 | 4.74 | 5.15 | 37.36 | 33.3 | 51.22 | 43.4 |
| BPIC15_2f | baseline_full_direct | 22 | 79.822 | 59.107 | 64.6 | 58.5 | 1.1 | 4.56 | 4.92 | 33.31 | 38.5 | 50.06 | 53.3 |
| BPIC15_2f | gnn_v3 | 22 | 91.789 | 59.107 | 141.7 | 58.5 | 2.42 | 4.7 | 4.91 | 8.39 | 6.9 | 18.36 | 34.5 |
| BPIC15_2f | gnn_v3_direct | 22 | 91.811 | 59.107 | 179.5 | 58.5 | 3.07 | 4.59 | 5.11 | 7.42 | 7.0 | 17.19 | 41.4 |
| BPIC15_4f | baseline_full | 22 | 89.829 | 64.01 | 167.3 | 58.5 | 2.86 | 2.03 | 2.26 | 32.69 | 73.1 | 39.82 | 95.9 |
| BPIC15_4f | baseline_full_direct | 22 | 89.925 | 64.01 | 240.4 | 58.5 | 4.11 | 1.93 | 2.2 | 24.77 | 74.9 | 31.69 | 104.6 |
| BPIC15_4f | gnn_v3 | 22 | 91.305 | 64.01 | 180.5 | 58.5 | 3.08 | 2.15 | 2.53 | 4.15 | 5.4 | 9.81 | 22.4 |
| BPIC15_4f | gnn_v3_direct | 22 | 91.305 | 64.01 | 227.5 | 58.5 | 3.89 | 2.01 | 2.27 | 3.59 | 5.4 | 8.02 | 22.4 |
| BPIC15_5f | baseline_full | 22 | 90.725 | 65.591 | 133.7 | 58.5 | 2.28 | 4.57 | 4.84 | 38.88 | 73.8 | 46.3 | 94.5 |
| BPIC15_5f | baseline_full_direct | 22 | 90.838 | 65.591 | 189.6 | 58.5 | 3.24 | 4.52 | 4.84 | 30.35 | 73.9 | 38.49 | 104 |
| BPIC15_5f | gnn_v3 | 22 | 92.291 | 65.591 | 152.7 | 58.5 | 2.61 | 4.76 | 5.06 | 10.34 | 14.7 | 18.38 | 37.5 |
| BPIC15_5f | gnn_v3_direct | 22 | 92.299 | 65.591 | 190.3 | 58.5 | 3.25 | 4.64 | 5.26 | 9.02 | 14.8 | 15.52 | 37.6 |
| Receipt | baseline_full | 22 | 90.78 | 78.837 | 534.0 | 58.6 | 9.11 | 0.37 | 0.42 | 8.0 | 72.7 | 12.99 | 118.6 |
| Receipt | baseline_full_direct | 22 | 90.82 | 78.837 | 881.5 | 58.7 | 15.03 | 0.37 | 0.39 | 6.96 | 98.9 | 11.34 | 165.4 |
| Receipt | gnn_v3 | 22 | 92.72 | 78.837 | 506.7 | 58.6 | 8.65 | 0.39 | 0.42 | 3.88 | 31.6 | 24.78 | 213.6 |
| Receipt | gnn_v3_direct | 22 | 92.787 | 78.837 | 752.4 | 58.5 | 12.86 | 0.39 | 0.51 | 4.75 | 55.3 | 19.39 | 246.0 |
| HospBilling | baseline_full | 22 | 93.696 | 89.097 | 785.8 | 58.6 | 13.41 | 0.36 | 0.39 | 12.94 | 165.6 | 23.2 | 319.6 |
| HospBilling | baseline_full_direct | 22 | 93.737 | 89.097 | 1345.2 | 58.5 | 22.98 | 0.36 | 0.42 | 10.42 | 219.7 | 20.23 | 460.6 |
| HospBilling | gnn_v3 | 22 | 94.098 | 89.097 | 723.1 | 58.6 | 12.34 | 0.97 | 1.36 | 11.51 | 131.4 | 25.82 | 306.7 |
| HospBilling | gnn_v3_direct | 22 | 94.123 | 89.097 | 1115.1 | 58.6 | 19.02 | 0.96 | 1.35 | 8.99 | 147.5 | 25.6 | 456.1 |
| Average over the logs | baseline_full |  | 89.158 | 71.544 | 304.4 | 58.55 | 5.197 | 2.337 | 2.548 | 27.697 | 84.0 | 36.67 | 131.35 |
| Average over the logs | baseline_full_direct |  | 89.411 | 71.544 | 490.233 | 58.533 | 8.37 | 2.267 | 2.46 | 22.262 | 99.033 | 31.653 | 169.733 |
| Average over the logs | gnn_v3 |  | 92.375 | 71.544 | 310.9 | 58.533 | 5.308 | 2.48 | 2.75 | 7.267 | 33.183 | 18.093 | 107.117 |
| Average over the logs | gnn_v3_direct |  | 92.403 | 71.544 | 443.767 | 58.517 | 7.578 | 2.395 | 2.742 | 6.362 | 39.833 | 16.797 | 142.083 |
