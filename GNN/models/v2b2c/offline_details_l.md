# Offline evaluation of v2b2c (GNN v2b's details)

Validation logs: BPIC15_1f, BPIC15_2f, BPIC15_4f, BPIC15_5f, HospBilling, Receipt (48 runs, 7,139 moves and removals GNN v1 chose). Training data: v2bl, v2b2l. A detail improves the tree when the child's objective on L_f is more than 0.05 above the reference (the tree's, or for a crossover child its best parent's). Top-1 = the top-scored candidate; sampled = drawn as GTM draws it (detail_tau 0.1, detail_eps 0.1); uniform = a uniformly random candidate; today = today's random details; best = some candidate improves; gains in objective points (clipped to +-10); found = of the mutations with an improving candidate, the share whose top-scored one improves.

## all (7,139 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2b2c | 5.97 % | 5.46 % | 1.79 % | 1.98 % | 13.00 % | -1.868 | -2.102 | -4.188 | 45.91 % | 0.438 |
| v2b2 | 6.02 % | 5.47 % | 1.79 % | 1.98 % | 13.00 % | -1.937 | -2.133 | -4.188 | 46.34 % | 0.448 |
| boosting | 3.05 % | 2.95 % | 1.79 % | 1.98 % | 13.00 % | -2.488 | -2.669 | -4.188 | 23.49 % | 0.196 |
| uniform | 1.79 % | 1.79 % | 1.79 % | 1.98 % | 13.00 % | -4.188 | -4.188 | -4.188 | 13.75 % | 0.053 |

## best parent (2,305 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2b2c | 9.28 % | 8.29 % | 2.75 % | 2.95 % | 19.48 % | -0.398 | -0.696 | -3.300 | 47.66 % | 0.431 |
| v2b2 | 8.98 % | 8.17 % | 2.75 % | 2.95 % | 19.48 % | -0.417 | -0.696 | -3.300 | 46.10 % | 0.438 |
| boosting | 4.69 % | 4.52 % | 2.75 % | 2.95 % | 19.48 % | -1.176 | -1.410 | -3.300 | 24.05 % | 0.202 |
| uniform | 2.75 % | 2.75 % | 2.75 % | 2.95 % | 19.48 % | -3.300 | -3.300 | -3.300 | 14.10 % | 0.042 |

## crossover child (4,834 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2b2c | 4.39 % | 4.11 % | 1.33 % | 1.52 % | 9.91 % | -2.570 | -2.772 | -4.611 | 44.26 % | 0.445 |
| v2b2 | 4.61 % | 4.18 % | 1.33 % | 1.52 % | 9.91 % | -2.662 | -2.818 | -4.611 | 46.56 % | 0.457 |
| boosting | 2.28 % | 2.21 % | 1.33 % | 1.52 % | 9.91 % | -3.113 | -3.270 | -4.611 | 22.96 % | 0.190 |
| uniform | 1.33 % | 1.33 % | 1.33 % | 1.52 % | 9.91 % | -4.611 | -4.611 | -4.611 | 13.41 % | 0.064 |

## move (3,195 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2b2c | 4.57 % | 4.07 % | 1.64 % | 2.18 % | 9.33 % | -1.094 | -1.323 | -3.280 | 48.99 % | 0.435 |
| v2b2 | 4.41 % | 4.03 % | 1.64 % | 2.18 % | 9.33 % | -1.133 | -1.333 | -3.280 | 47.32 % | 0.448 |
| boosting | 3.04 % | 2.93 % | 1.64 % | 2.18 % | 9.33 % | -1.462 | -1.646 | -3.280 | 32.55 % | 0.302 |
| uniform | 1.64 % | 1.64 % | 1.64 % | 2.18 % | 9.33 % | -3.280 | -3.280 | -3.280 | 17.58 % | 0.073 |

## removal (3,944 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v2b2c | 7.10 % | 6.58 % | 1.91 % | 1.82 % | 15.97 % | -2.496 | -2.733 | -4.923 | 44.44 % | 0.440 |
| v2b2 | 7.33 % | 6.64 % | 1.91 % | 1.82 % | 15.97 % | -2.589 | -2.780 | -4.923 | 45.87 % | 0.448 |
| boosting | 3.07 % | 2.97 % | 1.91 % | 1.82 % | 15.97 % | -3.319 | -3.498 | -4.923 | 19.21 % | 0.146 |
| uniform | 1.91 % | 1.91 % | 1.91 % | 1.82 % | 15.97 % | -4.923 | -4.923 | -4.923 | 11.94 % | 0.044 |

## Gate

- sampled beats today (all): yes
- sampled beats uniform (all): yes
- sampled beats today (best parent): yes
- top-1 beats boosting (all): yes

-> PASS

(boosting fitted on 400,000 candidates; 108 s)
