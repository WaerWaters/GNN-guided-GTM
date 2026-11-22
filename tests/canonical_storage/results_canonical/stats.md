# Trees stored as they are vs in canonical form

## Table runs (60 s), paired by log and seed
- f1: canonical minus current -0.0068 over 110 pairs (p = 0.069)
- precision: canonical minus current -0.0122 over 110 pairs (p = 0.409)
- fitness: canonical minus current +0.0006 over 110 pairs (p = 0.863)
- objective: canonical minus current -0.2181 over 110 pairs (p = 0.671)

## Convergence (best objective), paired by log and seed
- generation 25: canonical minus current -0.5094 over 143 pairs (p = 0.137)
- generation 50: canonical minus current +0.1925 over 143 pairs (p = 0.250)
- generation 100: canonical minus current +0.1562 over 143 pairs (p = 0.046)
- generation 299: canonical minus current -0.1470 over 143 pairs (p = 0.035)

## Mutation attempts per child (all runs)
- Trees stored as they are: 1.39 attempts per child on average, most in one child 17
- Trees stored in canonical form: 1.24 attempts per child on average, most in one child 16
