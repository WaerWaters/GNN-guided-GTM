# Floor test, both rounds (each version with its own BO settings)

Versions without _ext: BO on the paper's 3 logs; with _ext: BO on 4 logs (with BPIC14_f). The studies of A-D on the paper's logs ran 5 seeds per trial, all others 3.

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_rate | random_creation_rate | tournament_rate | tournament_size | log_filtering | tournament_mutation_rate | crossover_probability | coverage | min_support | activity_floor | floor_mode |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_ext | 50 | 0.4397 | 0.1202 | 0.4401 | 0.2002 | 0.01835 | 0.7247 | 0.6959 | 0.9895 | 0.001348 | 0.0133 | activity_cases |
| A | 48 | 0.1191 | 0.382 | 0.4989 | 0.2991 | 0.01128 | 0.499 | 0.3363 | 0.8765 | 0.001127 | 0.011 | activity_cases |
| B | 33 | 0.3913 | 0.0181 | 0.5907 | 0.2864 | 0.07121 | 0.9438 | 0.1278 | 0.0021 | 0.001899 | 0.0458 | activity_variants |
| C | 48 | 0.467 | 0.1246 | 0.4085 | 0.2567 | 0.0927 | 0.0945 | 0.6706 | 0.9511 | 0.005039 | 0.474 | cases |
| D | 33 | 0.3702 | 0.0527 | 0.5771 | 0.1475 | 0.00617 | 0.5964 | 0.7057 | 0.5605 | 2.5e-05 | 0.0455 | variants |
| E | 46 | 0.1659 | 0.2089 | 0.6251 | 0.2948 | 0.04144 | 0.9156 | 0.0426 | 0.8875 | 0.007586 | 0.0 | none |
| B_ext | 31 | 0.3816 | 0.0065 | 0.6119 | 0.2908 | 0.00347 | 0.7481 | 0.0208 | 0.458 | 0.000439 | 0.0261 | activity_variants |
| C_ext | 34 | 0.121 | 0.0931 | 0.7859 | 0.1626 | 0.09176 | 0.67 | 0.554 | 0.9206 | 0.009023 | 0.6301 | cases |
| D_ext | 28 | 0.5099 | 0.0244 | 0.4657 | 0.153 | 0.03407 | 0.857 | 0.2941 | 0.7105 | 0.000453 | 0.0817 | variants |
| E_ext | 52 | 0.3838 | 0.1224 | 0.4938 | 0.1187 | 0.01852 | 0.9228 | 0.9517 | 0.7629 | 0.001349 | 0.0 | none |

## Paired tests against A_ext (same log and seed, 60 s runs)

