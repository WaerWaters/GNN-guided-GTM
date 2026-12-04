# Convergence

Means over the seeds. Objective: GTM's objective (0-100) of the best tree so far on the full log. 'Time to 95 %': seconds until a run had 95 % of its own improvement from its first generation to the end of the run. 'Seconds to 1st generation': start-up (filtering, first population and its evaluation), part of the run's time.

| Log | Version | Runs | Final objective (full log) | Objective after 1st generation | Generations | Seconds | Generations per second | Seconds to 1st generation | Seconds to 1st generation (slowest seed) | Time to 95% (s) | Generation at 95% | Time to 99% (s) | Generation at 99% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | gnn_v1_fast | 22 | 91.215 | 72.625 | 178.5 | 60.0 | 2.97 | 1.79 | 1.99 | 14.09 | 32.4 | 23.71 | 62.9 |
| BPIC15_1f | gnn_v2a | 22 | 91.232 | 72.625 | 171.6 | 60.1 | 2.86 | 1.78 | 1.98 | 22.66 | 56.5 | 34.26 | 90.2 |
| BPIC15_2f | gnn_v1_fast | 22 | 89.305 | 59.108 | 105.6 | 60.0 | 1.76 | 4.57 | 4.91 | 31.82 | 34.5 | 40.66 | 45.5 |
| BPIC15_2f | gnn_v2a | 22 | 84.025 | 59.107 | 73.5 | 60.1 | 1.22 | 4.59 | 4.91 | 30.8 | 32.2 | 46.6 | 47 |
| BPIC15_4f | gnn_v1_fast | 22 | 89.237 | 64.01 | 203.8 | 60.0 | 3.39 | 2.05 | 2.23 | 18.0 | 46.7 | 21.53 | 58.7 |
| BPIC15_4f | gnn_v2a | 22 | 90.244 | 64.01 | 198.5 | 60.0 | 3.31 | 2.08 | 2.41 | 21.97 | 56.3 | 25.86 | 68.9 |
| BPIC15_5f | gnn_v1_fast | 22 | 90.282 | 65.591 | 174.0 | 60.1 | 2.9 | 4.67 | 4.92 | 14.25 | 22.4 | 18.58 | 36.0 |
| BPIC15_5f | gnn_v2a | 22 | 91.906 | 65.591 | 157.6 | 60.0 | 2.62 | 4.74 | 5.04 | 20.92 | 37.1 | 28.77 | 59.2 |
| Receipt | gnn_v1_fast | 22 | 90.978 | 78.837 | 516.1 | 60.1 | 8.59 | 0.37 | 0.39 | 7.09 | 60.0 | 14.01 | 110.8 |
| Receipt | gnn_v2a | 22 | 90.675 | 78.837 | 530.5 | 60.1 | 8.82 | 0.38 | 0.39 | 5.35 | 47.1 | 11.48 | 105.5 |
| HospBilling | gnn_v1_fast | 22 | 93.828 | 89.097 | 758.3 | 60.1 | 12.63 | 0.98 | 1.51 | 13.45 | 161.5 | 25.92 | 318.1 |
| HospBilling | gnn_v2a | 22 | 93.853 | 89.097 | 733.0 | 60.3 | 12.17 | 1.0 | 1.47 | 12.96 | 148.1 | 26.05 | 308.5 |
| Average over the logs | gnn_v1_fast |  | 90.808 | 71.545 | 322.717 | 60.05 | 5.373 | 2.405 | 2.658 | 16.45 | 59.583 | 24.068 | 105.333 |
| Average over the logs | gnn_v2a |  | 90.323 | 71.544 | 310.783 | 60.1 | 5.167 | 2.428 | 2.7 | 19.11 | 62.883 | 28.837 | 113.217 |
