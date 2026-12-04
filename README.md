# 🧬 GNN-guided GTM

Our version of the **Genetic Tree Miner (GTM)**, a genetic algorithm that discovers a process tree (and its Petri
net) from an event log, and **GNN v1** and **GNN v2**, graph neural networks that choose GTM's mutations instead of
picking them at random. All are part of a master thesis on guiding GTM's mutations with a graph neural network; this
state of the repository is the checkpoint `gnn-v2` (see [Checkpoints](#-checkpoints)).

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
├── GTM.py                    # command line entry point (--gnn, --gnn_details: the GNN chooses the mutations)
├── best_parameters.csv       # the hyperparameters GTM.py uses
├── requirements.txt
├── src/                      # the algorithm
│   ├── GeneticAlgorithm.py   # the main loop: filter, first population, generations until a stopping criterion
│   ├── Filtering.py          # variant filtering (coverage, min support, activity floor)
│   ├── Mutator.py            # one generation: elite and random trees, tournaments, crossover, mutations
│   ├── RandomTreeGenerator.py, Objective.py, ProcessTree.py, PetriNet.py, EventLog.py, ...
│   ├── FastTokenBasedReplay/     # C++ token-based replay (fitness and precision), installed with pip
│   └── gnn/                  # GNN-guided mutations: actions, details, input graph, forward pass, choosers, recorder
├── GNN/                      # the GNN: training pipeline, models of GNN v1 and v2, versions, results (GNN/README.md)
│   └── GNN_training/event_logs/  # event logs (not in git; see Datasets)
└── tests/                    # tuning, benchmark and convergence scripts, the GTM paper's code, unit tests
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

With GNN v1 choosing the mutations (NumPy only, no PyTorch needed; temperature and exploration share default to
GNN v1's 0.1 and 0.1):

```bash
python GTM.py --log_path path/to/log.xes --output_path model.pnml --gnn GNN/models/v1_tree/weights.npz
```

With GNN v2 (its action model, and its detail model for the details of moves and removals; both with temperature
and exploration share 0.1 by default). Numba (in `requirements.txt`) compiles the GNN code; without it the same
choices run in plain NumPy, slower:

```bash
python GTM.py --log_path path/to/log.xes --output_path model.pnml --gnn GNN/models/v1d_tree/weights.npz \
    --gnn_details GNN/models/v2b2/weights.npz
```

## 🧠 GNN v1

GTM picks every mutation (its type and place) at random. GNN v1 reads the tree that is about to be mutated together
with the filtered log, scores every allowed mutation, and GTM samples one from those scores
(p(a) = 0.9 softmax(s(a) / 0.1) + 0.1 / |A|). It was trained on recorded GTM runs on training logs only (none of
them a validation or benchmark log). Results on the 10 benchmark logs, 22 seeds each, paired by log and seed:

- **Our GTM converges about twice as fast with the GNN, to the same quality.** A run reaches 95 % of its own
  improvement in 6.8 s instead of 12.2 s (+5.6 objective points after 10 generations), but at 60 s both end at the
  same objective (difference 0.00, p 0.60; benchmark F1 +0.002, p 0.59), and with the stagnation stop the runs end
  22 % sooner (`GNN/results/phase5_*`). About 60 % of the speed-up comes from the GNN's scores themselves
  (`GNN/results/phase6_control`).
- **In the GTM paper's own GTM**, which has not converged by 60 s on the large logs, the same model raises the mean
  benchmark F1 from 0.896 to 0.970 (`GNN/results/original_vs_ours_*`).
- Retuning GTM's hyperparameters with the GNN failed twice, so GNN v1 runs with the baseline's hyperparameters
  (`GNN/versions/gnn_tree_t01`).

Details: [GNN/README.md](GNN/README.md).

## 🧠 GNN v2

GNN v1 chooses a mutation's type and place, but a move's or a removal's details (where the block goes, at which
position, in which shape) stay random, and on the trees GTM gets stuck on those details are what matters: at the last
generation a fully chosen mutation improves 64 % of the best trees, today's random details 7 %
(`GNN/results/headroom`). GNN v2 (`GNN/versions/gnn_v2b2`) adds a **detail model** (`GNN/models/v2b2`) that chooses
them, and an **action model** (`GNN/models/v1d_tree`, GNN v1's model and recipe) trained on labels with those
chosen details. Both were trained on training logs only and chosen on the validation logs. Against GNN v1 on the 6
validation logs (22 seeds, paired by log and seed):

- **It converges faster still**: 95 % of a run's improvement in 8.5 s instead of 14.9 s, +3.7 objective points at
  10 s, +0.5 at 60 s (`GNN/results/v2b2_convergence`).
- **Slightly better models**: F1 +0.008 (p 0.001) with the stagnation stop, F1 >= 0.95 in 95 % of the runs instead
  of 82 %, and the runs stop sooner (`GNN/results/v2b2_validation`).
- Two candidates were rejected: more data for GNN v1's model (v2a: better offline, slower in GTM) and labels judged on
  the full log instead of the filtered one (v2b2c: no gain). GNN v2 has not been run on the benchmark logs yet.

Details: [GNN/README.md](GNN/README.md#gnn-v2).

## ⚙️ Hyperparameters

`best_parameters.csv` holds the hyperparameters `GTM.py` uses. They were tuned with SMAC3 (`tests/smac/tune.py
--space restricted`; results in `tests/smac/results_lv_restricted`): 1000 trials of one setting with one seed on 5
logs (2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f; none of them a benchmark log), 60 s runs, racing up to 6 seeds,
then the best settings checked with 11 new seeds. Of three studies (the full search space, this restricted one and
another restricted one) this setting was best on the validation logs and in the convergence test and tied on the
benchmark (those studies and comparisons are in the git history before the tag `gnn-v1`).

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

See [tests/README.md](tests/README.md): the tuning, validation, benchmark and convergence scripts, the GTM paper's
published code, the event-log statistics and the unit tests (`python -m pytest tests`).

## 🏷️ Checkpoints

| Tag / commit | State |
|---|---|
| `gnn-v2` | This state: the baseline GTM, GNN v1 and GNN v2, with every result of GNN v2's tests; the rejected candidates' code removed from the tree |
| `gnn-v2~1` | The GNN v2 work before the cleanup: every script, version and model as it was run (GNN v2a, GNN v2b2c) |
| `gnn-v1` | The baseline GTM and GNN v1, with the results they rest on; earlier experiments removed from the tree |
| `gnn-v1~1` | The GNN v1 work before its cleanup: every experiment as it was run (phase 4 versions, both failed tunings with the GNN, the seed repeats of the models, all earlier result folders) |
| `84d15d2` | The final baseline GTM, before the GNN |
| `b7ef616` | The previous baseline (A_ext) |

`git checkout gnn-v2~1 -- <path>` (or `gnn-v1~1`) brings back a removed file or folder.

## 📊 Datasets

The event logs are public (4TU Centre for Research Data, BPI Challenges; see
[tf-pm.org/resources/logs](https://www.tf-pm.org/resources/logs)). They are not in the repository because of their
size. The test scripts read them from `GNN/GNN_training/event_logs/` (or the folder given with `--logs-dir`):
`test/` for the benchmark logs and 2013-cp, 2012 and Sepsis, `bo_candidates/` for BPIC14_f and BPIC15_3f (tuning)
and the validation logs (BPIC15_1f, 2f, 4f, 5f as filtered by Augusto et al. 2019, Receipt, Hospital Billing).
The GNN's training logs are in `training/` (see [GNN/README.md](GNN/README.md)).

## 📜 License

MIT, see `LICENSE` (the license of the original GTM).
