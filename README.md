# 🧬 GNN-guided GTM

Our version of the **Genetic Tree Miner (GTM)**, a genetic algorithm that discovers a process tree (and its Petri
net) from an event log, and **GNN v3** (with its predecessors GNN v1 and v2), graph neural networks that choose GTM's
mutations instead of picking them at random. All are part of a master thesis on guiding GTM's mutations with a graph
neural network. This state of the repository is cleaned up for the final steps (10 Dec 2026): the code of ideas that
were tried and dropped is removed, and every result is kept (see [Checkpoints](#-checkpoints)).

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
- **The final choice on the full log.** The run returns the champion that is best on the full log (`final_selection`
  full; see [GNN v3](#gnn-v3)).
- **A faster, exact evaluation** ([Direct evaluation](#-direct-evaluation), [Fast replay](#-fast-replay)).
- **Hyperparameters** tuned with SMAC3, then with a budgeted tuner (below).

## 📂 Project structure

```
├── GTM.py                    # command line entry point (--gnn, --gnn_details: the GNN chooses the mutations)
├── best_parameters.csv       # the hyperparameters GTM.py uses
├── requirements.txt
├── src/                      # the algorithm
│   ├── GeneticAlgorithm.py   # the main loop: filter, first population, generations until a stopping criterion
│   ├── Filtering.py          # variant filtering (coverage, min support, activity floor)
│   ├── Mutator.py            # one generation: elite and random trees, tournaments, crossover, mutations
│   ├── MutationCount.py      # mutations per mutated child (GNN v3: two)
│   ├── TreeNet.py            # a tree's Petri net built straight from the tree (the direct / fast evaluation)
│   ├── RandomTreeGenerator.py, Objective.py, ProcessTree.py, PetriNet.py, EventLog.py, ...
│   ├── FastTokenBasedReplay/     # C++ token-based replay (fitness and precision), installed with pip
│   ├── FastReplay/           # the same replay on numbered nets, 10-40x faster, same scores (evaluation fast); pip
│   └── gnn/                  # GNN-guided mutations: actions, details, input graph, forward pass, choosers, recorder
├── GNN/                      # the GNN: training pipeline, models, versions, results (GNN/README.md)
│   └── GNN_training/event_logs/  # event logs (not in git; see Datasets)
├── PDC/                      # results of our miners scored as in the Process Discovery Contest (PDC/README.md)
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
4. Build and install FastReplay the same way (the replay of `evaluation` fast; see [its README](src/FastReplay/README.md)):

   ```bash
   pip install ./src/FastReplay
   ```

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

With GNN v3 (the action model, the detail model for the details of moves and removals, two mutations per mutated
child with the second-step detail model, the final choice on the full log and the fast evaluation; temperature and
exploration share 0.1 by default). Numba (in `requirements.txt`) compiles the GNN code; without it the same choices
run in plain NumPy, slower:

```bash
python GTM.py --log_path path/to/log.xes --output_path model.pnml --gnn GNN/models/v1d_tree/weights.npz \
    --gnn_details GNN/models/v2b2/weights.npz --mutation_count 2 --gnn_step GNN/models/v1d_tree/weights.npz \
    --gnn_step_details GNN/models/v3d/weights.npz --final_selection full --evaluation fast
```

The same with `--parameters GNN/versions/gnn_v3_fast/best_parameters_bo.csv` (a version's file holds its chooser
columns; `src/utils.hyperparameters_from_row`).

`--evaluation direct` (or a column `evaluation` = `direct` in the parameters file) builds each tree's Petri net for the
replay and its simplicity terms straight from the tree ([src/TreeNet.py](src/TreeNet.py)) instead of through pm4py:
the same net, and a 1.2-2x faster evaluation (see [Direct evaluation](#-direct-evaluation)). `--evaluation fast` (or
`evaluation` = `fast`) replays that net with our own replay ([src/FastReplay](src/FastReplay/README.md)): the same
scores to the last bit, and runs 2-10x faster (see [Fast replay](#-fast-replay)).

## ⚡ Direct evaluation

Evaluating trees is most of a run's time (65-87 % on the validation logs), and a quarter to a half of each evaluation
was Python converting the tree: tree → pm4py process tree → pm4py Petri net (with pm4py's reduction of silent
transitions) → our PetriNet (a deep copy) → the C++ replay's net, plus pm4py's arc-degree simplicity.
[src/TreeNet.py](src/TreeNet.py) builds the same net with plain lists, following pm4py's construction and reduction
step by step, and hands it to the replay directly. Same places, transitions and arcs as pm4py's net for every tree
(a structural fingerprint; [tests/test_tree_net.py](tests/test_tree_net.py)); `GTM_EVAL_CHECK=1` evaluates every
tree both ways during a run and counts the differences. Locally the Python part of an evaluation fell 4-5x and a whole
evaluation 1.2-2x (Receipt 2.25 → 1.13 ms, HospBilling 2.42 → 1.35 ms, BPIC15_4f 13.7 → 9.7 ms, BPIC15_2f 31 → 24 ms):
17-75 % more generations in the same time.

The replay's score of some nets depends on the order of their places and transitions (ties between silent
transitions). pm4py keeps a net's places and transitions in sets hashed by memory address, so the usual path gives
such a tree one of several scores at random, a different one from call to call (0-19 % of a run's trees, most on
BPIC15_2f; spread median 0.01-0.05 points, up to 1.2). The direct path always gives the same one of them (no bias
seen: above and below the usual path's median equally often). Otherwise the scores are the same to the last bit.
Test against the usual path (`GNN/results/direct_*`): 1.4-1.6x more generations per second on the validation logs;
GNN v3's results unchanged, reached sooner (stagnation-stop runs 19 % shorter).

Step 2, a GNN surrogate that predicts a child's worth before it is evaluated, was tried and dropped: GNN v3 leaves it
little to find (`GNN/results/surrogate_offline.md`; details:
[GNN/README.md](GNN/README.md#surrogate-which-children-are-worth-evaluating-step-2-of-cheaper-evaluation)).

## 🚀 Fast replay

With the direct evaluation the C++ replay was still 44-80 % of a run (7 Dec 2026, validation logs). Profiled on trees
from real runs, nearly all of its time was overhead in how it stores the net: names as strings, every lookup a scan
with string compares, the whole net copied for each try to enable a transition with silent transitions (about 52,000
CPU instructions per event on BPIC15_2f). [src/FastReplay](src/FastReplay/README.md) runs the same algorithm, step by
step and in the same order, on numbered places and transitions, and keeps everything the scores depend on (the order
of the silent paths' search, the place-name order of the candidate sequences, the caps, the prefixes of the precision,
...). The scores are the same to the last bit (6,696 trees from real runs on their filtered logs and the full logs,
random trees, `tests/test_fast_replay.py`; `GTM_REPLAY_CHECK=1` compares both on every tree of a run), and a run from
the same seed makes the same generations and returns the same tree. The replay is 10-40x faster; whole runs without a
time limit took 2.0-4.2x less time with GNN v3 and 3.6-10x less with the baseline + A (Receipt, HospBilling, BPIC15_4f,
BPIC15_2f). Versions: `GNN/versions/baseline_full_fast`, `gnn_v3_fast`.

The first population (9 Dec 2026): after that the inductive miner was 94-97 % of a run's start-up (the start-up 22 % of
our GTM's runs on the benchmark, 30 % with GNN v3; 5 s of 12 s on 2020-pl). With the tuned sampling rate each sample
is one random trace plus, for every activity it misses, the first trace that has it, so a run's 41 samples hold only
about 20-30 different ones. [src/RandomTreeGenerator.py](src/RandomTreeGenerator.py) keeps the miner's tree per sample
(the miner draws no random numbers, so a run's draws do not change) and gives pm4py's miner a faster search for its
transitive relations (`fast_transitive_relations`, the same sets as networkx's). The same trees and random state
(35 first populations on 7 logs; 12 whole runs with the same seed: the same generations and tree), 1.6-2.4x faster
first populations (`tests/test_first_population.py`).

## 🧬 Changes to the mutations (tried, not used)

GTM's four mutations (operator swap, leaf move, subtree removal, loop addition) leave some models out of reach: no
mutation makes a part skippable (XOR(x, τ)), a loop is only ever put around a single activity, a swap shuffles the
children, and a moved leaf always goes to the end of its new parent. Five changes were tried as options of GTM's random
choice (8-9 Dec 2026): `optional` (XOR(x, τ) of any node), `subtree_loop` (loops of blocks), `keep_order` (the swap
keeps the order), `reorder` (two neighbouring children of a sequence swap places) and `move_position` (a moved leaf
goes to a random position), and an adaptive type choice by Thompson sampling. With GTM's random choice (two jobs, 22
seeds each, validation logs; `GNN/results/mutations_validation*`, `mutations2_validation*`) the order changes gave
+1.00 on the full-log objective (p .025), all five +0.64 (p .024), optional parts and loops of blocks +0.23 (n.s.);
almost all of it on BPIC15_2f. On 155 best trees of GNN v3 runs (`GNN/results/mutations_headroom`) a new type made a
model no old mutation makes on 50 % of the early trees, but on only 3 of the 107 later trees and never where no old
mutation improves. So GTM and the GNN keep GTM's four types and its uniform type choice; the options were removed in
the cleanup of 10 Dec 2026.

pm4py's metrics in the result tables ([tests/bayesian_optimization/bo_common.py](tests/bayesian_optimization/bo_common.py),
8 Dec 2026): fitness and generalization now come from one token replay (pm4py replayed the log once for each), and
`replay_metrics` can spread the log's variants over processes, each replayed by pm4py's own code, so the numbers do
not change (a 335-node BPIC15_2f tree: 381 s of replay, the slowest variant 22 s). The ordering problem above also hit
these metrics: pm4py's token replay depends on the order of the net's objects in sets and on the silent transitions'
names, which pm4py's conversion picks at random, so the same tree could get a different fitness from one evaluation to
the next (on Receipt up to 0.06 for random trees with many τ; the runs' trees checked there got the same numbers as
before). The metrics now use a net whose names and order come from its structure (`pm4py_net`): the same tree always
gets the same numbers, in any process (`tests/test_parallel_replay.py`). The test scripts also stop a run that does
not end: its search after 30 minutes without a time limit (`GeneticAlgorithm.run(max_seconds=...)`), and its process
past 16 GB or past its time (`tests/README.md`, safety limits; `tests/test_run_limits.py`).

## 🔎 Local search when a run is stuck (not used)

Built on 9 Dec 2026 and dropped before its full test: when the stagnation limit was reached, the run would climb from
its best tree through every single mutation (each with every way of making it) while that gained more than 0.05, and
go on if that improved the tree. It would cover up that the GNN does not find the improving mutations near the end of
a run. First runs on Receipt and BPIC15_1f: 5 of 9 runs of our GTM ended with a better tree on the full log (up to
+1.6), at 1-14 s more per run. The code was removed in the cleanup of 10 Dec 2026.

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
  the full log instead of the filtered one (v2b2c: no gain).

On the 10 benchmark logs (the test set, first run after the choice; 22 seeds, one job with the baseline and GNN v1;
`GNN/results/v2_benchmark`, `v2_convergence`):

- **Fastest of the three**: 95 % of a run's improvement in 4.8 s (GNN v1 7.0 s, baseline 12.0 s); against GNN v1
  +1.35 objective points at 10 s and still +0.25 at 60 s (p 0.005).
- **Best final models on average**: mean F1 0.977 with the stagnation stop (GNN v1 0.974, baseline 0.970; against the
  baseline +0.007, p 0.052), full-log objective +0.28 against both (p <= 0.009), F1 >= 0.95 in 86 % of the runs
  (78 % and 80 %), and the runs stop sooner (12.6 s against 15.6 and 22.0 s). The gain comes from the hardest logs
  (2020-id F1 0.969 against 0.954 and 0.907; 2017); on 2013-op it is worse (F1 -0.009 against GNN v1): its trees
  are better on the filtered log and worse on the full log.
- The two models take 4-5 % of a run's time on these logs (GNN v1: 2 %).

Details: [GNN/README.md](GNN/README.md#gnn-v2).

### GNN v3

GNN v3 (`GNN/versions/gnn_v3`) keeps GNN v2's models and changes how GTM uses them, three steps chosen one at a time
on the validation logs: the run returns the champion that is best on the full log instead of the best tree on the
filtered log (A, a change to GTM), every mutated child gets **two mutations** in a row instead of one, and the second
mutation's details are chosen by a **second-step detail model** (`GNN/models/v3d`) trained to make the child beat its
parent. On the 6 validation logs, against GNN v2 + A: always two mutations +0.20 to +0.23 objective points at 60 s in
three runs; the second-step detail model on top +0.15 at 60 s and F1 +0.0023 in a confirmation run on new seeds.
On the 10 benchmark logs (the test set, first run after the choice; 22 seeds, one job with the baseline, GNN v2 and
each step; `GNN/results/v3_benchmark`, `v3_convergence`):

- **Best final models**: mean F1 0.983 with the stagnation stop (GNN v2 0.977, baseline 0.973; against GNN v2 +0.006,
  against the baseline +0.010, both p < 0.001), F1 >= 0.95 in 98 % of the runs (85 % and 79 %), full-log objective
  +0.58 against GNN v2 and +0.74 against the baseline (p < 0.001), +0.56 objective points at 60 s against GNN v2.
- **Most of it comes from A**, the final choice on the full log (F1 +0.005, ends the full-log drops: 29 runs of the
  baseline and 26 of GNN v2, 1 of GNN v3); always two mutations adds a little (+0.13 at 60 s, p < 0.001); the
  second-step detail model, confirmed on the validation logs, adds nothing measurable on the test set.
- 95 % of a run's improvement in 5.3 s (GNN v2 4.6 s, baseline 12.4 s): A as first built cost time on the largest
  logs (~7 s for its first judgement on the full log of 2019, up to 12 s reserved for the final choice). The GNN takes
  8.7 % of a run's time (GNN v2 4 %).

**A with a time budget** (since 5 Dec 2026, `final_selection` full): A now keeps 2.5 % of the time limit (1.5 s of
60 s), judges nothing during the run, judges the champions at the end while the budget lasts, and skips the check
when setting up the full log alone takes more than half the budget (2017 and 2019, where A gained nothing). In a
second run on the benchmark logs (`GNN/results/v3_budget_*`; not a first run
on the test set, since the change came from the first run's times), GNN v3 with the budgeted A is as good as with the
first A (F1 -0.0002, p 0.95; +0.03 objective points at 60 s, n.s.) and faster: +2.06 points at 10 s (no pause after
the first generation), 95 % of a run's improvement in 4.7 s instead of 6.2 s, runs with the stagnation stop 14.9 s
instead of 19.1 s on average (2017: 44.5 s instead of 60.9 s; 2019: 22.3 s instead of 46.8 s). Against GNN v2: F1
+0.006, +0.50 objective points at 60 s; against the baseline: F1 +0.009, +0.87 (all p < 0.001).

**The final comparison** (set up 6 Dec 2026; run again 7 Dec with the direct evaluation, then with the fast one): the
GTM paper's published GTM against ours, each with and without GNN v3, on the benchmark and the convergence test
(`tests/final/run_final_original_v3.py` → `GNN/results/final_original_fast_*`, each also with `_no_limit`). Our GTM is
the baseline + A with the fast evaluation (`baseline_full_fast`), our GTM with the GNN is GNN v3 with it
(`gnn_v3_fast`); the paper's GTM keeps its own evaluation code, and with the GNN it gets GNN v3's models, two mutations
and the second-step detail model, but not A or the fast evaluation, which are changes to GTM. `--evaluation direct` /
`usual` run the second / first job again (`baseline_full_direct`, `gnn_v3_direct` → `GNN/results/final_original_direct_*`;
`baseline_full`, `gnn_v3` → `GNN/results/final_original_*`).

Details: [GNN/README.md](GNN/README.md#gnn-v3).

## 🧠 The stuck model (no gain, not used)

Tested on UCloud (9 Dec 2026), no gain worth keeping: a separate pair of models (action + detail, fine-tuned from GNN
v3's first-step models on the trees where GNN v3's runs are stuck) that chose a child's first mutation while a run had
gone 10 generations without improvement. Near the end of a run GNN v3 ranks the improving mutations about as low as
chance, although an old mutation still improves 42 % of the trees where its runs stopped; the stuck model did not
change that enough. Its code was removed in the cleanup of 10 Dec 2026 (GNN/README.md, "The stuck model").

## ⚙️ Hyperparameters

`best_parameters.csv` holds the hyperparameters `GTM.py` uses. They were tuned with SMAC3 (`tests/smac/tune.py
--space restricted`, in the git history; results in `tests/smac/results_lv_restricted`): 1000 trials of one setting with one seed on 5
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

The final tuning (9 Dec 2026, `tests/final/run_tuning.py`): two retunings with the GNN (2-3 Dec, SMAC and a first
successive halving) lost to this setting, because one seed per setting was as noisy as the spread between settings.
Runs are now 5-10x faster, so [tests/smac/tune_budget.py](tests/smac/tune_budget.py) gives the settings that look good
many seeds: rounds of 81 new settings (round 0: today's setting and Sobol points; later two thirds from a random
forest fitted on every (setting, seed) cost, one third at random), successive halving over 1, 3, 9 and 27 seeds on
the 5 tuning logs, today's setting always included, within a time budget; then the best 5 and today's setting with 11
new seeds. Runs are scored at their stagnation stop, with the GTM paper's 60 s timeout as a cap (else longer runs
would always win). A first tuning in the restricted space above with PopulationSize 20-100 and the stagnation limit
20-150 searched (`tests/smac/spaces/stagnation_gtm.json`, 4 h, `tests/smac/results_budget_gtm`) pinned
PopulationSize, TournamentSize, crossover and the activity floor at their range edges, and PopulationSize and the
stagnation limit helped only by making runs longer. So our GTM (`baseline_full_fast`) and GNN v3 (`gnn_v3_fast`) are
tuned separately, 6 h each, in a wide space (`tests/smac/spaces/wide_gtm.json`: every share and probability 0-1,
PopulationSize 20-200, the minimum support 0.0001-1 and the first population's sampling rate 0.0001-0.1, both log),
with the stagnation limit fixed at 50 (not a hyperparameter); GNN v3's also searches the GNN's temperature 0.01-1 and
exploration share 0-1, for the action choice and for the detail models' choice (`wide_gnn.json`). A tuned setting
(`tests/smac/results_wide_gtm`, `results_wide_gnn`) replaces today's only if it is better on the validation logs
(`GNN/results/tuning_validation`). A parameters file can carry its own
`stagnation_limit` column: `GTM.py` uses it unless `--stagnation_limit` is given (else 50), and the test scripts use a
version's own instead of `--stagnation-limit`.

## 🏆 Process Discovery Contest

[PDC/README.md](PDC/README.md): our miners on the PDC 2025 data set, scored the way the contest scores a discovered
model, next to the contest's published results (winner 91.8 %, the Trace example miner 84.0 %), to judge whether
GNN-guided GTM could compete in PDC 2027. Not pursued (6 Dec 2026); its results are kept, its code was removed in the
cleanup of 10 Dec 2026.

## 🧪 Tests

See [tests/README.md](tests/README.md): the tuning, validation, benchmark and convergence scripts, the GTM paper's
published code, the event-log statistics and the unit tests (`python -m pytest tests`).

## 🏷️ Checkpoints

| Tag / commit | State |
|---|---|
| (this commit) | The cleanup of 10 Dec 2026: our GTM, GNN v3 and the final tuning, with every result; the code of the ideas tried and dropped since `gnn-v2` removed (scripts, versions, options in `src/`). Runs of GTM and GNN v3 are unchanged (same seed, same run). A copy of the repository just before the cleanup, with that code, is kept outside git (`backup_before_cleanup_2026-12-10.zip`) |
| `gnn-v2` | The state: the baseline GTM, GNN v1 and GNN v2, with every result of GNN v2's tests; the rejected candidates' code removed from the tree |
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
