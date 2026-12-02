# Validation of BO settings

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
| B_dup | f1 | +0.0176 | 66 | 0.000 |
| B_dup | precision | +0.0113 | 66 | 0.204 |
| B_dup | fitness | +0.0218 | 66 | 0.000 |
| B_dup | simplicity | -0.0636 | 66 | 0.000 |
| B_dup | generalization | +0.0144 | 66 | 0.001 |
| B_dup | full_objective | +2.4109 | 66 | 0.000 |
| B_Lcases | f1 | +0.0122 | 66 | 0.246 |
| B_Lcases | precision | +0.0112 | 66 | 0.888 |
| B_Lcases | fitness | +0.0107 | 66 | 0.006 |
| B_Lcases | simplicity | -0.0344 | 66 | 0.012 |
| B_Lcases | generalization | +0.0049 | 66 | 0.146 |
| B_Lcases | full_objective | +1.1421 | 66 | 0.085 |
| B_Lvariants | f1 | -0.0110 | 66 | 0.643 |
| B_Lvariants | precision | -0.0342 | 66 | 0.190 |
| B_Lvariants | fitness | +0.0186 | 66 | 0.000 |
| B_Lvariants | simplicity | -0.0485 | 66 | 0.004 |
| B_Lvariants | generalization | +0.0013 | 66 | 0.434 |
| B_Lvariants | full_objective | +0.8135 | 66 | 0.308 |

## Mean rank on mean F1 over 6 logs (1 = best)

- B_dedup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs: 2.67
- B_dup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs: 1.50
- B_Lcases: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs: 2.00
- B_Lvariants: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs: 3.83
- Friedman test over the logs: p = 0.012

## Variants kept per log

| Log | B_dedup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs | B_dup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs | B_Lcases: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs | B_Lvariants: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs |
|---|---|---|---|---|
| BPIC15_1f | 62 | 22 | 39 | 33 |
| BPIC15_2f | 81 | 30 | 35 | 25 |
| BPIC15_4f | 77 | 17 | 48 | 33 |
| BPIC15_5f | 49 | 29 | 30 | 30 |
| Receipt | 26 | 17 | 18 | 19 |
| HospBilling | 22 | 16 | 17 | 17 |

## First population: different trees of the inductive miner / repeats among its runs (mean over the runs)

| Log | B_dedup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs | B_dup: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs | B_Lcases: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs | B_Lvariants: SMAC on 2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f, 3000 runs |
|---|---|---|---|---|
| BPIC15_1f | 21.5 / 32.5 | 8.3 / 32.7 | 56.5 / 0.5 | 27.6 / 10.4 |
| BPIC15_2f | 29.7 / 24.3 | 15.1 / 25.9 | 57.0 / 0.0 | 34.5 / 3.5 |
| BPIC15_4f | 34.3 / 19.7 | 12.9 / 28.1 | 57.0 / 0.0 | 35.5 / 2.5 |
| BPIC15_5f | 23.5 / 30.5 | 17.2 / 23.8 | 57.0 / 0.0 | 34.6 / 3.4 |
| Receipt | 6.9 / 47.1 | 4.8 / 36.2 | 38.6 / 18.4 | 11.3 / 26.7 |
| HospBilling | 8.3 / 45.7 | 5.8 / 35.2 | 56.8 / 0.2 | 37.8 / 0.2 |
