# 🧬 GNN-guided GTM

Our version of the **Genetic Tree Miner (GTM)**, a genetic algorithm that discovers a process tree (and its Petri
net) from an event log. It is the baseline of a master thesis on guiding GTM's mutations with a graph neural network.

The code builds on the original GTM of Axelsen, Kowalski, Nygård and Srba,
[*GTM: An Enhanced Genetic Algorithm for Process Discovery*](https://github.com/jaxels20/genetic-tree-miner)
(MIT license, see `LICENSE`). What our version changes:

- **Variant filtering.** The population is evaluated on a filtered log of unique traces: the most frequent ones until
  they cover **Coverage** of all cases, each covering at least **MinSupport** of all cases, plus, for every activity,
  its most frequent traces until they cover at least **ActivityFloor** of the cases containing it.
- **New children are new.** A child is made by crossover with **CrossoverProbability** (otherwise it is a copy of the
  best parent) and then mutated with **MutationProbability**; this is repeated on a copy of the same child until the
  result is a different model (by canonical form) from the best parent and from every tree already in the new
  population, or 100 attempts were made. The tournaments fill the population after the elite and random trees.
- **Fixes in the process tree.** The validity check of trees with silent (tau) children, and no limit of 20 nodes.
- **Hyperparameters** chosen by Bayesian optimization (below).

## 📂 Project structure

```
├── GTM.py                    # command line entry point
├── best_parameters.csv       # the hyperparameters GTM.py uses
├── requirements.txt
├── src/                      # the algorithm
│   ├── GeneticAlgorithm.py   # the main loop: filter, first population, generations until a stopping criterion
│   ├── Filtering.py          # variant filtering (coverage, min support, activity floor)
│   ├── Mutator.py            # one generation: elite and random trees, tournaments, crossover, mutations
│   ├── RandomTreeGenerator.py, Objective.py, ProcessTree.py, PetriNet.py, EventLog.py, ...
│   └── FastTokenBasedReplay/     # C++ token-based replay (fitness and precision), installed with pip
├── tests/                    # Bayesian optimization, validation and benchmark scripts, and their results
└── GNN/GNN_training/event_logs/  # event logs (not in git; see Datasets)
```

## 🔧 Installation

1. Clone the repository and create an environment:

   ```bash
   git clone https://github.com/WaerWaters/GNN-guided-GTM.git
   cd GNN-guided-GTM
   python3 -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Install graphviz (used for drawing models), e.g. `brew install graphviz` on Mac or `sudo apt install graphviz` on
   Linux.
3. Build and install FastTokenBasedReplay into the same environment (needs a C++17 compiler, on Windows the MSVC
   Build Tools; CMake and pybind11 are fetched automatically; see [its README](src/FastTokenBasedReplay/README.md)):

   ```bash
   pip install ./src/FastTokenBasedReplay
   ```

   Run this again after changing any file in `src/FastTokenBasedReplay`. The code imports the installed package
   (`import FastTokenBasedReplay`), not a file in `src/`.

## ▶️ Usage

Discover a model and save the Petri net as `.pnml` or as a drawing (`.pdf`):

```bash
python GTM.py --log_path path/to/log.xes --output_path model.pnml
python GTM.py --log_path path/to/log.xes --output_path model.pdf
```

A run stops after `--time_limit` seconds (default 60) or after `--stagnation_limit` generations without improvement
(default 50), whichever comes first. `--parameters other.csv` uses another hyperparameter file.

## ⚙️ Hyperparameters

`best_parameters.csv` holds our version's hyperparameters, chosen by Bayesian optimization (Optuna TPE, 200 trials,
3 seeds per log per trial, 60 s runs) on 2013-cp, 2012, Sepsis and BPIC14_f, then the best 16 trials rerun with 11
seeds (`tests/bayesian_optimization/results_bo_floor_A_extended`):

| Hyperparameter | Search space | Value |
|---|---|---|
| Population size | 20–60 | 47 |
| Elite trees | 0–1 of the population* | 0.4839 (22 trees) |
| Random trees | 0–1 of the population* | 0.1026 (4 trees) |
| (Tournament share) | 0–1 of the population* | 0.4135 |
| Tournament size | 10–30 % of the population | 0.2032 (9 trees) |
| Mutation probability | 1–100 % | 67.85 % |
| Crossover probability | 0–100 % | 73.02 % |
| Coverage | 0–100 % | 85.97 % |
| Min support | 0–1 % | 0.0718 % |
| Activity floor | 0–20 % | 1.48 % |
| Initial sampling rate (`log_filtering`) | 0–10 % | 0.829 % |

\* The three shares are sampled in [0, 1] each and scaled to sum to 1; the counts are rounded down. The tournaments
fill whatever the elite and random trees leave of the population.

The objective is GTM's: 50 % fitness, 30 % precision, 10 % simplicity, 10 % refined simplicity (C++ replay on the
filtered log).

## 🧪 Tests

See [tests/README.md](tests/README.md): the Bayesian optimization, the validation and benchmark scripts, unit tests,
and the results of the experiments that led to this version.

## 📊 Datasets

The event logs are public (4TU Centre for Research Data, BPI Challenges; see
[tf-pm.org/resources/logs](https://www.tf-pm.org/resources/logs)). They are not in the repository because of their
size. The test scripts read them from `GNN/GNN_training/event_logs/` (or the folder given with `--logs-dir`):
`test/` for the BO and benchmark logs, `bo_candidates/` for the validation logs (BPIC15_1f–5f and BPIC14_f as
filtered by Augusto et al. 2019, Receipt, Hospital Billing). The BO uses BPIC14_f as well, so put a copy of it next
to the BO logs, or pass that folder with `--logs-dir`.

## 📜 License

MIT, see `LICENSE` (the license of the original GTM).
