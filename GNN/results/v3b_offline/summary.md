# GNN v3b's offline check on v3b_val: how high each pair of models ranks the improving mutations

Trees GNN v2 + A reaches on the validation logs, every whole mutation evaluated (GNN/record_v3b.py). Per pair (action model + detail model, tau and eps 0.1): the rank of the first improving mutation in its order (median over the trees that have one), the chance that one draw improves the tree, and the chance that GTM's choice draws an improving mutation within 30 / 150 / 600 draws (about 29 per generation go to the best tree). Means over the trees that have an improving mutation (the others: 0 for every pair).

## all (115 trees, 95 with an improving mutation)

| Pair | First rank (median) | Per draw | Within 30 | Within 150 | Within 600 |
|---|---|---|---|---|---|
| GNN v2 | 66 | 6.69 % | 46 % | 65 % | 73 % |
| GNN v3b | 36 | 10.80 % | 51 % | 70 % | 78 % |
| action only | 37 | 9.87 % | 50 % | 67 % | 74 % |
| detail only | 113 | 8.82 % | 48 % | 69 % | 78 % |

## early (48 trees, 48 with an improving mutation)

| Pair | First rank (median) | Per draw | Within 30 | Within 150 | Within 600 |
|---|---|---|---|---|---|
| GNN v2 | 9.0 | 11.27 % | 76 % | 94 % | 97 % |
| GNN v3b | 4.0 | 17.21 % | 79 % | 96 % | 98 % |
| action only | 3.5 | 16.25 % | 78 % | 94 % | 97 % |
| detail only | 10.0 | 15.46 % | 78 % | 96 % | 98 % |

## middle (43 trees, 35 with an improving mutation)

| Pair | First rank (median) | Per draw | Within 30 | Within 150 | Within 600 |
|---|---|---|---|---|---|
| GNN v2 | 289 | 2.70 % | 21 % | 44 % | 61 % |
| GNN v3b | 171 | 5.70 % | 29 % | 54 % | 67 % |
| action only | 183 | 4.48 % | 27 % | 49 % | 62 % |
| detail only | 203 | 2.67 % | 21 % | 51 % | 68 % |

## last (24 trees, 12 with an improving mutation)

| Pair | First rank (median) | Per draw | Within 30 | Within 150 | Within 600 |
|---|---|---|---|---|---|
| GNN v2 | 864.0 | 0.03 % | 2 % | 10 % | 16 % |
| GNN v3b | 478.5 | 0.04 % | 3 % | 16 % | 29 % |
| action only | 812.5 | 0.04 % | 4 % | 10 % | 16 % |
| detail only | 680.5 | 0.17 % | 4 % | 16 % | 29 % |

