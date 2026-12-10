# v3b_val: trees GNN v2 + A reaches, every whole mutation labelled

24 runs (24 ok). A mutation improves the tree when its child's objective on L_f is more than 0.05 above the tree's.

| Trees | n | Mutations per tree | Some mutation improves | Some move/removal detail | Some swap/loop try | A uniformly random detail of a move/removal improves |
|---|---|---|---|---|---|---|
| all | 115 | 2591 | 83 % | 82 % | 45 % | 1.42 % |
| early (gen <= 10) | 48 | 3577 | 100 % | 100 % | 88 % | 2.70 % |
| middle | 43 | 1975 | 81 % | 79 % | 23 % | 0.70 % |
| last | 24 | 1724 | 50 % | 50 % | 0 % | 0.13 % |
