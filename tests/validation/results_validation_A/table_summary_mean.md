| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective Fitness | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | A, BO without BPIC14_f (old) | 11 | 0.946 | 0.945 | 0.948 | 0.873 | 0.613 | 86.047 | 60.2 | 100 % | 100 % | 45 % |
|  | A, BO with BPIC14_f (new) | 11 | 0.924 | 0.934 | 0.920 | 0.889 | 0.625 | 85.403 | 60.1 | 91 % | 91 % | 36 % |
| BPIC15_2f | A, BO without BPIC14_f (old) | 11 | 0.767 | 0.896 | 0.697 | 0.904 | 0.661 | 74.577 | 60.2 | 36 % | 18 % | 0 % |
|  | A, BO with BPIC14_f (new) | 11 | 0.750 | 0.915 | 0.661 | 0.908 | 0.651 | 74.659 | 60.3 | 18 % | 9 % | 0 % |
| BPIC15_3f | A, BO without BPIC14_f (old) | 11 | 0.866 | 0.882 | 0.861 | 0.927 | 0.696 | 79.159 | 60.3 | 64 % | 45 % | 0 % |
|  | A, BO with BPIC14_f (new) | 11 | 0.878 | 0.864 | 0.903 | 0.928 | 0.711 | 81.068 | 60.3 | 73 % | 55 % | 0 % |
| BPIC15_4f | A, BO without BPIC14_f (old) | 11 | 0.644 | 0.862 | 0.549 | 0.911 | 0.696 | 72.312 | 60.3 | 0 % | 0 % | 0 % |
|  | A, BO with BPIC14_f (new) | 11 | 0.864 | 0.918 | 0.823 | 0.914 | 0.634 | 80.082 | 60.2 | 64 % | 27 % | 9 % |
| BPIC15_5f | A, BO without BPIC14_f (old) | 11 | 0.924 | 0.923 | 0.930 | 0.908 | 0.647 | 82.567 | 60.2 | 91 % | 82 % | 36 % |
|  | A, BO with BPIC14_f (new) | 11 | 0.935 | 0.922 | 0.956 | 0.906 | 0.625 | 84.396 | 60.3 | 91 % | 91 % | 55 % |
| Receipt | A, BO without BPIC14_f (old) | 11 | 0.954 | 0.944 | 0.965 | 0.832 | 0.672 | 91.220 | 33.3 | 100 % | 100 % | 55 % |
|  | A, BO with BPIC14_f (new) | 11 | 0.980 | 0.973 | 0.988 | 0.838 | 0.670 | 91.045 | 27.5 | 100 % | 100 % | 100 % |
| HospBilling | A, BO without BPIC14_f (old) | 11 | 0.864 | 0.977 | 0.813 | 0.946 | 0.685 | 93.172 | 20.6 | 64 % | 64 % | 64 % |
|  | A, BO with BPIC14_f (new) | 11 | 0.988 | 0.976 | 1.000 | 0.952 | 0.705 | 93.521 | 15.8 | 100 % | 100 % | 100 % |
| Average over all event logs | A, BO without BPIC14_f (old) |  | 0.852 | 0.918 | 0.823 | 0.900 | 0.667 | 82.722 | 50.7 | 65 % | 58 % | 29 % |
|  | A, BO with BPIC14_f (new) |  | 0.903 | 0.929 | 0.893 | 0.905 | 0.660 | 84.311 | 49.2 | 77 % | 68 % | 43 % |

Each cell is the MEAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Average = mean of the per-log values.
