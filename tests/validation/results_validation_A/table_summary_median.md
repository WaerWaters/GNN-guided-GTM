| Log Name | Discovery Method | Runs | F1-score | Fitness | Precision | Generalization | Simplicity | Objective Fitness | Time (s) | Consistency (F1 ≥ 0.85) | Consistency (F1 ≥ 0.90) | Consistency (F1 ≥ 0.95) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPIC15_1f | A, BO without BPIC14_f (old) | 11 | 0.942 | 0.946 | 0.954 | 0.869 | 0.631 | 85.546 | 60.2 | 100 % | 100 % | 45 % |
|  | A, BO with BPIC14_f (new) | 11 | 0.937 | 0.937 | 0.965 | 0.893 | 0.634 | 85.345 | 60.1 | 91 % | 91 % | 36 % |
| BPIC15_2f | A, BO without BPIC14_f (old) | 11 | 0.798 | 0.902 | 0.733 | 0.905 | 0.657 | 75.222 | 60.2 | 36 % | 18 % | 0 % |
|  | A, BO with BPIC14_f (new) | 11 | 0.778 | 0.912 | 0.667 | 0.911 | 0.649 | 74.332 | 60.2 | 18 % | 9 % | 0 % |
| BPIC15_3f | A, BO without BPIC14_f (old) | 11 | 0.895 | 0.884 | 0.925 | 0.929 | 0.699 | 80.322 | 60.3 | 64 % | 45 % | 0 % |
|  | A, BO with BPIC14_f (new) | 11 | 0.904 | 0.863 | 0.938 | 0.935 | 0.724 | 81.532 | 60.3 | 73 % | 55 % | 0 % |
| BPIC15_4f | A, BO without BPIC14_f (old) | 11 | 0.734 | 0.863 | 0.638 | 0.912 | 0.689 | 73.485 | 60.3 | 0 % | 0 % | 0 % |
|  | A, BO with BPIC14_f (new) | 11 | 0.865 | 0.914 | 0.810 | 0.916 | 0.648 | 80.477 | 60.2 | 64 % | 27 % | 9 % |
| BPIC15_5f | A, BO without BPIC14_f (old) | 11 | 0.947 | 0.923 | 0.968 | 0.909 | 0.639 | 83.757 | 60.2 | 91 % | 82 % | 36 % |
|  | A, BO with BPIC14_f (new) | 11 | 0.952 | 0.911 | 0.998 | 0.906 | 0.651 | 83.932 | 60.2 | 91 % | 91 % | 55 % |
| Receipt | A, BO without BPIC14_f (old) | 11 | 0.958 | 0.948 | 0.961 | 0.839 | 0.645 | 91.755 | 28.8 | 100 % | 100 % | 55 % |
|  | A, BO with BPIC14_f (new) | 11 | 0.987 | 0.975 | 0.997 | 0.845 | 0.658 | 91.992 | 25.0 | 100 % | 100 % | 100 % |
| HospBilling | A, BO without BPIC14_f (old) | 11 | 0.983 | 0.977 | 1.000 | 0.953 | 0.690 | 93.418 | 18.9 | 64 % | 64 % | 64 % |
|  | A, BO with BPIC14_f (new) | 11 | 0.989 | 0.979 | 1.000 | 0.954 | 0.694 | 93.574 | 15.3 | 100 % | 100 % | 100 % |
| Average over all event logs | A, BO without BPIC14_f (old) |  | 0.894 | 0.920 | 0.883 | 0.902 | 0.664 | 83.358 | 49.8 | 65 % | 58 % | 29 % |
|  | A, BO with BPIC14_f (new) |  | 0.916 | 0.927 | 0.911 | 0.908 | 0.665 | 84.455 | 48.8 | 77 % | 68 % | 43 % |

Each cell is the MEDIAN over the runs of that log and version (60 s per run). Consistency (F1 >= t) = share of runs with F1 >= t. Average = mean of the per-log values.
