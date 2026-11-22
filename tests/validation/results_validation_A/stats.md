# Validation of floor A: settings of the BO without BPIC14_f (old) and with it (new)

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_rate | random_creation_rate | tournament_rate | tournament_size | log_filtering | tournament_mutation_rate | crossover_probability | coverage | min_support | activity_floor | floor_mode |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| old | 48 | 0.1191 | 0.382 | 0.4989 | 0.2991 | 0.01128 | 0.499 | 0.3363 | 0.8765 | 0.001127 | 0.011 | activity_cases |
| new | 50 | 0.4397 | 0.1202 | 0.4401 | 0.2002 | 0.01835 | 0.7247 | 0.6959 | 0.9895 | 0.001348 | 0.0133 | activity_cases |

## Paired tests against old (same log and seed, 60 s runs)

| Version | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|
| new | f1 | +0.0506 | 77 | 0.001 |
| new | precision | +0.0699 | 77 | 0.001 |
| new | fitness | +0.0102 | 77 | 0.024 |
| new | simplicity | -0.0070 | 77 | 0.421 |
| new | generalization | +0.0048 | 77 | 0.261 |
| new | objective | +1.5885 | 77 | 0.001 |

## Mean rank on mean F1 over 7 logs (1 = best)

- A, BO without BPIC14_f (old): 1.71
- A, BO with BPIC14_f (new): 1.29

## Variants kept per log

| Log | A, BO without BPIC14_f (old) | A, BO with BPIC14_f (new) |
|---|---|---|
| BPIC15_1f | 100 | 100 |
| BPIC15_2f | 336 | 413 |
| BPIC15_3f | 178 | 178 |
| BPIC15_4f | 345 | 150 |
| BPIC15_5f | 92 | 92 |
| Receipt | 17 | 34 |
| HospBilling | 17 | 32 |
