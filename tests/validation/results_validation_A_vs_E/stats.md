# Validation of BO settings on logs outside the BO and the benchmark

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_rate | random_creation_rate | tournament_rate | tournament_size | log_filtering | tournament_mutation_rate | crossover_probability | coverage | min_support | activity_floor | floor_mode |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_ext | 50 | 0.4397 | 0.1202 | 0.4401 | 0.2002 | 0.01835 | 0.7247 | 0.6959 | 0.9895 | 0.001348 | 0.0133 | activity_cases |
| A | 48 | 0.1191 | 0.382 | 0.4989 | 0.2991 | 0.01128 | 0.499 | 0.3363 | 0.8765 | 0.001127 | 0.011 | activity_cases |
| E_ext | 52 | 0.3838 | 0.1224 | 0.4938 | 0.1187 | 0.01852 | 0.9228 | 0.9517 | 0.7629 | 0.001349 | 0.0 | none |

## Paired tests against A_ext (same log and seed, 60 s runs)

| Version | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|
| A | f1 | -0.0278 | 77 | 0.044 |
| A | precision | -0.0307 | 77 | 0.077 |
| A | fitness | -0.0155 | 77 | 0.001 |
| A | simplicity | +0.0146 | 77 | 0.095 |
| A | generalization | +0.0022 | 77 | 0.143 |
| A | objective | -1.0652 | 77 | 0.010 |
| E_ext | f1 | -0.0026 | 77 | 0.306 |
| E_ext | precision | +0.0174 | 77 | 0.668 |
| E_ext | fitness | -0.0268 | 77 | 0.000 |
| E_ext | simplicity | -0.0074 | 77 | 0.359 |
| E_ext | generalization | -0.0103 | 77 | 0.019 |
| E_ext | objective | -0.4449 | 77 | 0.246 |

## Mean rank on mean F1 over 7 logs (1 = best)

- A_ext: floor A, BO on 4 logs (with BPIC14_f): 1.71
- A: floor A, BO on the paper's 3 logs: 2.43
- E_ext: no floor, BO on 4 logs (with BPIC14_f): 1.86
- Friedman test over the logs: p = 0.368

## Variants kept per log

| Log | A_ext: floor A, BO on 4 logs (with BPIC14_f) | A: floor A, BO on the paper's 3 logs | E_ext: no floor, BO on 4 logs (with BPIC14_f) |
|---|---|---|---|
| BPIC15_1f | 100 | 100 | 91 |
| BPIC15_2f | 413 | 336 | 259 |
| BPIC15_3f | 178 | 178 | 178 |
| BPIC15_4f | 150 | 345 | 150 |
| BPIC15_5f | 92 | 92 | 92 |
| Receipt | 34 | 17 | 13 |
| HospBilling | 32 | 17 | 12 |