| Version | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|
| A | f1 | +0.0059 | 110 | 0.134 |
| A | precision | +0.0075 | 110 | 0.899 |
| A | fitness | -0.0012 | 110 | 0.388 |
| A | simplicity | +0.0139 | 110 | 0.070 |
| A | generalization | +0.0001 | 110 | 0.894 |
| A | objective | +0.1518 | 110 | 0.996 |
| B | f1 | -0.0152 | 110 | 0.059 |
| B | precision | -0.0173 | 110 | 0.525 |
| B | fitness | -0.0106 | 110 | 0.008 |
| B | simplicity | +0.0106 | 110 | 0.126 |
| B | generalization | -0.0108 | 110 | 0.001 |
| B | objective | -1.3709 | 110 | 0.963 |
| C | f1 | -0.0126 | 110 | 0.000 |
| C | precision | -0.0114 | 110 | 0.816 |
| C | fitness | -0.0132 | 110 | 0.000 |
| C | simplicity | -0.0093 | 110 | 0.055 |
| C | generalization | -0.0178 | 110 | 0.000 |
| C | objective | -1.0482 | 110 | 0.006 |
| D | f1 | -0.0470 | 110 | 0.000 |
| D | precision | -0.0583 | 110 | 0.001 |
| D | fitness | -0.0145 | 110 | 0.002 |
| D | simplicity | +0.0131 | 110 | 0.030 |
| D | generalization | -0.0118 | 110 | 0.001 |
| D | objective | -2.1891 | 110 | 0.261 |
| E | f1 | -0.0435 | 110 | 0.000 |
| E | precision | -0.0552 | 110 | 0.000 |
| E | fitness | -0.0049 | 110 | 0.000 |
| E | simplicity | +0.0027 | 110 | 0.456 |
| E | generalization | -0.0099 | 110 | 0.003 |
| E | objective | -0.4143 | 110 | 0.161 |
| B_ext | f1 | -0.0154 | 110 | 0.000 |
| B_ext | precision | -0.0177 | 110 | 0.129 |
| B_ext | fitness | -0.0063 | 110 | 0.000 |
| B_ext | simplicity | +0.0011 | 110 | 0.889 |
| B_ext | generalization | -0.0123 | 110 | 0.003 |
| B_ext | objective | -0.4327 | 110 | 0.274 |
| C_ext | f1 | -0.0741 | 110 | 0.000 |
| C_ext | precision | -0.0804 | 110 | 0.012 |
| C_ext | fitness | -0.0057 | 110 | 0.019 |
| C_ext | simplicity | -0.0124 | 110 | 0.075 |
| C_ext | generalization | -0.0194 | 110 | 0.000 |
| C_ext | objective | -2.5643 | 110 | 0.002 |
| D_ext | f1 | -0.0355 | 110 | 0.001 |
| D_ext | precision | -0.0452 | 110 | 0.117 |
| D_ext | fitness | -0.0102 | 110 | 0.000 |
| D_ext | simplicity | +0.0083 | 110 | 0.189 |
| D_ext | generalization | -0.0097 | 110 | 0.045 |
| D_ext | objective | -2.1502 | 110 | 0.053 |
| E_ext | f1 | +0.0011 | 110 | 0.013 |
| E_ext | precision | +0.0068 | 110 | 0.796 |
| E_ext | fitness | -0.0058 | 110 | 0.000 |
| E_ext | simplicity | -0.0035 | 110 | 0.554 |
| E_ext | generalization | -0.0054 | 110 | 0.056 |
| E_ext | objective | +0.1564 | 110 | 0.717 |

## Mean rank on mean F1 over 10 logs (1 = best)

- A_ext: activity floor (cases), BO on 4 logs: 4.50
- A: activity floor (cases), BO on the paper's 3 logs: 5.10
- B: activity floor (variants), BO on the paper's 3 logs: 4.70
- C: case floor, BO on the paper's 3 logs: 5.10
- D: variant floor, BO on the paper's 3 logs: 6.50
- E: no floor, BO on the paper's 3 logs: 6.40
- B_ext: activity floor (variants), BO on 4 logs: 5.80
- C_ext: case floor, BO on 4 logs: 5.40
- D_ext: variant floor, BO on 4 logs: 6.00
- E_ext: no floor, BO on 4 logs: 5.50
- Friedman test over the logs: p = 0.876

## Variants kept per log

| Log | A_ext: activity floor (cases), BO on 4 logs | A: activity floor (cases), BO on the paper's 3 logs | B: activity floor (variants), BO on the paper's 3 logs | C: case floor, BO on the paper's 3 logs | D: variant floor, BO on the paper's 3 logs | E: no floor, BO on the paper's 3 logs | B_ext: activity floor (variants), BO on 4 logs | C_ext: case floor, BO on 4 logs | D_ext: variant floor, BO on 4 logs | E_ext: no floor, BO on 4 logs |
|---|---|---|---|---|---|---|---|---|---|---|
| 2020-rfp | 28 | 14 | 16 | 16 | 14 | 15 | 12 | 16 | 16 | 13 |
| 2020-dd | 22 | 11 | 13 | 13 | 10 | 10 | 10 | 12 | 13 | 9 |
| 2013-op | 42 | 27 | 9 | 19 | 5 | 14 | 7 | 14 | 9 | 10 |
| 2020-ptc | 63 | 42 | 25 | 30 | 21 | 26 | 21 | 26 | 28 | 23 |
| RTF | 14 | 7 | 18 | 10 | 13 | 8 | 14 | 9 | 19 | 6 |
| 2020-id | 85 | 93 | 66 | 39 | 44 | 28 | 42 | 30 | 70 | 60 |
| 2020-pl | 99 | 118 | 128 | 45 | 84 | 40 | 92 | 68 | 135 | 99 |
| 2013-i | 56 | 63 | 80 | 22 | 70 | 15 | 49 | 23 | 125 | 56 |
| 2019 | 78 | 82 | 742 | 44 | 553 | 37 | 436 | 35 | 985 | 50 |
| 2017 | 60 | 69 | 1142 | 833 | 2084 | 14 | 677 | 4275 | 1305 | 54 |
