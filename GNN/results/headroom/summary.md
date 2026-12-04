# Step 0: room for a better mutation chooser

189 best trees of GTM runs with GNN v1 (fast) on the validation logs. A child improves the tree when its objective on L_f is more than 0.05 above the tree's. Today = every allowed action with today's random details (3 tries); full = the same mutations with every detail chosen (a lower bound: only the share tried was evaluated); two steps = only for the trees that no single mutation improves.

| Logs | Trees | Tree size (median) | Today: an action improves on average (as the training data) | Today: some try improves | Full: some fully chosen mutation improves (share tried) | Either | No single mutation improves | Of those: a two-step path improves |
|---|---|---|---|---|---|---|---|---|
| all | 189 | 107 | 46 % | 56 % | 87 % (66 %) | 87 % | 13 % | 8 % of 25 |
| all: early (gen <= 10) | 48 | 160 | 96 % | 100 % | 100 % (49 %) | 100 % | 0 % | - of 0 |
| all: last | 45 | 98 | 0 % | 7 % | 64 % (86 %) | 64 % | 36 % | 6 % of 16 |
| all: middle | 96 | 112 | 42 % | 56 % | 91 % (65 %) | 91 % | 9 % | 11 % of 9 |
| BPIC15_1f | 32 | 129 | 50 % | 66 % | 84 % (52 %) | 84 % | 16 % | 0 % of 5 |
| BPIC15_2f | 31 | 127 | 61 % | 65 % | 97 % (45 %) | 97 % | 3 % | 0 % of 1 |
| BPIC15_4f | 32 | 128 | 50 % | 56 % | 97 % (55 %) | 97 % | 3 % | 0 % of 1 |
| BPIC15_5f | 32 | 126 | 50 % | 50 % | 69 % (45 %) | 69 % | 31 % | 0 % of 10 |
| HospBilling | 32 | 45 | 25 % | 41 % | 78 % (100 %) | 78 % | 22 % | 29 % of 7 |
| Receipt | 30 | 58 | 37 % | 57 % | 97 % (100 %) | 97 % | 3 % | 0 % of 1 |

Which fully chosen mutation improved the trees that today's tries did not (the best kind per tree):

| Kind | Trees |
|---|---|
| swap | 0 of 59 |
| move | 33 of 59 |
| removal | 26 of 59 |
| loop | 0 of 59 |
