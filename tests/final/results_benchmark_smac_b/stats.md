# Benchmark of BO settings

## Settings used (best_parameters_bo.csv of each study)

| Version | population_size | elite_count | random_count | tournament_size | tournament_mutation_rate | crossover_probability | log_filtering | coverage | min_support | activity_floor | first_population | first_sample |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B_dedup | 54 | 15 | 3 | 10 | 0.3817 | 0.5215 | 0.005591 | 0.9953 | 0.002627 | 0.0894 | dedup | filtered |
| B_dup | 41 | 1 | 1 | 38 | 0.7963 | 0.3789 | 0.02059 | 0.8148 | 0.009778 | 0.1046 | duplicates | filtered |
| B_Lcases | 57 | 27 | 7 | 25 | 0.5368 | 0.8877 | 0.00764 | 0.8828 | 0.004103 | 0.0415 | dedup | log_cases |
| B_Lvariants | 38 | 10 | 8 | 32 | 0.5552 | 0.9004 | 0.002624 | 0.8965 | 0.004905 | 0.0436 | dedup | log_variants |

## Paired tests against B_dedup (same log and seed, 60 s runs)

| Version | Metric | Mean difference | Pairs | p (Wilcoxon) |
|---|---|---|---|---|
| B_dup | f1 | -0.0087 | 108 | 0.012 |
| B_dup | precision | -0.0141 | 108 | 0.088 |
| B_dup | fitness | -0.0006 | 108 | 0.498 |
| B_dup | simplicity | -0.0179 | 108 | 0.006 |
| B_dup | generalization | -0.0101 | 108 | 0.049 |
| B_dup | full_objective | -0.5490 | 108 | 0.002 |
| B_Lcases | f1 | -0.0764 | 108 | 0.000 |
| B_Lcases | precision | -0.1009 | 108 | 0.001 |
| B_Lcases | fitness | -0.0095 | 108 | 0.006 |
| B_Lcases | simplicity | -0.0041 | 108 | 0.672 |
| B_Lcases | generalization | -0.0067 | 108 | 0.036 |
| B_Lcases | full_objective | -3.6732 | 108 | 0.000 |
| B_Lvariants | f1 | +0.0000 | 109 | 0.003 |
| B_Lvariants | precision | +0.0024 | 109 | 0.546 |
| B_Lvariants | fitness | -0.0041 | 109 | 0.003 |
| B_Lvariants | simplicity | -0.0169 | 109 | 0.003 |
| B_Lvariants | generalization | -0.0119 | 109 | 0.443 |
| B_Lvariants | full_objective | -0.1573 | 109 | 0.001 |

## Mean rank on mean F1 over 10 logs (1 = best)

- B_dedup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs: 1.90
- B_dup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs: 2.70
- B_Lcases: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs: 3.10
- B_Lvariants: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs: 2.30
- Friedman test over the logs: p = 0.187

## Variants kept per log

| Log | B_dedup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs | B_dup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs | B_Lcases: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs | B_Lvariants: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs |
|---|---|---|---|---|
| 2020-rfp | 19 | 14 | 15 | 15 |
| 2020-dd | 19 | 13 | 13 | 14 |
| 2013-op | 30 | 12 | 22 | 19 |
| 2020-ptc | 36 | 24 | 32 | 30 |
| RTF | 13 | 6 | 7 | 8 |
| 2020-id | 58 | 26 | 43 | 40 |
| 2020-pl | 73 | 45 | 53 | 46 |
| 2013-i | 37 | 14 | 28 | 23 |
| 2019 | 73 | 58 | 51 | 50 |
| 2017 | 183 | 222 | 60 | 60 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | B_dedup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs | B_dup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs | B_Lcases: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs | B_Lvariants: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs |
|---|---|---|---|---|
| 2020-rfp | 3.8 / 50.2 | 2.0 / 39.0 | 41.5 / 15.5 | 17.7 / 20.3 |
| 2020-dd | 4.0 / 50.0 | 4.0 / 37.0 | 32.5 / 24.5 | 14.9 / 23.1 |
| 2013-op | 13.9 / 40.1 | 7.9 / 33.1 | 21.3 / 35.7 | 20.2 / 17.8 |
| 2020-ptc | 7.6 / 46.4 | 3.4 / 37.6 | 48.6 / 8.4 | 23.6 / 14.4 |
| RTF | 9.9 / 44.1 | 4.0 / 37.0 | 51.3 / 5.7 | 31.7 / 6.3 |
| 2020-id | 6.3 / 47.7 | 3.6 / 37.4 | 56.7 / 0.3 | 28.5 / 9.5 |
| 2020-pl | 5.3 / 48.7 | 4.9 / 36.1 | 56.9 / 0.1 | 37.7 / 0.3 |
| 2013-i | 5.7 / 48.3 | 2.9 / 38.1 | 5.5 / 51.5 | 7.1 / 30.9 |
| 2019 | 9.5 / 44.5 | 12.6 / 28.4 | 57.0 / 0.0 | 38.0 / 0.0 |
| 2017 | 22.8 / 31.2 | 39.1 / 1.9 | 56.9 / 0.1 | 37.5 / 0.5 |
