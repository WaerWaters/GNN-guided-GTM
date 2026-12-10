# Step 0 of GNN v3: room on GNN v2's trees, and GNN v2's choice against the joint choice

163 best trees of GTM runs with GNN v2 on the validation logs (generations 10, 25, 50 and the last; the runs stop after 50 generations without improvement). A mutation improves the tree when its child's objective on L_f is more than 0.05 above the tree's. Mutations: every whole mutation GNN v2 can draw (a move or removal with each of its details; a swap or loop with GTM's random details), evaluated in order of GNN v2's probability (share of the probability evaluated: 'evaluated'), then a random sample of the rest. Draws: the chance that an improving mutation is drawn within that many draws on the tree (simulated from the evaluated mutations; about 29 draws per generation go to the best tree).

| Trees | n | Nodes (median) | Evaluated (probability) | An improving mutation: in GNN v2's top part | ...: only in the rest | Rank of the first (median) | Probability before it (median) | Within 30 draws: GNN v2 / joint | Within 150 draws: GNN v2 / joint | Within 600 draws: GNN v2 / joint |
|---|---|---|---|---|---|---|---|---|---|---|
| all | 163 | 77 | 100 % | 73 % | 0 % | 266 | 0.938 | 20 % / 19 % | 33 % / 34 % | 41 % / 53 % |
| all: early (gen <= 10) | 48 | 78 | 100 % | 96 % | 0 % | 30.5 | 0.822 | 54 % / 51 % | 78 % / 77 % | 88 % / 90 % |
| all: last | 28 | 75 | 100 % | 50 % | 0 % | 796.5 | 0.990 | 0 % / 1 % | 3 % / 3 % | 10 % / 26 % |
| all: middle | 87 | 79 | 100 % | 68 % | 0 % | 449 | 0.988 | 8 % / 7 % | 18 % / 19 % | 26 % / 42 % |
| BPIC15_1f | 29 | 91 | 100 % | 86 % | 0 % | 990 | 0.978 | 22 % / 22 % | 28 % / 29 % | 38 % / 42 % |
| BPIC15_2f | 24 | 94 | 100 % | 88 % | 0 % | 449 | 0.925 | 22 % / 23 % | 36 % / 39 % | 48 % / 56 % |
| BPIC15_4f | 25 | 75 | 100 % | 40 % | 0 % | 198.5 | 0.885 | 8 % / 8 % | 20 % / 16 % | 26 % / 31 % |
| BPIC15_5f | 25 | 85 | 100 % | 72 % | 0 % | 263.5 | 0.916 | 16 % / 14 % | 37 % / 36 % | 48 % / 58 % |
| HospBilling | 30 | 44 | 100 % | 73 % | 0 % | 90.5 | 0.907 | 26 % / 25 % | 37 % / 40 % | 43 % / 65 % |
| Receipt | 30 | 49 | 100 % | 77 % | 0 % | 230 | 0.922 | 25 % / 21 % | 40 % / 40 % | 44 % / 66 % |

The first improving mutation in GNN v2's order, by kind: move 68, removal 29, swap 18, loop 4
