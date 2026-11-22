# Benchmark of BO settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_rate | random_creation_rate | tournament_rate | tournament_size | log_filtering | tournament_mutation_rate | crossover_probability | coverage | min_support | activity_floor | floor_mode |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_ext | 47 | 0.4839 | 0.1026 | 0.4135 | 0.2032 | 0.00829 | 0.6785 | 0.7302 | 0.8597 | 0.000718 | 0.0148 | activity_cases |
| F | 60 | 0.2741 | 0.135 | 0.5909 | 0.1696 | 0.07657 | 0.0616 | 0.2218 | 0.0 | 0.0 | 0.1071 | activity_only |
| G | 23 | 0.1781 | 0.3272 | 0.4948 | 0.28 | 0.00268 | 0.9353 | 0.9574 | 0.6791 | 0.000815 | 0.112 | activity_dial |

## Paired tests against A_ext (same log and seed, 60 s runs)

| Version | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|
| F | f1 | -0.0375 | 110 | 0.000 |
| F | precision | -0.0254 | 110 | 0.007 |
| F | fitness | -0.0349 | 110 | 0.139 |
| F | simplicity | -0.0094 | 110 | 0.005 |
| F | generalization | -0.0072 | 110 | 0.000 |
| F | objective | -0.6862 | 110 | 0.178 |
| G | f1 | -0.0175 | 110 | 0.000 |
| G | precision | -0.0208 | 110 | 0.006 |
| G | fitness | -0.0079 | 110 | 0.000 |
| G | simplicity | -0.0232 | 110 | 0.000 |
| G | generalization | -0.0198 | 110 | 0.004 |
| G | objective | -0.7552 | 110 | 0.001 |

## Mean rank on mean F1 over 10 logs (1 = best)

- A_ext: floor A, BO on 4 logs (with BPIC14_f), 200 trials: 1.60
- F: floor only (F), BO on 4 logs (with BPIC14_f), 200 trials: 2.00
- G: dial between floor and cap (G), BO on 4 logs (with BPIC14_f), 200 trials: 2.40
- Friedman test over the logs: p = 0.202

## Variants kept per log

| Log | A_ext: floor A, BO on 4 logs (with BPIC14_f), 200 trials | F: floor only (F), BO on 4 logs (with BPIC14_f), 200 trials | G: dial between floor and cap (G), BO on 4 logs (with BPIC14_f), 200 trials |
|---|---|---|---|
| 2020-rfp | 14 | 13 | 15 |
| 2020-dd | 11 | 12 | 13 |
| 2013-op | 22 | 2 | 10 |
| 2020-ptc | 35 | 16 | 27 |
| RTF | 7 | 5 | 7 |
| 2020-id | 125 | 19 | 44 |
| 2020-pl | 138 | 37 | 65 |
| 2013-i | 100 | 4 | 19 |
| 2019 | 108 | 49 | 61 |
| 2017 | 115 | 230 | 271 |
