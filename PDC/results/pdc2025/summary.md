# Our miners on the Process Discovery Contest data set (pdc2025)

Data: pdc2025, doi 10.4121/7212a73a-1eac-4a08-8c01-973dca020822.v1 (288 training logs, 96 test/base/ground-truth triples). Discovery: 60 s per run, stagnation 50, seed 0. Alignments: at most 30 s per trace and 1800 s per model.

Score per training log: P = truly positive test traces classified positive, N = truly negative ones classified negative, F = 2PN/(P+N); end score = mean F over the logs (%). A test trace is positive when it fits the model strictly better than its base trace: lower alignment **cost** (main rule: it reproduces the contest's published Trace score) or higher alignment **fitness** (the rule that reproduces the ground truth with the true models). See PDC/README.md.

- `gnn_v3`: GNN/versions/gnn_v3
- `baseline`: GNN/versions/baseline_full

## Calibration

| Check | Cost rule | Fitness rule |
|---|---|---|
| True models: test traces classified as the ground truth | 95854 of 96000 (99.85 %) | 95998 of 96000 (100.00 %) |
| Trace miner on 288 logs, end score (published on all 288: 84.0 %) | 84.0 % | 91.4 % |
| Flower miner on 288 logs, end score (published on all 288: 0.0 %) | 0.0 % | 0.0 % |

Alignment check: on 5760 traces of 576 discovered models, the tree aligner and pm4py's A* differ on 0. Models aligned with pm4py instead (a label twice): 0.

## End scores (cost rule, the main score)

| Miner | Logs | End score (%) | P (%) | N (%) | Discovery (s) | Alignments (s) | Not aligned |
|---|---|---|---|---|---|---|---|
| Trace | 288 | **84.0** | 78.2 | 91.1 | 0.0 | 0.4 | 0 |
| Flower | 288 | **0.0** | 0.0 | 100.0 | 0.0 | 0.0 | 0 |
| gnn_v3 | 288 | **50.6** | 40.3 | 78.3 | 17.3 | 0.1 | 0 |
| baseline | 288 | **51.9** | 42.3 | 81.9 | 25.3 | 0.2 | 0 |

Published on this data set (contest page, end score / P / N, %):

- Pyrrhus (winner 2024 and 2025): 91.80 / 91.70 / 91.92
- UiPath_PDC2025_config03: 89.04 / 86.47 / 92.46
- Trace (example miner): 84.00 / 78.20 / 91.10
- 2.b DisCoveRJS-Filtering-Violation-CF-26: 84.13 / 84.09 / 84.20
- Directly Follows (example miner): 49.50 / 36.70 / 89.00
- Flower (example miner): 0.00 / 0.00 / 100.00

## End scores (fitness rule)

| Miner | Logs | End score (%) | P (%) | N (%) | Discovery (s) | Alignments (s) | Not aligned |
|---|---|---|---|---|---|---|---|
| Trace | 288 | **91.4** | 90.1 | 92.8 | 0.0 | 0.4 | 0 |
| Flower | 288 | **0.0** | 0.0 | 100.0 | 0.0 | 0.0 | 0 |
| gnn_v3 | 288 | **76.2** | 73.4 | 79.5 | 17.3 | 0.1 | 0 |
| baseline | 288 | **78.8** | 75.7 | 82.4 | 25.3 | 0.2 | 0 |

## Logs the GNN never saw in training (cost rule; 39 of the 288 logs are in GNN/data/{v1,v2b,v2b2,v3d}/runs.csv and left out)

| Miner | Logs | End score (%) | P (%) | N (%) | Discovery (s) | Alignments (s) | Not aligned |
|---|---|---|---|---|---|---|---|
| Trace | 249 | **84.0** | 78.3 | 91.1 | 0.0 | 0.5 | 0 |
| Flower | 249 | **0.0** | 0.0 | 100.0 | 0.0 | 0.0 | 0 |
| gnn_v3 | 249 | **50.7** | 40.5 | 78.5 | 17.3 | 0.1 | 0 |
| baseline | 249 | **51.7** | 42.1 | 82.1 | 25.4 | 0.2 | 0 |

## By log type and model feature (cost rule, end score %)

| Group | Logs | Trace | Flower | gnn_v3 | baseline |
|---|---|---|---|---|---|
| clean (00) | 96 | 85.5 | 0.0 | 51.5 | 51.9 |
| noisy (10) | 96 | 83.2 | 0.0 | 50.8 | 52.4 |
| noisy, pre-classified (11) | 96 | 83.2 | 0.0 | 49.4 | 51.4 |
| A long-term dependencies = 0 | 144 | 80.4 | 0.0 | 50.5 | 52.3 |
| A long-term dependencies = 1 | 144 | 87.6 | 0.0 | 50.6 | 51.5 |
| B loops = 0 | 96 | 93.9 | 0.0 | 68.3 | 71.2 |
| B loops = 1 | 96 | 80.3 | 0.0 | 43.6 | 46.7 |
| B loops = 2 | 96 | 77.7 | 0.0 | 39.8 | 37.8 |
| C OR constructs = 0 | 144 | 85.4 | 0.0 | 43.2 | 41.4 |
| C OR constructs = 1 | 144 | 82.5 | 0.0 | 57.9 | 62.4 |
| D routing (invisible tasks) = 0 | 144 | 83.9 | 0.0 | 49.9 | 51.6 |
| D routing (invisible tasks) = 1 | 144 | 84.1 | 0.0 | 51.2 | 52.2 |
| E optional tasks = 0 | 144 | 87.6 | 0.0 | 56.3 | 59.0 |
| E optional tasks = 1 | 144 | 80.4 | 0.0 | 44.9 | 44.8 |
| F duplicate tasks = 0 | 144 | 86.6 | 0.0 | 56.9 | 56.7 |
| F duplicate tasks = 1 | 144 | 81.3 | 0.0 | 44.2 | 47.1 |

## Paired differences (F, cost rule, over the logs both have)

| B - A | Logs | Mean difference (points) | B better / worse | Wilcoxon p |
|---|---|---|---|---|
| baseline - gnn_v3 | 288 | +1.33 | 135 / 95 | 0.0419 |
| gnn_v3 - Trace | 288 | -33.42 | 8 / 280 | 1.85e-48 |
| baseline - Trace | 288 | -32.08 | 8 / 280 | 2.12e-48 |

