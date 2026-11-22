# Capped coverage vs the rate rule

## Table runs (60 s), paired by log and seed
- f1: rates minus capped +0.0087 over 110 pairs (p = 0.004)
- precision: rates minus capped +0.0082 over 110 pairs (p = 0.414)
- fitness: rates minus capped +0.0064 over 110 pairs (p = 0.013)
- simplicity: rates minus capped -0.0057 over 110 pairs (p = 0.159)
- generalization: rates minus capped +0.0012 over 110 pairs (p = 0.601)
- f1: rates_loose minus capped -0.0008 over 110 pairs (p = 0.370)
- precision: rates_loose minus capped -0.0055 over 110 pairs (p = 0.149)
- fitness: rates_loose minus capped +0.0021 over 110 pairs (p = 0.879)
- simplicity: rates_loose minus capped +0.0084 over 110 pairs (p = 0.087)
- generalization: rates_loose minus capped -0.0021 over 110 pairs (p = 0.904)

## Convergence (best objective on each version's own filtered log; not directly comparable)
- generation 25: rates minus capped -0.2361 over 143 pairs (p = 0.446)
- generation 50: rates minus capped -0.0317 over 143 pairs (p = 0.803)
- generation 100: rates minus capped -0.0336 over 143 pairs (p = 0.871)
- generation 299: rates minus capped -0.2842 over 143 pairs (p = 0.040)
- generation 25: rates_loose minus capped +0.2518 over 143 pairs (p = 0.584)
- generation 50: rates_loose minus capped +0.3899 over 143 pairs (p = 0.140)
- generation 100: rates_loose minus capped -0.0156 over 143 pairs (p = 0.570)
- generation 299: rates_loose minus capped -0.2080 over 143 pairs (p = 0.168)

## Variants kept per log

| Log | Capped coverage | Rate rule (0.9 / 0.0005 / 0.05) | Rate rule, looser (0.9 / 0.0002 / 0.1) |
|---|---|---|---|
| 2020-rfp | 15 | 15 | 15 |
| 2020-dd | 14 | 14 | 14 |
| 2013-op | 35 | 35 | 35 |
| 2013-cp | 47 | 47 | 47 |
| 2020-ptc | 53 | 53 | 53 |
| RTF | 8 | 8 | 8 |
| 2020-id | 203 | 157 | 203 |
| Sepsis | 419 | 741 | 741 |
| 2020-pl | 638 | 195 | 393 |
| 2013-i | 644 | 152 | 296 |
| 2012 | 978 | 201 | 518 |
| 2019 | 244 | 127 | 218 |
| 2017 | 267 | 195 | 532 |

## Mutation attempts per child (all runs)
- Capped coverage: 1.39 attempts per child on average, most in one child 17
- Rate rule (0.9 / 0.0005 / 0.05): 1.38 attempts per child on average, most in one child 30
- Rate rule, looser (0.9 / 0.0002 / 0.1): 1.39 attempts per child on average, most in one child 25
