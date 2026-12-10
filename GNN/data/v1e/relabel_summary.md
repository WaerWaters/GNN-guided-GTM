# GNN v1's data with moves and removals labelled with chosen details

Runs relabelled: 470 (2 stalled runs left out). A move or a removal improves its tree when a try gains more than 0.05; before = today's random details (GNN v1's labels), after = details drawn as GNN v2b draws them.

Objective check: 120 of 2334 recomputed dense trees differ from the recorded objective (must be 0).
Moves and removals without a detail candidate (labels kept): 17.

| Logs | Runs | Dense trees | Relabelled | A try improves: before | after | Trees with an improving move or removal: before | after |
|---|---|---|---|---|---|---|---|
| all | 470 | 16,624 | 16,624 | 15.31 % | 25.08 % | 75.9 % | 81.3 % |
| pdc | 144 | 5,380 | 5,380 | 14.73 % | 26.28 % | 76.4 % | 82.8 % |
| real | 8 | 194 | 194 | 12.94 % | 18.69 % | 68.0 % | 78.4 % |
| synthetic | 298 | 10,420 | 10,420 | 15.75 % | 24.14 % | 76.0 % | 80.8 % |
| tuning | 20 | 630 | 630 | 14.61 % | 28.76 % | 71.9 % | 78.3 % |
