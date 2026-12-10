# Surrogate offline: surrogate on s1_val

Per generation of the validation runs (at least 4 children): evaluate only the top share of the children by a score; 'kept' = the share of the improving children (beat their best parent by more than 0.05) among them, over all generations. Random keeps the share it evaluates; 'best possible' puts every improving child first. Surrogate = its predicted change of the objective (replay change predicted + simplicity change exact).

Model: GNN/models/surrogate (best epoch 6, trained on s1; NumPy vs PyTorch 2.9e-06).
Cost: surrogate 1.103 ms per child (simplicity terms + graph + model, NumPy, a generation per batch) vs 3.932 ms per evaluation in these runs.

Pre-registered gate (step 3 is worth building if all hold):

- PASS: closes >= 0.5 of the gap random -> best possible at 50 % (kept 83.1 %, random 51.2 %, best possible 89.7 %: 0.83)
- FAIL: at generation >= 50: >= 0.4 of the gap (-)
- PASS: keeps more than the simplicity change alone (83.1 % vs 59.7 %)
- FAIL: a call costs < 1/4 of an evaluation (1.103 vs 3.932 ms)

Gate: NOT passed.

## all: 762 generations, 25,254 children, 1,162 improving

| Score | Kept 25 % | Kept 50 % | Kept 75 % | AUC | Spearman (median per generation) |
|---|---|---|---|---|---|
| surrogate | 55.2 % | 83.1 % | 95.6 % | 0.732 | 0.824 |
| surrogate (improve logit) | 46.9 % | 78.7 % | 95.8 % | 0.926 | 0.744 |
| simplicity change | 28.0 % | 59.7 % | 86.0 % | 0.701 | -0.071 |
| random | 26.8 % | 51.2 % | 75.8 % |  |  |
| best possible | 76.3 % | 89.7 % | 98.8 % |  |  |

## generation < 10: 240 generations, 8,028 children, 1,112 improving

| Score | Kept 25 % | Kept 50 % | Kept 75 % | AUC | Spearman (median per generation) |
|---|---|---|---|---|---|
| surrogate | 54.2 % | 82.6 % | 95.4 % | 0.805 | 0.793 |
| surrogate (improve logit) | 47.1 % | 78.2 % | 95.6 % | 0.836 | 0.734 |
| simplicity change | 28.5 % | 59.5 % | 85.7 % | 0.673 | 0.004 |
| random | 26.8 % | 51.2 % | 75.8 % |  |  |
| best possible | 75.3 % | 89.2 % | 98.7 % |  |  |

## generation 10-49: 312 generations, 10,296 children, 50 improving

| Score | Kept 25 % | Kept 50 % | Kept 75 % | AUC | Spearman (median per generation) |
|---|---|---|---|---|---|
| surrogate | 78.0 % | 96.0 % | 100.0 % | 0.659 | 0.830 |
| surrogate (improve logit) | 42.0 % | 90.0 % | 100.0 % | 0.807 | 0.748 |
| simplicity change | 16.0 % | 64.0 % | 92.0 % | 0.642 | -0.081 |
| random | 27.3 % | 51.5 % | 75.8 % |  |  |
| best possible | 100.0 % | 100.0 % | 100.0 % |  |  |

## generation >= 50: 210 generations, 6,930 children, 0 improving

| Score | Kept 25 % | Kept 50 % | Kept 75 % | AUC | Spearman (median per generation) |
|---|---|---|---|---|---|
| surrogate |  |  |  |  | 0.846 |
| surrogate (improve logit) |  |  |  |  | 0.747 |
| simplicity change |  |  |  |  | -0.127 |
| random |  |  |  |  |  |
| best possible |  |  |  |  |  |

## log BPIC15_1f: 128 generations, 4,243 children, 169 improving

