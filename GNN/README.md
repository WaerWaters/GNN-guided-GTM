# GNN-guided mutations

GTM picks the type and the place of each mutation at random. The GNN is meant to pick them instead: from the tree
and the filtered event log L_f it scores every allowed mutation, and GTM samples from those scores. The plan, with
the phases and their gates, is in the project's plan document.

| Where | What |
|---|---|
| `src/gnn/actions.py` | the mutations as actions (type + node + operator for a swap), `allowed_actions(tree)`, `apply(...)` |
| `src/gnn/chooser.py` | who picks the mutation; `RandomChooser` is GTM's own random choice (the default, runs unchanged) |
| `src/gnn/recorder.py` | records every mutation of a run (tree before, action, child, outcome, objectives) |
| `src/gnn/serialize.py` | trees as nested lists of activity indexes, for the data files |
| `src/gnn/log_context.py` | the log side of the input graph: activity statistics and activity-to-activity edges of L_f |
| `src/gnn/graph.py` | the input graph of one tree: node features (incl. how each operator's children behave in L_f), action slots |
| `GNN/prepare_logs.py` | lists the training logs (`training/logs.csv`); converts CSV and gzipped XES to slim XES |
| `GNN/synthetic.py` | synthetic training logs from random process trees |
| `GNN/record.py` | phase 2: recording runs and labels, the GNN's training data |
| `GNN/dataset.py` | phase 3: recordings to labelled graphs (`GNN/data/<dataset>/graphs_f1/`) and batches |
| `GNN/model.py`, `GNN/train.py` | phase 3: the GNN (plain PyTorch) and its training, early stopping on the validation logs |
| `GNN/metrics.py`, `GNN/eval_offline.py` | phase 3: offline metrics, the baselines and the offline gate |
| `src/gnn/infer.py`, `GNN/export.py` | phase 4: the forward pass in NumPy (no PyTorch inside GTM) from exported weights |
| `src/gnn/chooser.py` (`GNNChooser`) | phase 4: samples mutations from the GNN's scores; batches, caches, falls back to random |
| `GNN/speed.py`, `GNN/tune_sampling.py` | phase 4: the GNN's time against a generation's; tau and eps on the validation logs |
| `GNN/versions/` | phase 4: GNN versions (hyperparameters + chooser columns) for the convergence and benchmark tests |
| `GNN/compare_models.py` | phase 3: trained GNNs over several training seeds (mean, spread, tree-by-tree difference) |
| `tests/final/run_final_gnn.py` | the final tuning with the GNN (tau and eps included) and the comparison with the old hyperparameters |

## Event logs

Training, validation and test logs are kept apart: the GNN is trained only on the training logs, its settings are
chosen on the validation logs, and the benchmark logs are used once, at the end.

| Split | Logs |
|---|---|
| training | the 5 tuning logs (2013-cp, 2012, Sepsis, BPIC14_f, BPIC15_3f); Helpdesk; BPI Challenge 2018 (2011 optional); Process Discovery Contest 2020-2025 training logs; 300 synthetic logs |
| validation | BPIC15_1f, 2f, 4f, 5f, Receipt, Hospital Billing |
| test | the 10 benchmark logs |

The training logs are in `GNN/GNN_training/event_logs/training/` (not in git):
`pdc2020` ... `pdc2025` (from 4TU.ResearchData, unzipped into `logs/`), `helpdesk/finale.csv`,
`bpic2011/Hospital_log.xes.gz`, `bpic2018/BPI_Challenge_2018.xes.gz`, and `synthetic/`. Then

```bash
python GNN/prepare_logs.py          # converts Helpdesk, BPIC 2011 and 2018; writes training/logs.csv
python GNN/synthetic.py --logs 300  # training/synthetic/*.xes and training/synthetic/logs.csv
```

A synthetic log is a random process tree (pm4py's PTAndLogGenerator; 5 to 40 activities, random operator weights, no
OR and no duplicate labels), played out; its 1000 traces are drawn from 10 to 500 of the distinct traces with Zipf
weights (from even to a few dominant variants), and up to 30 % of them get one event removed, moved or copied.

## Training data (phase 2)

```bash
python GNN/record.py --dataset v1 --memory-gb 250
```

Normal GTM runs (`best_parameters.csv`, 60 s, stagnation 50) on the training logs, with seeds from 1000 on (the
benchmark uses 0-21): the tuning logs, Helpdesk and BPIC 2018 with 4 seeds each, 24 Process Discovery Contest logs per
year and the 300 synthetic logs with one seed each. Every run gives one file `GNN/data/v1/runs/<log>__s<seed>.jsonl.gz`
(gzip, one JSON object per line):

- a **header**: the log, the seed, the run (generations, seconds, best objective), the activities (the trees index
  into this list), and L_f's variants (as activity indexes) with their number of cases in L;
- a **`mut` row per mutation** of the run: the tree before, the action, the child, its outcome (added,
  same_as_parent, duplicate), both objectives on L_f, and the objective of the tournament's best parent (for a
  crossover child the tree it started from; recorded since 2 Dec 2026, v1 does not have it). The trees GTM did not
  evaluate itself (crossover children before their mutation, rejected children) are evaluated after the run (at
  most `--label-seconds`, 600);
