# Offline evaluation of v2b2 (GNN v2b's details)

Validation logs: BPIC15_1f, BPIC15_2f, BPIC15_4f, BPIC15_5f, HospBilling, Receipt (48 runs, 7,139 moves and removals GNN v1 chose). Training data: v2b, v2b2. A detail improves the tree when the child's objective on L_f is more than 0.05 above the reference (the tree's, or for a crossover child its best parent's). Top-1 = the top-scored candidate; sampled = drawn as GTM draws it (detail_tau 0.1, detail_eps 0.1); uniform = a uniformly random candidate; today = today's random details; best = some candidate improves; gains in objective points (clipped to +-10); found = of the mutations with an improving candidate, the share whose top-scored one improves.

## all (7,139 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2b2 | 6.25 % | 5.67 % | 1.83 % | 1.98 % | 13.74 % | -1.929 | -2.127 | -4.186 | 45.46 % | 0.437 |
| v2b | 5.62 % | 5.11 % | 1.83 % | 1.98 % | 13.74 % | -1.910 | -2.146 | -4.186 | 40.88 % | 0.391 |
| boosting | 3.17 % | 2.99 % | 1.83 % | 1.98 % | 13.74 % | -2.489 | -2.664 | -4.186 | 23.04 % | 0.189 |
| uniform | 1.83 % | 1.83 % | 1.83 % | 1.98 % | 13.74 % | -4.186 | -4.186 | -4.186 | 13.35 % | 0.059 |

## best parent (2,305 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2b2 | 9.41 % | 8.55 % | 2.84 % | 2.95 % | 20.65 % | -0.407 | -0.686 | -3.297 | 45.59 % | 0.426 |
| v2b | 8.59 % | 7.81 % | 2.84 % | 2.95 % | 20.65 % | -0.511 | -0.790 | -3.297 | 41.60 % | 0.398 |
| boosting | 4.86 % | 4.58 % | 2.84 % | 2.95 % | 20.65 % | -1.182 | -1.402 | -3.297 | 23.53 % | 0.193 |
| uniform | 2.84 % | 2.84 % | 2.84 % | 2.95 % | 20.65 % | -3.297 | -3.297 | -3.297 | 13.75 % | 0.050 |

## crossover child (4,834 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2b2 | 4.74 % | 4.29 % | 1.36 % | 1.52 % | 10.45 % | -2.655 | -2.814 | -4.610 | 45.35 % | 0.447 |
| v2b | 4.20 % | 3.82 % | 1.36 % | 1.52 % | 10.45 % | -2.577 | -2.793 | -4.610 | 40.20 % | 0.385 |
| boosting | 2.36 % | 2.23 % | 1.36 % | 1.52 % | 10.45 % | -3.113 | -3.266 | -4.610 | 22.57 % | 0.184 |
| uniform | 1.36 % | 1.36 % | 1.36 % | 1.52 % | 10.45 % | -4.610 | -4.610 | -4.610 | 12.97 % | 0.068 |

## move (3,195 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2b2 | 4.69 % | 4.29 % | 1.71 % | 2.18 % | 10.17 % | -1.124 | -1.325 | -3.277 | 46.15 % | 0.439 |
| v2b | 4.07 % | 3.83 % | 1.71 % | 2.18 % | 10.17 % | -1.154 | -1.372 | -3.277 | 40.00 % | 0.392 |
| boosting | 3.26 % | 3.00 % | 1.71 % | 2.18 % | 10.17 % | -1.440 | -1.634 | -3.277 | 32.00 % | 0.284 |
| uniform | 1.71 % | 1.71 % | 1.71 % | 2.18 % | 10.17 % | -3.277 | -3.277 | -3.277 | 16.81 % | 0.086 |

## removal (3,944 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2b2 | 7.51 % | 6.79 % | 1.93 % | 1.82 % | 16.63 % | -2.582 | -2.776 | -4.922 | 45.12 % | 0.436 |
| v2b | 6.87 % | 6.14 % | 1.93 % | 1.82 % | 16.63 % | -2.522 | -2.773 | -4.922 | 41.31 % | 0.391 |
| boosting | 3.09 % | 2.98 % | 1.93 % | 1.82 % | 16.63 % | -3.339 | -3.499 | -4.922 | 18.60 % | 0.141 |
| uniform | 1.93 % | 1.93 % | 1.93 % | 1.82 % | 16.63 % | -4.922 | -4.922 | -4.922 | 11.63 % | 0.046 |

## Gate

- sampled beats today (all): yes
- sampled beats uniform (all): yes
- sampled beats today (best parent): yes
- top-1 beats boosting (all): yes

-> PASS

(boosting fitted on 400,000 candidates; 84 s)
