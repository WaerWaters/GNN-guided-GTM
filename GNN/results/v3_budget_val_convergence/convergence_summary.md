# Convergence

Means over the seeds. Objective: GTM's objective (0-100) of the best tree so far on the full log. 'Time to 95 %': seconds until a run had 95 % of its own improvement from its first generation to the end of the run. 'Seconds to 1st generation': start-up (filtering, first population and its evaluation), part of the run's time.

| Log | Version | Runs | Final objective (full log) | Objective after 1st generation | Generations | Seconds | Generations per second | Seconds to 1st generation | Seconds to 1st generation (slowest seed) | Time to 95% (s) | Generation at 95% | Time to 99% (s) | Generation at 99% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v3_reserve | 22 | 91.985 | 72.625 | 179.4 | 59.7 | 3.01 | 1.71 | 1.94 | 4.98 | 8.5 | 7.69 | 18 |
| BPIC15_1f | gnn_v3 | 22 | 91.979 | 72.625 | 175.1 | 58.6 | 2.99 | 1.72 | 1.91 | 5.37 | 10.8 | 9.51 | 24.2 |
| BPIC15_2f | gnn_v3_reserve | 22 | 91.726 | 59.107 | 158.2 | 59.1 | 2.68 | 4.28 | 4.56 | 8.16 | 7.0 | 15.54 | 29.5 |
| BPIC15_2f | gnn_v3 | 22 | 91.746 | 59.107 | 156.9 | 58.5 | 2.68 | 4.33 | 4.63 | 7.94 | 7.3 | 17.35 | 35.2 |
| BPIC15_4f | gnn_v3_reserve | 22 | 91.322 | 64.01 | 202.1 | 59.4 | 3.4 | 1.93 | 2.19 | 3.74 | 4.5 | 7.97 | 19.6 |
| BPIC15_4f | gnn_v3 | 22 | 91.228 | 64.01 | 204.0 | 58.6 | 3.48 | 1.92 | 2.17 | 3.29 | 4 | 5.6 | 12.6 |
| BPIC15_5f | gnn_v3_reserve | 22 | 92.181 | 65.591 | 168.3 | 59.3 | 2.84 | 4.43 | 5.55 | 8.03 | 9.1 | 11.68 | 20.7 |
| BPIC15_5f | gnn_v3 | 22 | 92.201 | 65.591 | 169.5 | 58.5 | 2.9 | 4.35 | 4.83 | 9.37 | 14.8 | 14.97 | 33.0 |
| Receipt | gnn_v3_reserve | 22 | 92.821 | 78.837 | 550.4 | 60.0 | 9.17 | 0.36 | 0.38 | 5.86 | 49.2 | 21.01 | 196.0 |
| Receipt | gnn_v3 | 22 | 92.697 | 78.837 | 540.1 | 58.6 | 9.21 | 0.36 | 0.38 | 4.14 | 36.5 | 15.86 | 153.2 |
| HospBilling | gnn_v3_reserve | 22 | 94.135 | 89.097 | 787.6 | 59.2 | 13.31 | 0.93 | 1.3 | 10.25 | 110.1 | 24.2 | 300.0 |
| HospBilling | gnn_v3 | 22 | 94.151 | 89.097 | 797.0 | 58.7 | 13.58 | 0.91 | 1.31 | 9.35 | 110.5 | 22.68 | 290.3 |
| Average over the logs | gnn_v3_reserve |  | 92.362 | 71.544 | 341.0 | 59.45 | 5.735 | 2.273 | 2.653 | 6.837 | 31.4 | 14.682 | 97.3 |
| Average over the logs | gnn_v3 |  | 92.334 | 71.544 | 340.433 | 58.583 | 5.807 | 2.265 | 2.538 | 6.577 | 30.65 | 14.328 | 91.417 |
