# Offline evaluation of v3b (GNN v2b's details)

Validation logs: BPIC15_1f, BPIC15_2f, BPIC15_4f, BPIC15_5f, HospBilling, Receipt (24 runs, 6,490 moves and removals GNN v1 chose). Training data: v3b. A detail improves the tree when the child's objective on L_f is more than 0.05 above the reference (the tree's, or for a crossover child its best parent's). Top-1 = the top-scored candidate; sampled = drawn as GTM draws it (detail_tau 0.1, detail_eps 0.1); uniform = a uniformly random candidate; today = today's random details; best = some candidate improves; gains in objective points (clipped to +-10); found = of the mutations with an improving candidate, the share whose top-scored one improves.

## all (6,490 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v3b | 5.96 % | 5.17 % | 1.42 % | nan % | 14.13 % | -0.421 | -0.769 | -3.781 | 42.20 % | 0.435 |
| v2b2 | 4.76 % | 4.34 % | 1.42 % | nan % | 14.13 % | -0.514 | -0.842 | -3.781 | 33.70 % | 0.393 |
| boosting | 2.86 % | 2.78 % | 1.42 % | nan % | 14.13 % | -0.887 | -1.182 | -3.781 | 20.23 % | 0.218 |
| uniform | 1.42 % | 1.42 % | 1.42 % | nan % | 14.13 % | -3.781 | -3.781 | -3.781 | 10.07 % | 0.063 |

## best parent (6,490 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v3b | 5.96 % | 5.17 % | 1.42 % | nan % | 14.13 % | -0.421 | -0.769 | -3.781 | 42.20 % | 0.435 |
| v2b2 | 4.76 % | 4.34 % | 1.42 % | nan % | 14.13 % | -0.514 | -0.842 | -3.781 | 33.70 % | 0.393 |
| boosting | 2.86 % | 2.78 % | 1.42 % | nan % | 14.13 % | -0.887 | -1.182 | -3.781 | 20.23 % | 0.218 |
| uniform | 1.42 % | 1.42 % | 1.42 % | nan % | 14.13 % | -3.781 | -3.781 | -3.781 | 10.07 % | 0.063 |

## crossover child (0 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v3b | nan % | nan % | nan % | nan % | nan % | +nan | +nan | +nan | nan % | nan |
| v2b2 | nan % | nan % | nan % | nan % | nan % | +nan | +nan | +nan | nan % | nan |
| boosting | nan % | nan % | nan % | nan % | nan % | +nan | +nan | +nan | nan % | nan |
| uniform | nan % | nan % | nan % | nan % | nan % | +nan | +nan | +nan | nan % | nan |

## move (5,474 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v3b | 4.97 % | 4.26 % | 1.18 % | nan % | 11.29 % | -0.366 | -0.685 | -3.454 | 44.01 % | 0.452 |
| v2b2 | 3.74 % | 3.44 % | 1.18 % | nan % | 11.29 % | -0.445 | -0.748 | -3.454 | 33.17 % | 0.400 |
| boosting | 2.38 % | 2.36 % | 1.18 % | nan % | 11.29 % | -0.636 | -0.922 | -3.454 | 21.12 % | 0.244 |
| uniform | 1.18 % | 1.18 % | 1.18 % | nan % | 11.29 % | -3.454 | -3.454 | -3.454 | 10.49 % | 0.090 |

## removal (1,016 mutations)

| Scorer | Top-1 improves | Sampled improves | Uniform improves | Today improves | Best improves | Top-1 gain | Sampled gain | Uniform gain | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|---|---|
| v3b | 11.32 % | 10.07 % | 2.71 % | nan % | 29.43 % | -0.717 | -1.221 | -5.543 | 38.46 % | 0.402 |
| v2b2 | 10.24 % | 9.15 % | 2.71 % | nan % | 29.43 % | -0.885 | -1.348 | -5.543 | 34.78 % | 0.379 |
| boosting | 5.41 % | 5.06 % | 2.71 % | nan % | 29.43 % | -2.236 | -2.581 | -5.543 | 18.39 % | 0.164 |
| uniform | 2.71 % | 2.71 % | 2.71 % | nan % | 29.43 % | -5.543 | -5.543 | -5.543 | 9.20 % | 0.007 |

## Gate

- sampled beats today (all): NO
- sampled beats uniform (all): yes
- sampled beats today (best parent): NO
- top-1 beats boosting (all): yes

-> FAIL

(boosting fitted on 400,000 candidates; 76 s)
