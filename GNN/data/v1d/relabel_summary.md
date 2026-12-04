# GNN v1's data with moves and removals labelled with chosen details

Runs relabelled: 470 (2 stalled runs left out). A move or a removal improves its tree when a try gains more than 0.05; before = today's random details (GNN v1's labels), after = details drawn as GNN v2b draws them.

Objective check: 111 of 2331 recomputed dense trees differ from the recorded objective (must be 0).
Moves and removals without a detail candidate (labels kept): 31.

| Logs | Runs | Dense trees | Relabelled | A try improves: before | after | Trees with an improving move or removal: before | after |
|---|---|---|---|---|---|---|---|
| all | 470 | 16,195 | 16,195 | 15.15 % | 28.47 % | 76.1 % | 83.2 % |
| pdc | 144 | 5,356 | 5,356 | 14.44 % | 30.06 % | 77.3 % | 85.5 % |
| real | 8 | 178 | 178 | 13.30 % | 24.96 % | 69.7 % | 82.0 % |
| synthetic | 298 | 10,081 | 10,081 | 15.69 % | 27.21 % | 75.9 % | 81.9 % |
| tuning | 20 | 580 | 580 | 14.43 % | 32.27 % | 71.2 % | 85.3 % |