| Score | Kept 25 % | Kept 50 % | Kept 75 % | AUC | Spearman (median per generation) |
|---|---|---|---|---|---|
| surrogate | 53.8 % | 87.0 % | 97.0 % | 0.683 | 0.819 |
| surrogate (improve logit) | 49.7 % | 82.2 % | 97.0 % | 0.950 | 0.747 |
| simplicity change | 27.2 % | 55.0 % | 88.2 % | 0.711 | -0.056 |
| random | 27.0 % | 51.2 % | 75.9 % |  |  |
| best possible | 85.2 % | 98.2 % | 100.0 % |  |  |

## log BPIC15_2f: 122 generations, 4,041 children, 228 improving

| Score | Kept 25 % | Kept 50 % | Kept 75 % | AUC | Spearman (median per generation) |
|---|---|---|---|---|---|
| surrogate | 45.6 % | 73.2 % | 93.4 % | 0.810 | 0.808 |
| surrogate (improve logit) | 36.0 % | 65.8 % | 94.3 % | 0.937 | 0.739 |
| simplicity change | 42.5 % | 70.6 % | 89.5 % | 0.869 | 0.342 |
| random | 26.6 % | 50.9 % | 75.6 % |  |  |
| best possible | 64.9 % | 82.0 % | 97.8 % |  |  |

## log BPIC15_4f: 110 generations, 3,645 children, 225 improving

| Score | Kept 25 % | Kept 50 % | Kept 75 % | AUC | Spearman (median per generation) |
|---|---|---|---|---|---|
| surrogate | 50.2 % | 80.0 % | 95.1 % | 0.838 | 0.818 |
| surrogate (improve logit) | 43.1 % | 76.9 % | 93.8 % | 0.938 | 0.759 |
| simplicity change | 27.6 % | 62.7 % | 88.0 % | 0.823 | -0.083 |
| random | 26.6 % | 51.3 % | 75.9 % |  |  |
| best possible | 62.7 % | 83.1 % | 97.3 % |  |  |

## log BPIC15_5f: 113 generations, 3,743 children, 224 improving

| Score | Kept 25 % | Kept 50 % | Kept 75 % | AUC | Spearman (median per generation) |
|---|---|---|---|---|---|
| surrogate | 49.6 % | 76.8 % | 92.9 % | 0.794 | 0.820 |
| surrogate (improve logit) | 42.4 % | 73.7 % | 92.9 % | 0.918 | 0.742 |
| simplicity change | 33.0 % | 62.5 % | 83.9 % | 0.789 | 0.171 |
| random | 26.6 % | 51.1 % | 75.5 % |  |  |
| best possible | 65.2 % | 83.0 % | 98.7 % |  |  |

## log HospBilling: 144 generations, 4,776 children, 172 improving

| Score | Kept 25 % | Kept 50 % | Kept 75 % | AUC | Spearman (median per generation) |
|---|---|---|---|---|---|
| surrogate | 64.0 % | 92.4 % | 97.7 % | 0.530 | 0.849 |
| surrogate (improve logit) | 55.2 % | 90.1 % | 99.4 % | 0.904 | 0.747 |
| simplicity change | 12.2 % | 45.9 % | 77.9 % | 0.501 | -0.308 |
| random | 27.0 % | 51.5 % | 75.9 % |  |  |
| best possible | 96.5 % | 100.0 % | 100.0 % |  |  |

## log Receipt: 145 generations, 4,806 children, 144 improving

| Score | Kept 25 % | Kept 50 % | Kept 75 % | AUC | Spearman (median per generation) |
|---|---|---|---|---|---|
| surrogate | 78.5 % | 97.9 % | 100.0 % | 0.584 | 0.844 |
| surrogate (improve logit) | 63.9 % | 92.4 % | 100.0 % | 0.929 | 0.746 |
| simplicity change | 17.4 % | 55.6 % | 87.5 % | 0.471 | -0.201 |
| random | 27.1 % | 51.3 % | 75.9 % |  |  |
| best possible | 98.6 % | 100.0 % | 100.0 % |  |  |

