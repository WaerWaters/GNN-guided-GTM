# Benchmark of tuned settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | first_sample | first_population |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L_dedup | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | log_variants | dedup |
| L_dup | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | log_variants | duplicates |
| Lf_dedup | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | filtered | dedup |
| Lf_dup | 41 | 8 | 0 | 36 | 0.7467 | 0.6362 | 0.001649 | 0.9823 | 0.004784 | 0.0577 | filtered | duplicates |

## Paired tests against L_dedup (same log and seed, 60 s runs)

| Version | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|
| L_dup | f1 | -0.0057 | 220 | 0.044 |
| L_dup | precision | -0.0092 | 220 | 0.096 |
| L_dup | fitness | -0.0007 | 220 | 0.160 |
| L_dup | simplicity | +0.0015 | 220 | 0.572 |
| L_dup | generalization | -0.0005 | 220 | 0.279 |
| L_dup | full_objective | -0.1533 | 220 | 0.129 |
| Lf_dedup | f1 | -0.0017 | 220 | 0.460 |
| Lf_dedup | precision | +0.0001 | 220 | 0.445 |
| Lf_dedup | fitness | -0.0004 | 220 | 0.004 |
| Lf_dedup | simplicity | +0.0117 | 220 | 0.003 |
| Lf_dedup | generalization | +0.0047 | 220 | 0.011 |
| Lf_dedup | full_objective | +0.2038 | 220 | 0.292 |
| Lf_dup | f1 | +0.0040 | 220 | 0.903 |
| Lf_dup | precision | +0.0067 | 220 | 0.340 |
| Lf_dup | fitness | +0.0005 | 220 | 0.058 |
| Lf_dup | simplicity | +0.0121 | 220 | 0.000 |
| Lf_dup | generalization | +0.0031 | 220 | 0.074 |
| Lf_dup | full_objective | +0.3179 | 220 | 0.022 |

## Mean rank on mean F1 over 10 logs (1 = best)

- L_dedup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 2.30
- L_dup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 2.90
- Lf_dedup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 2.30
- Lf_dup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials: 2.50
- Friedman test over the logs: p = 0.696

## Variants kept per log

| Log | L_dedup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | L_dup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | Lf_dedup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | Lf_dup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |
|---|---|---|---|---|
| 2020-rfp | 16 | 16 | 16 | 16 |
| 2020-dd | 15 | 15 | 15 | 15 |
| 2013-op | 22 | 22 | 22 | 22 |
| 2020-ptc | 30 | 30 | 30 | 30 |
| RTF | 11 | 11 | 11 | 11 |
| 2020-id | 40 | 40 | 40 | 40 |
| 2020-pl | 48 | 48 | 48 | 48 |
| 2013-i | 23 | 23 | 23 | 23 |
| 2019 | 53 | 53 | 53 | 53 |
| 2017 | 84 | 84 | 84 | 84 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | L_dedup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | L_dup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | Lf_dedup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials | Lf_dup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 1000 trials |
|---|---|---|---|---|
| 2020-rfp | 18.1 / 22.9 | 18.1 / 22.9 | 2.0 / 39.0 | 2.0 / 39.0 |
| 2020-dd | 15.6 / 25.4 | 15.6 / 25.4 | 4.9 / 36.1 | 4.9 / 36.1 |
| 2013-op | 21.1 / 19.9 | 21.1 / 19.9 | 10.8 / 30.2 | 10.8 / 30.2 |
| 2020-ptc | 24.6 / 16.4 | 24.6 / 16.4 | 5.4 / 35.6 | 5.4 / 35.6 |
| RTF | 33.9 / 7.1 | 33.9 / 7.1 | 8.0 / 33.0 | 8.0 / 33.0 |
| 2020-id | 19.8 / 21.2 | 19.8 / 21.2 | 4.7 / 36.3 | 4.7 / 36.3 |
| 2020-pl | 35.8 / 5.2 | 35.8 / 5.2 | 3.7 / 37.3 | 3.7 / 37.3 |
| 2013-i | 7.7 / 33.3 | 7.7 / 33.3 | 4.4 / 36.6 | 4.4 / 36.6 |
| 2019 | 41.0 / 0.0 | 41.0 / 0.0 | 5.8 / 35.2 | 5.8 / 35.2 |
| 2017 | 40.6 / 0.4 | 40.6 / 0.4 | 13.5 / 27.5 | 13.5 / 27.5 |
