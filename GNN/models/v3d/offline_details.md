# Offline evaluation of v3d (GNN v2b's details)

Validation logs: BPIC15_1f, BPIC15_2f, BPIC15_4f, BPIC15_5f, HospBilling, Receipt (24 runs, 19,568 moves and removals GNN v1 chose). Training data: v3d. A detail improves the tree when the child's objective on L_f is more than 0.05 above the reference (the tree's, or for a crossover child its best parent's). Top-1 = the top-scored candidate; sampled = drawn as GTM draws it (detail_tau 0.1, detail_eps 0.1); uniform = a uniformly random candidate; today = today's random details; best = some candidate improves; gains in objective points (clipped to +-10); found = of the mutations with an improving candidate, the share whose top-scored one improves.

## all (19,568 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v3d | 3.20 % | 2.90 % | 0.95 % | nan % | 5.26 % | -1.192 | -1.528 | -4.435 | 60.78 % | 0.606 |
| v2b2 | 2.93 % | 2.65 % | 0.95 % | nan % | 5.26 % | -1.244 | -1.567 | -4.435 | 55.73 % | 0.587 |
| boosting | 2.86 % | 2.62 % | 0.95 % | nan % | 5.26 % | -1.576 | -1.873 | -4.435 | 54.27 % | 0.513 |
| uniform | 0.95 % | 0.95 % | 0.95 % | nan % | 5.26 % | -4.435 | -4.435 | -4.435 | 18.04 % | 0.063 |

## best parent (19,568 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v3d | 3.20 % | 2.90 % | 0.95 % | nan % | 5.26 % | -1.192 | -1.528 | -4.435 | 60.78 % | 0.606 |
| v2b2 | 2.93 % | 2.65 % | 0.95 % | nan % | 5.26 % | -1.244 | -1.567 | -4.435 | 55.73 % | 0.587 |
| boosting | 2.86 % | 2.62 % | 0.95 % | nan % | 5.26 % | -1.576 | -1.873 | -4.435 | 54.27 % | 0.513 |
| uniform | 0.95 % | 0.95 % | 0.95 % | nan % | 5.26 % | -4.435 | -4.435 | -4.435 | 18.04 % | 0.063 |

## crossover child (0 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v3d | nan % | nan % | nan % | nan % | nan % | +nan | +nan | +nan | nan % | nan |
| v2b2 | nan % | nan % | nan % | nan % | nan % | +nan | +nan | +nan | nan % | nan |
| boosting | nan % | nan % | nan % | nan % | nan % | +nan | +nan | +nan | nan % | nan |
| uniform | nan % | nan % | nan % | nan % | nan % | +nan | +nan | +nan | nan % | nan |

## move (16,870 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v3d | 2.83 % | 2.56 % | 0.92 % | nan % | 4.46 % | -1.108 | -1.422 | -4.122 | 63.43 % | 0.629 |
| v2b2 | 2.66 % | 2.38 % | 0.92 % | nan % | 4.46 % | -1.154 | -1.455 | -4.122 | 59.57 % | 0.621 |
| boosting | 2.87 % | 2.61 % | 0.92 % | nan % | 4.46 % | -1.364 | -1.650 | -4.122 | 64.36 % | 0.603 |
| uniform | 0.92 % | 0.92 % | 0.92 % | nan % | 4.46 % | -4.122 | -4.122 | -4.122 | 20.66 % | 0.080 |

## removal (2,698 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v3d | 5.52 % | 5.02 % | 1.13 % | nan % | 10.30 % | -1.716 | -2.188 | -6.394 | 53.60 % | 0.545 |
| v2b2 | 4.67 % | 4.34 % | 1.13 % | nan % | 10.30 % | -1.807 | -2.265 | -6.394 | 45.32 % | 0.496 |
| boosting | 2.78 % | 2.70 % | 1.13 % | nan % | 10.30 % | -2.901 | -3.269 | -6.394 | 26.98 % | 0.271 |
| uniform | 1.13 % | 1.13 % | 1.13 % | nan % | 10.30 % | -6.394 | -6.394 | -6.394 | 10.93 % | 0.018 |

## Gate

- sampled beats today (all): NO
- sampled beats uniform (all): yes
- sampled beats today (best parent): NO
- top-1 beats boosting (all): yes

-> FAIL

(boosting fitted on 400,000 candidates; 200 s)
