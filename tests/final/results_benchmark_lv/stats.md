# Benchmark of BO settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | first_population | first_sample |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| full | 60 | 10 | 8 | 21 | 0.9418 | 0.5516 | 0.0007692 | 0.9472 | 0.005181 | 0.117 | dedup | log_variants |
| restricted | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | dedup | log_variants |
| custom | 45 | 3 | 0 | 23 | 0.7262 | 0.2584 | 0.0005548 | 0.8133 | 0.005683 | 0.0579 | dedup | log_variants |

## Paired tests against full (same log and seed, 60 s runs)

| Version | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|
| restricted | f1 | +0.0104 | 219 | 0.002 |
| restricted | precision | +0.0134 | 219 | 0.066 |
| restricted | fitness | +0.0033 | 219 | 0.002 |
| restricted | simplicity | -0.0074 | 219 | 0.054 |
| restricted | generalization | +0.0019 | 219 | 0.127 |
| restricted | full_objective | +0.8301 | 219 | 0.000 |
| custom | f1 | +0.0131 | 218 | 0.005 |
| custom | precision | +0.0164 | 218 | 0.099 |
| custom | fitness | +0.0019 | 218 | 0.010 |
| custom | simplicity | -0.0116 | 218 | 0.002 |
| custom | generalization | +0.0026 | 218 | 0.064 |
| custom | full_objective | +0.7670 | 218 | 0.001 |

## Mean rank on mean F1 over 10 logs (1 = best)

- full: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 2.30
- restricted: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 1.90
- custom: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 1.80
- Friedman test over the logs: p = 0.497

## Variants kept per log

| Log | full: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | restricted: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | custom: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |
|---|---|---|---|
| 2020-rfp | 16 | 16 | 14 |
| 2020-dd | 15 | 15 | 13 |
| 2013-op | 19 | 22 | 15 |
| 2020-ptc | 30 | 30 | 29 |
| RTF | 10 | 11 | 6 |
| 2020-id | 37 | 40 | 36 |
| 2020-pl | 54 | 48 | 43 |
| 2013-i | 20 | 23 | 18 |
| 2019 | 71 | 53 | 52 |
| 2017 | 271 | 84 | 83 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | full: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | restricted: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | custom: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |
|---|---|---|---|
| 2020-rfp | 23.2 / 36.8 | 18.1 / 22.9 | 19.6 / 25.4 |
| 2020-dd | 19.2 / 40.8 | 15.6 / 25.4 | 16.4 / 28.6 |
| 2013-op | 25.3 / 34.7 | 21.1 / 19.9 | 22.1 / 22.9 |
| 2020-ptc | 33.1 / 26.9 | 24.6 / 16.4 | 26.2 / 18.8 |
| RTF | 46.5 / 13.5 | 33.9 / 7.1 | 36.6 / 8.4 |
| 2020-id | 26.1 / 33.9 | 19.8 / 21.2 | 21.0 / 24.0 |
| 2020-pl | 34.3 / 25.7 | 35.8 / 5.2 | 26.8 / 18.2 |
| 2013-i | 10.7 / 49.3 | 7.7 / 33.3 | 9.8 / 35.2 |
| 2019 | 60.0 / 0.0 | 41.0 / 0.0 | 45.0 / 0.0 |
| 2017 | 59.2 / 0.8 | 40.6 / 0.4 | 44.3 / 0.7 |
