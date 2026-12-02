# Benchmark of BO settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_rate | random_creation_rate | tournament_rate | tournament_size | log_filtering | tournament_mutation_rate | crossover_probability | coverage | min_support | activity_floor |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A_ext | 47 | 0.4839 | 0.1026 | 0.4135 | 0.2032 | 0.00829 | 0.6785 | 0.7302 | 0.8597 | 0.000718 | 0.0148 |
| A_dedup | 47 | 0.4839 | 0.1026 | 0.4135 | 0.2032 | 0.00829 | 0.6785 | 0.7302 | 0.8597 | 0.000718 | 0.0148 |

## Paired tests against A_ext (same log and seed, 60 s runs)

| Version | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|
| A_dedup | f1 | -0.0028 | 110 | 0.370 |
| A_dedup | precision | -0.0041 | 110 | 0.227 |
| A_dedup | fitness | -0.0014 | 110 | 0.713 |
| A_dedup | simplicity | +0.0068 | 110 | 0.224 |
| A_dedup | generalization | +0.0028 | 110 | 0.118 |
| A_dedup | full_objective | -0.2856 | 110 | 0.225 |

## Mean rank on mean F1 over 10 logs (1 = best)

- A_ext: BO on unknown logs (code tests/baselines/A_ext): 1.40
- A_dedup: BO on unknown logs: 1.60

## Variants kept per log

| Log | A_ext: BO on unknown logs (code tests/baselines/A_ext) | A_dedup: BO on unknown logs |
|---|---|---|
| 2020-rfp | 14 | 14 |
| 2020-dd | 11 | 11 |
| 2013-op | 22 | 22 |
| 2020-ptc | 35 | 35 |
| RTF | 7 | 7 |
| 2020-id | 125 | 125 |
| 2020-pl | 138 | 138 |
| 2013-i | 100 | 100 |
| 2019 | 108 | 108 |
| 2017 | 115 | 115 |
