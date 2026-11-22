# Benchmark of BO settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_rate | random_creation_rate | tournament_rate | tournament_size | log_filtering | tournament_mutation_rate | crossover_probability | coverage | min_support | activity_floor | floor_mode |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_final | 59 | 0.0073 | 0.2614 | 0.7313 | 0.128 | 0.01424 | 0.6356 | 0.0093 | 0.9122 | 0.001307 | 0.0295 | activity_cases |
| A_ext | 50 | 0.4397 | 0.1202 | 0.4401 | 0.2002 | 0.01835 | 0.7247 | 0.6959 | 0.9895 | 0.001348 | 0.0133 | activity_cases |

## Paired tests against A_final (same log and seed, 60 s runs)

| Version | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|
| A_ext | f1 | -0.0077 | 110 | 0.779 |
| A_ext | precision | -0.0050 | 110 | 0.062 |
| A_ext | fitness | +0.0002 | 110 | 0.781 |
| A_ext | simplicity | +0.0080 | 110 | 0.308 |
| A_ext | generalization | +0.0039 | 110 | 0.141 |
| A_ext | objective | +0.4313 | 110 | 0.156 |

## Mean rank on mean F1 over 10 logs (1 = best)

- A_final: floor A, BO on 4 logs (with BPIC14_f), 500 trials: 1.50
- A_ext: floor A, BO on 4 logs (with BPIC14_f), 200 trials: 1.50

## Variants kept per log

| Log | A_final: floor A, BO on 4 logs (with BPIC14_f), 500 trials | A_ext: floor A, BO on 4 logs (with BPIC14_f), 200 trials |
|---|---|---|
| 2020-rfp | 16 | 28 |
| 2020-dd | 14 | 22 |
| 2013-op | 40 | 42 |
| 2020-ptc | 60 | 63 |
| RTF | 9 | 14 |
| 2020-id | 85 | 85 |
| 2020-pl | 99 | 99 |
| 2013-i | 60 | 56 |
| 2019 | 80 | 78 |
| 2017 | 76 | 60 |
