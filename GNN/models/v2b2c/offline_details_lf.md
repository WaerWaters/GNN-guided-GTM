# Offline evaluation of v2b2c (GNN v2b's details)

Validation logs: BPIC15_1f, BPIC15_2f, BPIC15_4f, BPIC15_5f, HospBilling, Receipt (48 runs, 7,139 moves and removals GNN v1 chose). Training data: v2bl, v2b2l. A detail improves the tree when the child's objective on L_f is more than 0.05 above the reference (the tree's, or for a crossover child its best parent's). Top-1 = the top-scored candidate; sampled = drawn as GTM draws it (detail_tau 0.1, detail_eps 0.1); uniform = a uniformly random candidate; today = today's random details; best = some candidate improves; gains in objective points (clipped to +-10); found = of the mutations with an improving candidate, the share whose top-scored one improves.

## all (7,139 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2b2c | 6.12 % | 5.61 % | 1.83 % | 1.98 % | 13.74 % | -1.863 | -2.098 | -4.186 | 44.55 % | 0.425 |
| v2b2 | 6.25 % | 5.67 % | 1.83 % | 1.98 % | 13.74 % | -1.929 | -2.127 | -4.186 | 45.46 % | 0.437 |
| boosting | 3.08 % | 2.99 % | 1.83 % | 1.98 % | 13.74 % | -2.487 | -2.668 | -4.186 | 22.43 % | 0.187 |
| uniform | 1.83 % | 1.83 % | 1.83 % | 1.98 % | 13.74 % | -4.186 | -4.186 | -4.186 | 13.35 % | 0.059 |

## best parent (2,305 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2b2c | 9.54 % | 8.57 % | 2.84 % | 2.95 % | 20.65 % | -0.390 | -0.689 | -3.297 | 46.22 % | 0.418 |
| v2b2 | 9.41 % | 8.55 % | 2.84 % | 2.95 % | 20.65 % | -0.407 | -0.686 | -3.297 | 45.59 % | 0.426 |
| boosting | 4.77 % | 4.60 % | 2.84 % | 2.95 % | 20.65 % | -1.175 | -1.408 | -3.297 | 23.11 % | 0.193 |
| uniform | 2.84 % | 2.84 % | 2.84 % | 2.95 % | 20.65 % | -3.297 | -3.297 | -3.297 | 13.75 % | 0.050 |

## crossover child (4,834 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2b2c | 4.49 % | 4.20 % | 1.36 % | 1.52 % | 10.45 % | -2.565 | -2.770 | -4.610 | 42.97 % | 0.432 |
| v2b2 | 4.74 % | 4.29 % | 1.36 % | 1.52 % | 10.45 % | -2.655 | -2.814 | -4.610 | 45.35 % | 0.447 |
| boosting | 2.28 % | 2.22 % | 1.36 % | 1.52 % | 10.45 % | -3.112 | -3.269 | -4.610 | 21.78 % | 0.182 |
| uniform | 1.36 % | 1.36 % | 1.36 % | 1.52 % | 10.45 % | -4.610 | -4.610 | -4.610 | 12.97 % | 0.068 |

## move (3,195 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2b2c | 4.76 % | 4.26 % | 1.71 % | 2.18 % | 10.17 % | -1.088 | -1.317 | -3.277 | 46.77 % | 0.422 |
| v2b2 | 4.69 % | 4.29 % | 1.71 % | 2.18 % | 10.17 % | -1.124 | -1.325 | -3.277 | 46.15 % | 0.439 |
| boosting | 3.10 % | 2.99 % | 1.71 % | 2.18 % | 10.17 % | -1.460 | -1.645 | -3.277 | 30.46 % | 0.282 |
| uniform | 1.71 % | 1.71 % | 1.71 % | 2.18 % | 10.17 % | -3.277 | -3.277 | -3.277 | 16.81 % | 0.086 |

## removal (3,944 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2b2c | 7.23 % | 6.71 % | 1.93 % | 1.82 % | 16.63 % | -2.490 | -2.730 | -4.922 | 43.45 % | 0.427 |
| v2b2 | 7.51 % | 6.79 % | 1.93 % | 1.82 % | 16.63 % | -2.582 | -2.776 | -4.922 | 45.12 % | 0.436 |
| boosting | 3.07 % | 2.98 % | 1.93 % | 1.82 % | 16.63 % | -3.318 | -3.497 | -4.922 | 18.45 % | 0.140 |
| uniform | 1.93 % | 1.93 % | 1.93 % | 1.82 % | 16.63 % | -4.922 | -4.922 | -4.922 | 11.63 % | 0.046 |

## Gate

- sampled beats today (all): yes
- sampled beats uniform (all): yes
- sampled beats today (best parent): yes
- top-1 beats boosting (all): yes

-> PASS

(boosting fitted on 400,000 candidates; 109 s)
