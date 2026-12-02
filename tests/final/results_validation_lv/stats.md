# Validation of BO settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | first_population | first_sample |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| full | 60 | 10 | 8 | 21 | 0.9418 | 0.5516 | 0.0007692 | 0.9472 | 0.005181 | 0.117 | dedup | log_variants |
| restricted | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | dedup | log_variants |
| custom | 45 | 3 | 0 | 23 | 0.7262 | 0.2584 | 0.0005548 | 0.8133 | 0.005683 | 0.0579 | dedup | log_variants |

## Paired tests against full (same log and seed, 60 s runs)

| Version | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|
| restricted | f1 | +0.0090 | 132 | 0.006 |
| restricted | precision | +0.0067 | 132 | 0.664 |
| restricted | fitness | +0.0090 | 132 | 0.000 |
| restricted | simplicity | -0.0449 | 132 | 0.000 |
| restricted | generalization | +0.0104 | 132 | 0.001 |
| restricted | full_objective | +1.4133 | 132 | 0.000 |
| custom | f1 | +0.0029 | 132 | 0.340 |
| custom | precision | +0.0012 | 132 | 0.385 |
| custom | fitness | +0.0053 | 132 | 0.008 |
| custom | simplicity | -0.0322 | 132 | 0.000 |
| custom | generalization | +0.0083 | 132 | 0.020 |
| custom | full_objective | +0.8477 | 132 | 0.015 |

## Mean rank on mean F1 over 6 logs (1 = best)

- full: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 2.33
- restricted: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 1.83
- custom: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 1.83
- Friedman test over the logs: p = 0.607

## Variants kept per log

| Log | full: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | restricted: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | custom: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |
|---|---|---|---|
| BPIC15_1f | 33 | 33 | 28 |
| BPIC15_2f | 35 | 27 | 27 |
| BPIC15_4f | 34 | 33 | 33 |
| BPIC15_5f | 37 | 31 | 29 |
| Receipt | 22 | 20 | 14 |
| HospBilling | 19 | 18 | 14 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | full: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | restricted: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | custom: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |
|---|---|---|---|
| BPIC15_1f | 40.1 / 19.9 | 29.8 / 11.2 | 32.3 / 12.7 |
| BPIC15_2f | 52.0 / 8.0 | 37.0 / 4.0 | 40.3 / 4.7 |
| BPIC15_4f | 54.2 / 5.8 | 38.4 / 2.6 | 41.6 / 3.4 |
| BPIC15_5f | 53.4 / 6.6 | 37.6 / 3.4 | 40.7 / 4.3 |
| Receipt | 14.9 / 45.1 | 12.2 / 28.8 | 13.0 / 32.0 |
| HospBilling | 46.1 / 13.9 | 40.4 / 0.6 | 36.8 / 8.2 |