- **`dense` rows**: for the best, the middle and the worst tree of every 10th population, every allowed action tried
  3 times and evaluated (at most `--dense-seconds`, 300, per run).

`GNN/data/v1/runs.csv` has a row per run and `summary.md` the base rates: how often a random mutation improves the
tree it mutated and how often it beats the best parent (gain > 0.05), per group of logs, mutation type and whether
the mutated tree was a crossover child (a crossover child usually starts below its parent, so improving it is not
yet progress); where crossover children start against their parent; and for the dense trees how often a random
action improves them against how often any action does (what a perfect chooser could reach). Stalled runs (a first
population of one repeated tree on a tiny log, so GTM mutates that tree until the time limit) are left out. The script is resumable (runs whose file exists are skipped); `--summary-only` rebuilds the summary, and
`--help` lists the other options (seeds, logs per year, time limits, workers).

## The model (phase 3)

Training needs PyTorch and scikit-learn (`pip install -r GNN/requirements-train.txt`; CPU PyTorch:
`pip install torch --index-url https://download.pytorch.org/whl/cpu`). From the repository root:

```bash
python GNN/record.py --set validation --dataset v1_val --dense-every 5 --dense-seconds 600   # validation logs
python GNN/dataset.py --dataset v1          # recordings -> labelled graphs
python GNN/dataset.py --dataset v1_val
python GNN/train.py --train v1 --val v1_val --name v1
python GNN/train.py --train v1 --val v1_val --name v1_tree --tree-only   # ablation: no activity nodes
python GNN/eval_offline.py --models v1 v1_tree --train v1 --val v1_val
```

- **Input graph.** The tree's nodes (kind, depth, children, position, size, and how an operator's children behave in
  L_f: together, in order, one at a time, repeated) and one node per activity of L_f (how often it occurs, starts,
  ends, repeats, its predecessors and successors), linked parent-child, sibling-sibling, leaf-activity and
  activity-activity (directly-follows and co-occurrence, the 12 strongest partners of each activity). No activity
  names, only statistics, so the model works on logs it has not seen.
- **Samples.** Densely labelled trees (every allowed action tried 3 times) and the trees GTM mutated (the actions it
  took). An action's labels are its mean gain against the tournament's best parent and the share of its tries that
  improved by more than 0.05. Every run counts the same.
- **Model.** 4 rounds of message passing (a weight per relation, mean over neighbours, residual, layer norm) with a
  virtual node per tree; per tree node, 7 action slots (swap to each operator, removal, move, loop), each with an
  improve logit and an expected gain. About 140,000 parameters.
- **Losses.** Binary cross-entropy on the improve share, Huber on the gain, and a listwise ranking loss on the dense
  trees. Early stopping on the validation logs' NDCG@5.
- **Gate.** `eval_offline.py` compares the GNN with a random action, GTM's random choice, a type prior, gradient
  boosting on per-action features (no message passing) and the tree-only GNN, on the validation logs' dense trees.
  The gate: the GNN's top action improves the tree at least twice as often as a random one, and the GNN beats every
  baseline. `GNN/models/<name>/offline.md` has the tables.

## Inside GTM (phase 4)

