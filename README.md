# 🧬 GNN-guided GTM

Our version of the **Genetic Tree Miner (GTM)**, a genetic algorithm that discovers a process tree (and its Petri
net) from an event log. It is the baseline of a master thesis on guiding GTM's mutations with a graph neural network.

The code builds on the original GTM of Axelsen, Kowalski, Nygård and Srba,
[*GTM: An Enhanced Genetic Algorithm for Process Discovery*](https://github.com/jaxels20/genetic-tree-miner)
(MIT license, see `LICENSE`). What our version changes:

- **Variant filtering.** The population is evaluated on a filtered log of unique traces: the most frequent ones until
  they cover **Coverage** of all cases, each covering at least **MinSupport** of all cases, plus, for every activity,
  its most frequent traces until they cover at least **ActivityFloor** of the cases containing it.
- **The first population** is made by the inductive miner, run **PopulationSize** times, each time on a small sample
  of the filtered log (the sample's size is the **InitialSamplingRate**). The miner often gives the same tree from
  different samples; such repeats stay in the population but are evaluated only once.
- **Every population after the first is a set.** No two trees of a population are the same model (same canonical
  form).
  - Each generation starts with **EliteCount** best trees and **RandomCount** random trees; tournaments of
    **TournamentSize** trees fill the rest. A child is the crossover of the two best trees of its tournament with
    **CrossoverProbability**, then mutated with **MutationProbability**; otherwise it is a mutation of the best one.
    A child that is the same model as the best parent or as a tree already in the new population is not added,
    and the next tournament is held (one try per tournament). A generation also ends at the time limit.
- **Fixes in the process tree.** The validity check of trees with silent (tau) children, and no limit of 20 nodes.
- **Hyperparameters** tuned with SMAC3 (below).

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
│   ├── FastTokenBasedReplay/     # C++ token-based replay (fitness and precision), installed with pip
│   └── gnn/                  # mutations as actions, mutation choosers, the mutation recorder
├── tests/                    # tuning, validation, benchmark and convergence scripts, and their results
└── GNN/                      # the GNN: training logs and training data (see GNN/README.md)
    └── GNN_training/event_logs/  # event logs (not in git; see Datasets)
```

## 🔧 Installation

1. Clone the repository and create an environment (Python 3.11 or newer; the scripts in `tests/` need it):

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

`best_parameters.csv` holds the hyperparameters `GTM.py` uses. They were tuned with SMAC3 (`tests/smac/tune.py
--space restricted`; results in `tests/smac/results_lv_restricted`): 1000 trials of one setting with one seed on 5
logs (2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f; none of them a benchmark log), 60 s runs, racing up to 6 seeds,
then the best settings checked with 11 new seeds. Of three studies (the full search space, this restricted one and
another restricted one) this setting was best on the validation logs and in the convergence test and tied on the
benchmark (`tests/final/results_*_lv`, `tests/convergence/results_convergence_lv`).

The tuning ran with an earlier first population (samples of the variants of the whole log, repeats replaced by
mutations). With this setting, four first populations were then compared (`tests/final/results_benchmark_first_population`,
`tests/convergence/results_convergence_first_population`; 10 benchmark logs × 22 seeds): samples of the filtered log
with repeats kept (the current version) reached the highest full-log objective in the convergence test (+0.20 over
the tuned version, p < 0.0001) and on the benchmark (+0.32, p 0.02), with the same F1, and its first generation is
ready in 1.3 s instead of 4.2 s on average (2019: 2 s instead of 13 s). Keeping or replacing the repeats made no
significant difference.

| Hyperparameter | Search space | Value |
|---|---|---|
| PopulationSize | 25–50 | 41 |
| EliteCount | 5–50 % of PopulationSize | 8 |
| RandomCount | 0–30 % of (PopulationSize − EliteCount) | 0 |
| TournamentSize | 2 + 40–100 % of (PopulationSize − 2) | 36 |
| MutationProbability | 40–100 % | 74.67 % |
| CrossoverProbability | 30–100 % | 63.62 % |
| Coverage | 75–100 % | 98.23 % |
| MinSupport | 0.2–1 % | 0.4784 % |
| ActivityFloor | 0–10 % | 5.77 % |
| InitialSamplingRate (`log_filtering`) | 0.05–3 % (log scale) | 0.1649 % |

The restricted ranges were set around the good runs of an earlier tuning; the full search space (PopulationSize
20–60, the shares 0–100 %, MutationProbability 1–100 %, CrossoverProbability and Coverage 0–100 %, MinSupport 0–1 %,
ActivityFloor 0–20 %, InitialSamplingRate 0–10 %) gave a clearly worse setting on the benchmark.

The objective is GTM's: 50 % fitness, 30 % precision, 10 % simplicity, 10 % refined simplicity (C++ replay on the
filtered log).

## 🧪 Tests

See [tests/README.md](tests/README.md): the tuning, validation, benchmark and convergence scripts, the event-log
statistics, unit tests, and the results of the experiments that led to this version.

## 📊 Datasets

The event logs are public (4TU Centre for Research Data, BPI Challenges; see
[tf-pm.org/resources/logs](https://www.tf-pm.org/resources/logs)). They are not in the repository because of their
size. The test scripts read them from `GNN/GNN_training/event_logs/` (or the folder given with `--logs-dir`):
`test/` for the benchmark logs and 2013-cp, 2012 and Sepsis, `bo_candidates/` for BPIC14_f and BPIC15_3f (tuning)
and the validation logs (BPIC15_1f, 2f, 4f, 5f as filtered by Augusto et al. 2019, Receipt, Hospital Billing).
The GNN's training logs are in `training/` (see [GNN/README.md](GNN/README.md)).

## 📜 License

MIT, see `LICENSE` (the license of the original GTM).
