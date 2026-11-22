# Kinds of floor (each with its own BO settings)

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_rate | random_creation_rate | tournament_rate | tournament_size | log_filtering | tournament_mutation_rate | crossover_probability | coverage | min_support | activity_floor | floor_mode |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 50 | 0.4397 | 0.1202 | 0.4401 | 0.2002 | 0.01835 | 0.7247 | 0.6959 | 0.9895 | 0.001348 | 0.0133 | activity_cases |
| B | 31 | 0.3816 | 0.0065 | 0.6119 | 0.2908 | 0.00347 | 0.7481 | 0.0208 | 0.458 | 0.000439 | 0.0261 | activity_variants |
| C | 34 | 0.121 | 0.0931 | 0.7859 | 0.1626 | 0.09176 | 0.67 | 0.554 | 0.9206 | 0.009023 | 0.6301 | cases |
| D | 28 | 0.5099 | 0.0244 | 0.4657 | 0.153 | 0.03407 | 0.857 | 0.2941 | 0.7105 | 0.000453 | 0.0817 | variants |
| E | 52 | 0.3838 | 0.1224 | 0.4938 | 0.1187 | 0.01852 | 0.9228 | 0.9517 | 0.7629 | 0.001349 | 0.0 | none |

## Paired tests against A (same log and seed, 60 s runs)

| Version | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|
| B | f1 | -0.0154 | 110 | 0.000 |
| B | precision | -0.0177 | 110 | 0.129 |
| B | fitness | -0.0063 | 110 | 0.000 |
| B | simplicity | +0.0011 | 110 | 0.889 |
| B | generalization | -0.0123 | 110 | 0.003 |
| B | objective | -0.4327 | 110 | 0.274 |
| C | f1 | -0.0741 | 110 | 0.000 |
| C | precision | -0.0804 | 110 | 0.012 |
| C | fitness | -0.0057 | 110 | 0.019 |
| C | simplicity | -0.0124 | 110 | 0.075 |
| C | generalization | -0.0194 | 110 | 0.000 |
| C | objective | -2.5643 | 110 | 0.002 |
| D | f1 | -0.0355 | 110 | 0.001 |
| D | precision | -0.0452 | 110 | 0.117 |
| D | fitness | -0.0102 | 110 | 0.000 |
| D | simplicity | +0.0083 | 110 | 0.189 |
| D | generalization | -0.0097 | 110 | 0.045 |
| D | objective | -2.1502 | 110 | 0.053 |
| E | f1 | +0.0011 | 110 | 0.013 |
| E | precision | +0.0068 | 110 | 0.796 |
| E | fitness | -0.0058 | 110 | 0.000 |
| E | simplicity | -0.0035 | 110 | 0.554 |
| E | generalization | -0.0054 | 110 | 0.056 |
| E | objective | +0.1564 | 110 | 0.717 |

## Mean rank on mean F1 over 10 logs (1 = best)

- A: activity floor (cases): 2.50
- B: activity floor (variants): 3.20
- C: case floor: 3.10
- D: variant floor: 3.30
- E: no floor: 2.90
- Friedman test over the logs: p = 0.809

## Variants kept per log

| Log | A: activity floor (cases) | B: activity floor (variants) | C: case floor | D: variant floor | E: no floor |
|---|---|---|---|---|---|
| 2020-rfp | 28 | 12 | 16 | 16 | 13 |
| 2020-dd | 22 | 10 | 12 | 13 | 9 |
| 2013-op | 42 | 7 | 14 | 9 | 10 |
| 2020-ptc | 63 | 21 | 26 | 28 | 23 |
| RTF | 14 | 14 | 9 | 19 | 6 |
| 2020-id | 85 | 42 | 30 | 70 | 60 |
| 2020-pl | 99 | 92 | 68 | 135 | 99 |
| 2013-i | 56 | 49 | 23 | 125 | 56 |
| 2019 | 78 | 436 | 35 | 985 | 50 |
| 2017 | 60 | 677 | 4275 | 1305 | 54 |