```bash
python GNN/export.py --models v1 v1_tree --check v1_val        # model.pt -> weights.npz (checked against PyTorch)
python GNN/speed.py --models v1 v1_tree --tag ucloud           # the GNN's time per generation, every log
python GNN/tune_sampling.py --model v1_tree --val v1_val       # tau and eps, offline
python GTM.py --log_path LOG.xes --output_path model.pnml --gnn GNN/models/v1_tree/weights.npz --gnn_tau 0.1 --gnn_eps 0.1
```

- **The chooser** draws an action with p(a) = (1 - eps) softmax(s(a) / tau) + eps / |A| over the tree's allowed
  actions (s = the improve logit). GTM's generation loop runs in rounds when the GNN chooses: as many tournaments as
  free places, their crossovers, one GNN call for every tree to be mutated, then the mutations and the usual checks.
  Scores of trees seen before are kept (the best parent is often mutated in many generations). With scope
  `best_parent` the GNN chooses only the mutations of a tournament's best parent. The model is loaded and the log's
  context built inside the run's clock. GTM's random choice (no `--gnn`) runs exactly as before.
- **Speed.** The allowed actions are read from the graph's arrays, the graph builder works on ranges of the
  pre-order, and the forward pass stacks a layer's weights and uses gathers for the tree's one-to-one relations.
- **Versions** in `GNN/versions/` run with the test scripts; `tests/convergence/run_convergence.py --log-set
  validation` compares them with the baseline on the validation logs, with `convergence_checkpoints.md` (objective at
  fixed generations and seconds) and `gnn_summary.md` (the GNN's share of the run time).

## The final tuning

GTM's hyperparameters were tuned for its random choice of mutations. The final tuning tunes them again with the GNN
choosing, together with the chooser's temperature `gnn_tau` (0.01-1, log scale) and exploration share `gnn_eps`
(0-0.5), with the baseline's procedure (`tests/smac/tune.py --space gnn`; model `v1_tree`, scope all). Its ranges for
GTM's hyperparameters are the baseline's (restricted) ones with population 20-50, tournament share 0.2-1, mutation
0.6-1 and crossover 0-0.5. GTM's random choice is tuned again the same way, in the same ranges, with the current code
(`--space random`), so both sides of the comparison are tuned alike. Then the old hyperparameters with the GNN (`gnn_old`), the tuned GNN version (`gnn_bo`),
the baseline and the retuned random choice (`random_bo`) run on the validation logs, the benchmark and the
convergence test:

```bash
python tests/final/run_final_gnn.py --memory-gb 280 --memory-share 1.0     # --gnn-only: without random_bo
```

Results: `tests/smac/results_tune_gnn/summary.md`, `tests/smac/results_tune_random/summary.md` and
`GNN/results/final_validation`, `final_benchmark`, `final_convergence` (paired tests: every version against
gnn_old, gnn_bo against the baseline and random_bo, random_bo against the baseline).

The first final tuning (3 Dec 2026) chose worse settings than the old ones, for the GNN and for GTM's random choice
alike: with one seed per trial the noise is as large as the differences between settings, and SMAC kept an
incumbent with one lucky seed. The second tuning compares settings by rank on the same seeds and gives only the best
more seeds (successive halving over 1, 3 and 9 seeds), proposes settings with a random forest fitted on all runs,
checks a shortlist of 10 with 11 new seeds, and chooses among the three best on the validation logs; temperature
and exploration share stay at 0.1 (no measurable effect in the first tuning):

```bash
python tests/final/run_final_halving.py --memory-gb 280 --memory-share 1.0
```

Results: `tests/smac/results_halving_gnn_fixed/summary.md` (with the choice), `GNN/results/bo2_validation`,
`bo2_benchmark` and `bo2_convergence` (gnn_bo, gnn_old and the baseline without the GNN).

## The GTM paper's GTM with the GNN

The second tuning failed as well (its three candidates averaged F1 0.90 on the validation logs against 0.98 for
the old hyperparameters), so our GTM keeps the old hyperparameters (`gnn_tree_t01`). The GNN is also tried in the GTM
paper's published code (`tests/original_gtm`): the paper's GTM, the same with the GNN, ours and ours with the GNN on
the benchmark and the convergence test:

```bash
python tests/final/run_final_original.py --memory-gb 280 --memory-share 1.0
```

Results: `GNN/results/original_vs_ours_benchmark` and `GNN/results/original_vs_ours_convergence`.
