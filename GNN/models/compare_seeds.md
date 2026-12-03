# GNNs over training seeds (seeds)

Validation logs: BPIC15_1f, BPIC15_2f, BPIC15_4f, BPIC15_5f, HospBilling, Receipt (48 runs, 3,850 densely labelled trees). Top-1 = the improve chance of the top-scored action; lift = top-1 / a uniformly random action's.

| Model | Seed | Best epoch | All: top-1 | All: lift | All: NDCG@5 | Best: top-1 | Best: lift | Best: NDCG@5 | Middle: lift | Worst: lift | AUC trajectory |
|---|---|---|---|---|---|---|---|---|---|---|---|
| v1 | 0 | 8 | 52.14 % | 3.70 | 0.439 | 24.44 % | 7.10 | 0.280 | 8.04 | 2.42 | 0.833 |
| v1_s1 | 1 | 28 | 51.26 % | 3.64 | 0.434 | 24.08 % | 7.00 | 0.269 | 7.65 | 2.43 | 0.852 |
| v1_s2 | 2 | 29 | 51.79 % | 3.68 | 0.457 | 24.36 % | 7.08 | 0.305 | 7.76 | 2.45 | 0.846 |
| v1_tree | 0 | 15 | 50.87 % | 3.61 | 0.423 | 23.20 % | 6.74 | 0.254 | 7.67 | 2.42 | 0.847 |
| v1_tree_s1 | 1 | 25 | 50.95 % | 3.62 | 0.434 | 23.89 % | 6.95 | 0.270 | 7.99 | 2.34 | 0.837 |
| v1_tree_s2 | 2 | 29 | 51.47 % | 3.66 | 0.430 | 24.52 % | 7.13 | 0.270 | 8.00 | 2.37 | 0.840 |

Mean +- standard deviation over the seeds:

| Group | Seeds | All: top-1 | All: lift | All: NDCG@5 | Best: top-1 | Best: lift | Best: NDCG@5 | AUC trajectory |
|---|---|---|---|---|---|---|---|---|
| v1 | 3 | 51.73 +- 0.44 % | 3.67 +- 0.03 | 0.444 +- 0.012 | 24.29 +- 0.19 % | 7.06 +- 0.06 | 0.285 +- 0.019 | 0.844 +- 0.010 |
| v1_tree | 3 | 51.10 +- 0.32 % | 3.63 +- 0.02 | 0.429 +- 0.006 | 23.87 +- 0.66 % | 6.94 +- 0.19 | 0.265 +- 0.009 | 0.841 +- 0.005 |

Tree by tree: top-1 of v1 minus v1_tree (each group's seeds averaged; 95 % interval from 2000 bootstrap resamples of the 48 validation runs):

| Trees | Difference | 95 % interval | Trees where A is better / worse |
|---|---|---|---|
| all | +0.63 points | [-0.62, +1.92] | 1001 / 890 |
| best | +0.42 points | [-1.79, +2.55] | 242 / 216 |
| middle | -0.48 points | [-2.85, +1.86] | 402 / 391 |
| worst | +1.95 points | [+0.62, +3.35] | 357 / 283 |
