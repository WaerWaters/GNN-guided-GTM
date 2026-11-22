# Kinds of floor (each with its own BO settings)

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_rate | random_creation_rate | tournament_rate | tournament_size | log_filtering | tournament_mutation_rate | crossover_probability | coverage | min_support | activity_floor | floor_mode |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 48 | 0.1191 | 0.382 | 0.4989 | 0.2991 | 0.01128 | 0.499 | 0.3363 | 0.8765 | 0.001127 | 0.011 | activity_cases |
| B | 33 | 0.3913 | 0.0181 | 0.5907 | 0.2864 | 0.07121 | 0.9438 | 0.1278 | 0.0021 | 0.001899 | 0.0458 | activity_variants |
| C | 48 | 0.467 | 0.1246 | 0.4085 | 0.2567 | 0.0927 | 0.0945 | 0.6706 | 0.9511 | 0.005039 | 0.474 | cases |
| D | 33 | 0.3702 | 0.0527 | 0.5771 | 0.1475 | 0.00617 | 0.5964 | 0.7057 | 0.5605 | 2.5e-05 | 0.0455 | variants |

## Paired tests against A (same log and seed, 60 s runs)

| Version | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|
| B | f1 | -0.0211 | 110 | 0.132 |
| B | precision | -0.0248 | 110 | 0.815 |
| B | fitness | -0.0094 | 110 | 0.011 |
| B | simplicity | -0.0033 | 110 | 0.540 |
| B | generalization | -0.0109 | 110 | 0.000 |
| B | objective | -1.5227 | 110 | 0.985 |
| C | f1 | -0.0185 | 110 | 0.020 |
| C | precision | -0.0189 | 110 | 0.228 |
| C | fitness | -0.0120 | 110 | 0.001 |
| C | simplicity | -0.0232 | 110 | 0.001 |
| C | generalization | -0.0179 | 110 | 0.000 |
| C | objective | -1.2000 | 110 | 0.044 |
| D | f1 | -0.0529 | 110 | 0.000 |
| D | precision | -0.0657 | 110 | 0.000 |
| D | fitness | -0.0133 | 110 | 0.000 |
| D | simplicity | -0.0008 | 110 | 0.766 |
| D | generalization | -0.0119 | 110 | 0.001 |
| D | objective | -2.3410 | 110 | 0.046 |

## Mean rank on mean F1 over 10 logs (1 = best)

- A: activity floor (cases): 2.50
- B: activity floor (variants): 2.30
- C: case floor: 2.40
- D: variant floor: 2.80
- Friedman test over the logs: p = 0.840

## Variants kept per log

| Log | A: activity floor (cases) | B: activity floor (variants) | C: case floor | D: variant floor |
|---|---|---|---|---|
| 2020-rfp | 14 | 16 | 16 | 14 |
| 2020-dd | 11 | 13 | 13 | 10 |
| 2013-op | 27 | 9 | 19 | 5 |
| 2020-ptc | 42 | 25 | 30 | 21 |
| RTF | 7 | 18 | 10 | 13 |
| 2020-id | 93 | 66 | 39 | 44 |
| 2020-pl | 118 | 128 | 45 | 84 |
| 2013-i | 63 | 80 | 22 | 70 |
| 2019 | 82 | 742 | 44 | 553 |
| 2017 | 69 | 1142 | 833 | 2084 |
