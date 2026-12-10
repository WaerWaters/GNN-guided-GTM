# v3b: trees GNN v2 + A reaches, every whole mutation labelled

324 runs (324 ok). A mutation improves the tree when its child's objective on L_f is more than 0.05 above the tree's.

| Trees | n | Mutations per tree | Some mutation improves | Some move/removal detail | Some swap/loop try | A uniformly random detail of a move/removal improves |
|---|---|---|---|---|---|---|
| all | 1400 | 1298 | 69 % | 67 % | 32 % | 1.59 % |
| early (gen <= 10) | 567 | 1415 | 92 % | 90 % | 69 % | 3.18 % |
| middle | 509 | 1278 | 64 % | 62 % | 10 % | 0.62 % |
| last | 324 | 1122 | 35 % | 35 % | 1 % | 0.18 % |
