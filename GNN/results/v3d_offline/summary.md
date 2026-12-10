# GNN v3d's offline check on v3d_val: how high each pair of models ranks the second mutations that make the child beat its parent

The trees after a first mutation drawn by GNN v2 in always-two runs on the validation logs, every second mutation evaluated against the parent (GNN/record_v3d.py); 'improving' = the child beats the parent by more than 0.05. Per pair (action model + detail model, tau and eps 0.1): the rank of the first improving mutation in its order (median over the trees that have one), the chance that one draw improves the tree, and the chance that GTM's choice draws an improving mutation within 30 / 150 / 600 draws (about 29 per generation go to the best tree). Means over the trees that have an improving mutation (the others: 0 for every pair).

## all (112 trees, 68 with an improving mutation)

| Pair | First rank (median) | Per draw | Within 30 | Within 150 | Within 600 |
|---|---|---|---|---|---|
| GNN v2 | 214.5 | 6.85 % | 28 % | 49 % | 62 % |
| GNN v3d | 63.0 | 11.81 % | 41 % | 61 % | 68 % |
| action only | 108.5 | 9.38 % | 36 % | 54 % | 62 % |
| detail only | 131.5 | 7.40 % | 32 % | 56 % | 68 % |

## early (43 trees, 39 with an improving mutation)

| Pair | First rank (median) | Per draw | Within 30 | Within 150 | Within 600 |
|---|---|---|---|---|---|
| GNN v2 | 73 | 11.42 % | 44 % | 71 % | 82 % |
| GNN v3d | 9 | 18.84 % | 57 % | 82 % | 89 % |
| action only | 20 | 15.26 % | 49 % | 74 % | 82 % |
| detail only | 47 | 12.12 % | 51 % | 79 % | 89 % |

## middle (45 trees, 22 with an improving mutation)

| Pair | First rank (median) | Per draw | Within 30 | Within 150 | Within 600 |
|---|---|---|---|---|---|
| GNN v2 | 524.5 | 0.21 % | 4 % | 18 % | 34 % |
| GNN v3d | 290.5 | 1.80 % | 19 % | 32 % | 41 % |
| action only | 372.0 | 0.81 % | 16 % | 25 % | 35 % |
| detail only | 392.0 | 0.63 % | 5 % | 23 % | 41 % |

## last (24 trees, 7 with an improving mutation)

| Pair | First rank (median) | Per draw | Within 30 | Within 150 | Within 600 |
|---|---|---|---|---|---|
| GNN v2 | 882 | 0.02 % | 3 % | 17 % | 26 % |
| GNN v3d | 702 | 0.63 % | 16 % | 22 % | 26 % |
| action only | 706 | 0.60 % | 15 % | 21 % | 25 % |
| detail only | 875 | 0.02 % | 4 % | 18 % | 26 % |

