# Room for the new mutation types on GNN v3's trees

155 best trees of GTM runs with GNN v3 on the validation logs (generations 10, 25, 50 and the last). Every single mutation of each type evaluated on L_f; it improves the tree when the gain is above 0.05. 'New adds': a new type improves the tree with a model no old mutation makes. 'Only new': no old mutation improves the tree but a new one does. Both over the trees where every old mutation was evaluated (their number in brackets). Old types = GNN v3's action slots (moves and removals with every detail).

| Trees | n | Nodes (median) | Old complete | Old improves | New improves | New adds | Only new | Best gain old / with new (median of trees where new adds) |
|---|---|---|---|---|---|---|---|---|
| all | 155 | 76 | 100 % (155) | 70 % (155) | 23 % (155) | 17 % (155) | 1 % (155) | +0.45 / +0.45 |
| stage: early | 48 | 78 | 100 % (48) | 88 % (48) | 60 % (48) | 50 % (48) | 2 % (48) | +0.45 / +0.45 |
| stage: middle | 81 | 76 | 100 % (81) | 69 % (81) | 6 % (81) | 2 % (81) | 0 % (81) | +0.39 / +0.39 |
| stage: stuck | 26 | 58 | 100 % (26) | 42 % (26) | 4 % (26) | 4 % (26) | 0 % (26) | +0.05 / +0.10 |
| log: BPIC15_1f | 25 | 84 | 100 % (25) | 72 % (25) | 24 % (25) | 20 % (25) | 0 % (25) | +0.45 / +0.45 |
| log: BPIC15_2f | 25 | 91 | 100 % (25) | 84 % (25) | 24 % (25) | 24 % (25) | 4 % (25) | +0.48 / +0.48 |
| log: BPIC15_4f | 24 | 76 | 100 % (24) | 29 % (24) | 8 % (24) | 8 % (24) | 0 % (24) | +0.24 / +0.32 |
| log: BPIC15_5f | 20 | 85 | 100 % (20) | 80 % (20) | 30 % (20) | 20 % (20) | 0 % (20) | +0.54 / +0.54 |
| log: HospBilling | 31 | 43 | 100 % (31) | 68 % (31) | 23 % (31) | 16 % (31) | 0 % (31) | +0.28 / +0.28 |
| log: Receipt | 30 | 48 | 100 % (30) | 87 % (30) | 27 % (30) | 17 % (30) | 0 % (30) | +0.49 / +0.49 |

## Per type: share of its mutations that improve the tree, and of trees with an improving one

| Trees | swap | removal | move | loop | swap_keep | optional | block_loop | reorder |
|---|---|---|---|---|---|---|---|---|
| all | 0.90 % / 14 % | 0.53 % / 25 % | 0.54 % / 67 % | 0.07 % / 3 % | 0.65 % / 10 % | 0.07 % / 4 % | 2.65 % / 13 % | 1.25 % / 7 % |
| stage: early | 2.34 % / 35 % | 1.53 % / 46 % | 1.19 % / 83 % | 0.20 % / 10 % | 1.59 % / 27 % | 0.23 % / 12 % | 8.60 % / 35 % | 3.38 % / 21 % |
| stage: middle | 0.49 % / 6 % | 0.14 % / 21 % | 0.26 % / 65 % | 0.00 % / 0 % | 0.40 % / 4 % | 0.00 % / 0 % | 0.30 % / 2 % | 0.17 % / 1 % |
| stage: stuck | 0.00 % / 0 % | 0.00 % / 0 % | 0.12 % / 42 % | 0.00 % / 0 % | 0.00 % / 0 % | 0.00 % / 0 % | 0.34 % / 4 % | 0.00 % / 0 % |

Mutations per tree (median): swap 25, removal 430, move 1049, loop 130, swap_keep 25, optional 69, block_loop 14, reorder 7
