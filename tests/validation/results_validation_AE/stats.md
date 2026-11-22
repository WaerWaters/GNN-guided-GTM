# Validation of BO settings on logs outside the BO and the benchmark

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_rate | random_creation_rate | tournament_rate | tournament_size | log_filtering | tournament_mutation_rate | crossover_probability | coverage | min_support | activity_floor | floor_mode |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_ext | 50 | 0.4397 | 0.1202 | 0.4401 | 0.2002 | 0.01835 | 0.7247 | 0.6959 | 0.9895 | 0.001348 | 0.0133 | activity_cases |
| E_ext | 52 | 0.3838 | 0.1224 | 0.4938 | 0.1187 | 0.01852 | 0.9228 | 0.9517 | 0.7629 | 0.001349 | 0.0 | none |
| E | 46 | 0.1659 | 0.2089 | 0.6251 | 0.2948 | 0.04144 | 0.9156 | 0.0426 | 0.8875 | 0.007586 | 0.0 | none |

## Paired tests against A_ext (same log and seed, 60 s runs)

| Version | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|
| E_ext | f1 | -0.0095 | 77 | 0.027 |
| E_ext | precision | -0.0048 | 77 | 0.119 |
| E_ext | fitness | -0.0207 | 77 | 0.000 |
| E_ext | simplicity | -0.0007 | 77 | 0.813 |
| E_ext | generalization | -0.0051 | 77 | 0.038 |
| E_ext | objective | -0.7730 | 77 | 0.024 |
| E | f1 | +0.0074 | 77 | 0.041 |
| E | precision | -0.0166 | 77 | 0.331 |
| E | fitness | +0.0469 | 77 | 0.000 |
| E | simplicity | -0.0892 | 77 | 0.000 |
| E | generalization | -0.0050 | 77 | 0.086 |
| E | objective | +3.7698 | 77 | 0.000 |

## Mean rank on mean F1 over 7 logs (1 = best)

- A_ext: floor A, BO on 4 logs (with BPIC14_f): 2.00
- E_ext: no floor, BO on 4 logs (with BPIC14_f): 2.29
- E: no floor, BO on the paper's 3 logs: 1.71
- Friedman test over the logs: p = 0.565

## Variants kept per log

| Log | A_ext: floor A, BO on 4 logs (with BPIC14_f) | E_ext: no floor, BO on 4 logs (with BPIC14_f) | E: no floor, BO on the paper's 3 logs |
|---|---|---|---|
| BPIC15_1f | 100 | 91 | 17 |
| BPIC15_2f | 413 | 259 | 13 |
| BPIC15_3f | 178 | 178 | 11 |
| BPIC15_4f | 150 | 150 | 18 |
| BPIC15_5f | 92 | 92 | 20 |
| Receipt | 34 | 13 | 18 |
| HospBilling | 32 | 12 | 15 |
