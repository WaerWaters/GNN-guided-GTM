# Budgeted tuning: baseline_full_fast (tests/smac/spaces/stagnation_gtm.json)

Our GTM (baseline_full_fast), runs scored at the stagnation stop (9 Dec 2026): the restricted space with population 20-100 and the stagnation limit 20-150.

1620 settings in 20 rounds, 24,760 runs, 3.92 h of 4 h; runs stop at the setting's stagnation limit or 60 s (69 at the time limit). Cost per log = (zero point - objective) / unit, clipped to +-3; negative = better (normalization.json). Seeds per stage: 1, 3, 9, 27.

## Check (11 new seeds on the tuning logs)

| Setting | Today's | Search seeds | Search cost | Check cost | Time (s) | Stopped by time |
|---|---|---|---|---|---|---|
| 100|0.3829|0|0.4|0.685908|0.3|0.00319922|0.884107|0.00299575|0.0951436|127 |  | 27 | -0.615 | -0.607 | 13.13 | 0 |
| 100|0.376946|0.0194076|0.438887|0.733524|0.3|0.00277954|0.884626|0.0030609|0.0970976|128 |  | 27 | -0.645 | -0.545 | 13.66 | 0 |
| 100|0.412959|0.0106195|0.417826|0.737757|0.3|0.00421613|0.881168|0.00289825|0.0917088|140 |  | 27 | -0.732 | -0.441 | 13.71 | 0 |
| 94|0.429644|0.0377001|0.4|0.618463|0.3|0.00193688|0.905668|0.00299583|0.097108|135 |  | 27 | -0.661 | -0.439 | 11.73 | 0 |
| 96|0.318733|0.0329432|0.4|0.740645|0.3|0.00307642|0.863293|0.00285826|0.0928304|133 |  | 27 | -0.673 | -0.404 | 14.37 | 1 |
| 41|0.195122|0|0.871795|0.7467|0.6362|0.001649|0.9823|0.004784|0.0577|50 | yes | 27 | +1.090 | +0.835 | 4.18 | 0 |

Chosen: a new setting. Check cost minus today's: -1.442 (Wilcoxon over 55 (seed, log) pairs: p = 4.66e-05). Objective on the full log per tuning log (chosen / today):

- 2013-cp: 95.602 / 95.5
- 2012: 93.867 / 93.798
- Sepsis: 94.915 / 93.721
- BPIC14_f: 92.554 / 87.888
- BPIC15_3f: 92.475 / 90.582

| Parameter | Chosen | Today | Range |
|---|---|---|---|
| population_size | 100 (near the edge) | 41 | 20-100 |
| elite_share | 0.3829 | 0.195122 | 0.05-0.5 |
| random_share | 0.0 (near the edge) | 0.0 | 0-0.3 |
| tournament_share | 0.4 (near the edge) | 0.871795 | 0.4-1 |
| tournament_mutation_rate | 0.685908 | 0.7467 | 0.4-1 |
| crossover_probability | 0.3 (near the edge) | 0.6362 | 0.3-1 |
| log_filtering | 0.00319922 | 0.001649 | 0.0005-0.03 log |
| coverage | 0.884107 | 0.9823 | 0.75-1 |
| min_support | 0.00299575 | 0.004784 | 0.002-0.01 |
| activity_floor | 0.0951436 (near the edge) | 0.0577 | 0-0.1 |
| stagnation_limit | 127 | 50 | 20-150 |

## Rounds

| Round | New settings | Best cost with 27 seeds so far |
|---|---|---|
| 0 | 81 | +0.068 |
| 1 | 81 | +0.022 |
| 2 | 81 | -0.067 |
| 3 | 81 | -0.407 |
| 4 | 81 | -0.479 |
| 5 | 81 | -0.661 |
| 6 | 81 | -0.661 |
| 7 | 81 | -0.661 |
| 8 | 81 | -0.661 |
| 9 | 81 | -0.661 |
| 10 | 81 | -0.661 |
| 11 | 81 | -0.661 |
| 12 | 81 | -0.732 |
| 13 | 81 | -0.732 |
| 14 | 81 | -0.732 |
| 15 | 81 | -0.732 |
| 16 | 81 | -0.732 |
| 17 | 81 | -0.732 |
| 18 | 81 | -0.732 |
| 19 | 81 | -0.732 |

Today's setting: +1.090 with 27 seeds.
