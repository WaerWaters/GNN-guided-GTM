# Convergence

Means over the seeds. Objective: GTM's objective (0-100) of the best tree so far on the full log. 'Time to 95 %': seconds until a run had 95 % of its own improvement from its first generation to the end of the run. 'Seconds to 1st generation': start-up (filtering, first population and its evaluation), part of the run's time.

| Log | Version | Runs | Final objective (full log) | Objective after 1st generation | Generations | Seconds | Generations per second | Seconds to 1st generation | Seconds to 1st generation (slowest seed) | Time to 95% (s) | Generation at 95% | Time to 99% (s) | Generation at 99% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v3c_k2 | 44 | 91.852 | 72.677 | 172.6 | 59.7 | 2.89 | 1.85 | 2.35 | 6.36 | 12.7 | 17.01 | 45.9 |
| BPIC15_1f | gnn_v3d_detail | 44 | 92.045 | 72.677 | 167.8 | 59.7 | 2.81 | 1.85 | 2.13 | 5.79 | 10.3 | 15.5 | 40.3 |
| BPIC15_2f | gnn_v3c_k2 | 44 | 91.767 | 59.175 | 151.0 | 59.0 | 2.56 | 4.67 | 5.12 | 8.73 | 7.3 | 18.35 | 35.5 |
| BPIC15_2f | gnn_v3d_detail | 44 | 91.879 | 59.175 | 146.0 | 59.0 | 2.48 | 4.68 | 4.97 | 9.02 | 7.8 | 17.55 | 31.9 |
| BPIC15_4f | gnn_v3c_k2 | 44 | 91.321 | 64.015 | 195.3 | 59.3 | 3.29 | 2.07 | 2.44 | 4.33 | 5.5 | 11.06 | 28.5 |
| BPIC15_4f | gnn_v3d_detail | 44 | 91.276 | 64.015 | 189.3 | 59.4 | 3.19 | 2.12 | 2.48 | 4.18 | 4.8 | 7.03 | 14.7 |
| BPIC15_5f | gnn_v3c_k2 | 44 | 92.225 | 65.681 | 162.0 | 59.3 | 2.73 | 4.69 | 5.18 | 12.9 | 22.9 | 17.93 | 38.5 |
| BPIC15_5f | gnn_v3d_detail | 44 | 92.222 | 65.681 | 159.5 | 59.3 | 2.69 | 4.72 | 5.17 | 12.06 | 19.8 | 15.16 | 29.4 |
| Receipt | gnn_v3c_k2 | 44 | 92.089 | 78.847 | 511.4 | 59.9 | 8.53 | 0.38 | 0.42 | 2.71 | 21.7 | 14.75 | 129.0 |
| Receipt | gnn_v3d_detail | 44 | 92.702 | 78.847 | 527.0 | 60.0 | 8.79 | 0.39 | 0.44 | 3.2 | 25.6 | 13.46 | 120.4 |
| HospBilling | gnn_v3c_k2 | 44 | 94.137 | 89.169 | 732.9 | 59.2 | 12.39 | 0.89 | 1.01 | 14.74 | 158.3 | 29.0 | 338.4 |
| HospBilling | gnn_v3d_detail | 44 | 94.143 | 89.169 | 717.2 | 59.0 | 12.15 | 0.94 | 1.34 | 12.16 | 127 | 28.51 | 327.1 |
| Average over the logs | gnn_v3c_k2 |  | 92.232 | 71.594 | 320.867 | 59.4 | 5.398 | 2.425 | 2.753 | 8.295 | 38.067 | 18.017 | 102.633 |
| Average over the logs | gnn_v3d_detail |  | 92.378 | 71.594 | 317.8 | 59.4 | 5.352 | 2.45 | 2.755 | 7.735 | 32.55 | 16.202 | 93.967 |
