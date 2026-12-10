# GNN-guided mutations

GTM picks the type and the place of each mutation at random. The GNN picks them instead: from the tree and the
filtered event log L_f it scores every allowed mutation, and GTM samples from those scores. **GNN v1** is the model
`GNN/models/v1_tree` (no activity nodes) with temperature 0.1 and exploration share 0.1, run with the baseline's
hyperparameters (`GNN/versions/gnn_tree_t01`); its results are [below](#results-of-gnn-v1). **GNN v2**
(`GNN/versions/gnn_v2b2`) adds a second model that chooses where a move or a removal puts its block and in which
shape, and an action model trained for those chosen details ([GNN v2](#gnn-v2)). **GNN v3** (`GNN/versions/gnn_v3`,
`gnn_v3_fast`) keeps GNN v2's models and gives every mutated child two mutations, the second one's details by a
second-step detail model `GNN/models/v3d` ([GNN v3](#gnn-v3)). The plans, with the phases and their gates, are in the
project's plan documents.

**Cleanup of 10 Dec 2026.** The sections below are the record of every test, and they name the scripts that ran
them. The scripts of finished or dropped tests were removed then, and every result was kept: `GNN/run_v2b.py`,
`run_v2b2.py`, `run_v3a.py`, `run_v3b.py`, `run_v3c.py`, `run_v3c2.py`, `run_v3d.py`, `run_v3d_confirm.py`,
`headroom.py`, `headroom_v3.py`, `headroom_mutations.py`, `eval_v3b.py`, `speed.py`, `tune_sampling.py`,
`compare_models.py`, the surrogate's `record_surrogate.py`, `dataset_surrogate.py`, `train_surrogate.py`,
`run_surrogate.py`, the stuck model's `record_stuck.py` and `run_stuck.py`, and the options they used in `src/`
(the joint choice, the best-parent scope, the adaptive mutation counts, the first final choice `full_reserve`, the
surrogate model, the stuck choice). What is left makes and uses GNN v3's three models: `record.py`,
`record_details.py`, `relabel_details.py`, `record_v3b.py` (the labelling `record_v3d.py` uses), `record_v3d.py`,
`dataset.py`, `dataset_details.py`, `train.py`, `train_details.py`, `export.py`, `eval_offline.py`,
`eval_details.py`, and `run_size.py`, which retrains all three from their data (`--sizes 48x4` for GNN v3's size).
The scripts that were committed before are in the git history; a copy of the repository just before the cleanup is
`backup_before_cleanup_2026-12-10.zip` (git-ignored, on the PC).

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
| `GNN/versions/` | phase 4: GNN versions (hyperparameters + chooser columns) for the convergence and benchmark tests |
| `GNN/models/v1_tree/` | GNN v1: `model.pt` (PyTorch), `weights.npz` (what GTM loads), `config.json`, training history |
| `GNN/models/v1d_tree/`, `v2b2/` | GNN v2: the action model and the detail model (`v2b/`: the first detail model, used to record v2b2's data) |
| `GNN/models/v3d/` | GNN v3: the second-step detail model |
| `GNN/record_details.py`, `dataset_details.py`, `train_details.py`, `eval_details.py`, `relabel_details.py` | the detail model's data, training and offline check; the action model's labels with chosen details |
| `GNN/record_v3d.py` (with `record_v3b.py`) | the second-step detail model's data |
| `GNN/run_size.py` | retrains GNN v3's three models from their data and tests them (any size) |
| `GNN/results/` | the results of GNN v1 (phases 5 and 6, the GTM paper's GTM with and without it), GNN v2 and GNN v3 |
| `GNN/data/<dataset>/` | each recording's `runs.csv` and `summary.md` (and the relabelling's); the run files themselves are not in git |
| `tests/original_gtm/`, `tests/final/run_final_original_v3.py` | the GTM paper's published GTM, with and without the GNN |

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

Both passed the offline gate (on the populations' best trees the top-scored action improves the tree about 7 times as
often as a random one) and were about equally good over three training seeds each (`GNN/models/compare_seeds.md`: the
activity nodes added nothing measurable). Inside GTM the full model was no better and slower (phase 4), so the
tree-only `v1_tree` became GNN v1. Only `v1_tree` is kept in the repository; `v1` and the seed repeats are in the git
history before the tag `gnn-v1`. The training data's run files (`GNN/data/<dataset>/runs/`) are not in git (only
each dataset's `runs.csv` and `summary.md`); `GNN/record.py` makes them again.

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
python GNN/export.py --models v1_tree --check v1_val           # model.pt -> weights.npz (checked against PyTorch)
python GNN/speed.py --models v1_tree --tag ucloud              # the GNN's time per generation, every log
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
  With Numba installed (`pip install numba`), `src/gnn/fast.py` runs the tree features, the allowed actions and a
  tree-only model's forward pass as compiled kernels (the same features and actions, scores within float32
  rounding; `tests/test_gnn.py` compares them with the NumPy code, which stays the reference and runs without
  Numba or with `GTM_GNN_NUMBA=0`). The chooser compiles them when it is made, before a run's clock starts (about
  4 s the first time on a machine, then about 0.2 s from the disk cache). The draw itself works on probabilities
  computed once per scored tree.
- **Versions** in `GNN/versions/` run with the test scripts; `tests/convergence/run_convergence.py --log-set
  validation` compares them with the baseline on the validation logs, with `convergence_checkpoints.md` (objective at
  fixed generations and seconds) and `gnn_summary.md` (the GNN's share of the run time). Phase 4 chose GNN v1's
  settings this way, before any benchmark run: temperature 0.1 beat 0.3 and 1, and the full model and the
  `best_parent` scope were worse (those versions and runs are in the git history before the tag `gnn-v1`).

## Results of GNN v1

All on the 10 benchmark logs with 22 seeds, compared pair by pair (same log and seed) with Wilcoxon tests, against
the baseline (`tests/smac/results_lv_restricted`), both in the same job.

**Phase 5: benchmark and convergence test** (`GNN/results/phase5_benchmark`, `phase5_convergence`). GTM converges
about twice as fast with the GNN: +5.55 objective points after 10 generations and +2.71 after 10 s; a run reaches 95 %
of its own improvement in 6.8 s instead of 12.2 s. At 60 s both reach the same objective (+0.00, p 0.60), and on the
benchmark F1 is the same (+0.002, p 0.59) while the stagnation stop ends the GNN's runs 22 % sooner.

```bash
python tests/validation/run_validation.py --log-set benchmark --seeds 22 --skip-rules --out-dir GNN/results/phase5_benchmark \
    --versions baseline=tests/smac/results_lv_restricted gnn_tree_t01=GNN/versions/gnn_tree_t01
python tests/convergence/run_convergence.py --seeds 22 --out-dir GNN/results/phase5_convergence \
    --versions baseline=tests/smac/results_lv_restricted gnn_tree_t01=GNN/versions/gnn_tree_t01
```

**Phase 6: what the GNN's scores add** (`GNN/results/phase6_control`; command in `GNN/versions/README.md`). Two
control choosers use the GNN chooser's machinery with fixed probabilities. Time to 95 %: GNN 8.5 s, uniform control
13.2 s, GTM's type prior 14.8 s, baseline 14.9 s: about 60 % of the speed-up is the GNN's scores, about 30 % the
uniform prior, and the machinery alone adds nothing measurable.

**Retuning with the GNN failed.** GTM's hyperparameters were tuned for random mutations, so they were tuned again with
the GNN choosing (SMAC on a wider space with temperature and exploration share, then successive halving over seeds).
Both chose settings worse than the old ones (benchmark F1 -0.010; validation F1 0.90 against 0.98), because one seed
per setting is as noisy as the differences between settings. GNN v1 therefore keeps the baseline's hyperparameters.
The tuning code and results are in the git history before the tag `gnn-v1` (`tests/smac/tune_halving.py`,
`tests/final/run_final_gnn.py`, `run_final_halving.py`).

**The GTM paper's GTM with the GNN** (`GNN/results/original_vs_ours_benchmark`, `original_vs_ours_convergence`). The
GTM paper's published code (`tests/original_gtm`), with its own hyperparameters, with and without GNN v1 (unchanged),
next to ours with and without it. Mean benchmark F1: paper's GTM 0.896, with the GNN 0.970; ours 0.974, with the GNN
0.970. The paper's GTM has not converged by 60 s on the large logs (its filter keeps far more variants), so there the
GNN's speed turns into better models; in ours both versions reach the same plateau.

```bash
python tests/final/run_final_original.py --memory-gb 280 --memory-share 1.0
```

## GNN v2

**GNN v2 = `GNN/versions/gnn_v2b2`** (called GNN v2b2 while it was made, `gnn_v2b2_head` in `GNN/results/v2b2_*`).
Two models choose a mutation, both sampled with temperature 0.1 and exploration share 0.1:

- the **action model** `GNN/models/v1d_tree` chooses the mutation (type, node, operator of a swap) as GNN v1 does: the
  same model and recipe as v1_tree, trained on GNN v1's data with every move and removal labelled again with
  details the detail model chooses (`GNN/relabel_details.py`), so it knows what a move or a removal is worth with
  good details (GNN v1 learned from today's random ones and seldom picked them);
- the **detail model** `GNN/models/v2b2` (`GNN/model.DetailGNN`: GNN v1's encoder and a head over the candidates)
  chooses a move's or a removal's details: the operator node the block goes to, its position there and its shape
  (the block itself, or for a removal one SEQ / XOR / AND over its activities, or its single activity). Swaps and
  loops keep their random details (step 0: they never mattered).

```bash
python GTM.py --log_path LOG.xes --output_path model.pnml --gnn GNN/models/v1d_tree/weights.npz \
    --gnn_details GNN/models/v2b2/weights.npz
```

Results on the 6 validation logs, 22 seeds, paired by log and seed with GNN v1 (compiled: `gnn_v1_fast`) in the same
job (`GNN/results/v2b2_convergence`, `v2b2_validation`; repeated in `v2b2c_convergence`, `v2b2c_validation`):

- **Faster convergence**: a run reaches 95 % of its own improvement in 8.5 s instead of 14.9 s; +3.7 objective
  points at 10 s (repeat: +4.3), +0.8 at 30 s, +0.5 at 60 s (p 0.001; in the repeat +0.5, p 0.45). The gains are on the logs
  where GNN v1 still improves late (BPIC15_2f +12.0 and BPIC15_4f +5.4 at 10 s).
- **F1 with the stagnation stop** +0.008 (p 0.001; full-log objective +1.0, p < 0.001); F1 >= 0.95 in 95 % of the
  runs against 81-82 %, and the runs stop sooner (22-24 s against 30-32 s).
- The two models take 3.2 % of a run's time (GNN v1: 1.8 %); a detail choice costs 0.6-0.8 ms.
- On the 10 benchmark logs (the test set: `tests/final/run_final_v2.py`, one job with the baseline and GNN v1, 22
  seeds; `GNN/results/v2_benchmark`, `v2_convergence`): time to 95 % 4.8 s (GNN v1 7.0 s, baseline 12.0 s); against
  GNN v1 +1.35 objective points at 10 s, +0.52 at 20 s, +0.25 at 60 s (p 0.005). With the stagnation stop mean F1
  0.977 (GNN v1 0.974, baseline 0.970; against the baseline +0.007, p 0.052; against GNN v1 +0.003, p 0.82),
  full-log objective +0.28 against the baseline (p 0.005) and +0.25 against GNN v1 (p 0.009), precision +0.008,
  generalization -0.012 (p < 0.001), F1 >= 0.95 in 86 % of the runs (78 / 80 %), runs of 12.6 s (15.6 / 22.0 s). Per
  log against GNN v1: better on 2020-id (F1 +0.015, p 0.003), RTF (+0.010, p 0.036) and 2017 (objective +1.39, p
  0.017); worse on 2013-op (F1 -0.009, objective -0.71, 0 of 22 seeds better): with the stagnation stop 10 of 22 runs
  end at a local optimum (baseline 6, GNN v1 0), and with the full 60 s its trees are better on L_f (94.1 against
  93.6) and worse on L. 2020-pl the same at 60 s (-0.25). GNN share 4.1-4.6 % (GNN v1 1.9-2.2 %).
- Open: some runs of every GNN version end with a tree that is good on L_f and poor on L (BPIC15_1f: L_f objective
  92.2, full log 64.7, F1 0.14). GTM's selection on L_f keeps them; GNN v2b2c (below) showed that labels judged on
  L do not remove them, so a fix belongs in GTM (its selection or the tree it returns).

### How GNN v2 was made

Three commands on UCloud (48 vCPUs, `pip install numba -r GNN/requirements-train.txt`), each resumable (the two
`run_` scripts with `--steps` and `--dry-run`), every step on the training logs or the validation logs only:

```bash
python GNN/headroom.py --seeds 8 --memory-gb 280   # step 0: the room for a better chooser (GNN/results/headroom)
python GNN/run_v2b.py --memory-gb 280              # GNN v2b: the first detail recording and detail model v2b
python GNN/run_v2b2.py --memory-gb 280             # GNN v2b2 = GNN v2: the second recording, v2b2, v1d_tree
```

`run_v2b2.py` records GNN v1's recordings (`GNN/data/v1`, `v1_val`) again when their run files are missing (steps
`record_v1`, `record_v1_val`; all missing: ~20-30 min + ~20 min), because they are not in git.

- **Step 0, room for a better chooser** (`GNN/headroom.py` -> `GNN/results/headroom/summary.md`): on the best trees
  of GNN v1 runs on the validation logs, how often today's mutations improve them (with their random details), how
  often a fully chosen mutation does (every swap order, move target and position, removal shape and target, loop
  side), and for the trees no single mutation improves, whether two mutations in a row do. At the last generation
  today's mutations improve 7 % of the best trees and fully chosen ones 64 %, almost all by a move or a removal; two
  steps add little.

### GNN v2b: chosen details for moves and removals

Step 0 showed that the best trees GTM gets stuck on can mostly be improved by one move or removal with chosen details
(where the block goes, at which position, in which shape), rarely by today's random ones. GNN v2b keeps GNN v1's
choice of the mutation and adds a second model for those details:

| File | What |
|---|---|
| `src/gnn/details.py` | the detail candidates of a move or a removal (target, position, shape: the source itself, or for a removal one SEQ / XOR / AND over its activities or its single activity) and their features (compiled with Numba) |
| `src/gnn/actions.apply_detail` | applies a move or a removal with its detail |
| `src/gnn/chooser.py` | `GNNChooser(..., detail_model=..., detail_tau, detail_eps, detail_share)`: draws the detail after GNN v1's action; `"uniform"` = the control |
| `GNN/record_details.py` | the data: GTM runs with GNN v1 choosing; 60 of each run's moves and removals, every detail evaluated (at most 400) and 4 tries of today's details |
| `GNN/dataset_details.py`, `GNN/train_details.py` | samples (`GNN/data/<dataset>/samples_d1/`) and the training of `GNN/model.DetailGNN` (GNN's encoder + a candidate head; ListNet + improve loss) |
| `GNN/eval_details.py` | offline: against uniformly random details, today's details and gradient boosting on the features |
| `src/gnn/infer.DetailModel`, `GNN/export.py` | the detail model in NumPy (the encoder compiled as GNN v1's) |
| `GNN/run_v2b.py` | every step in one command |

The test (validation logs only, 22 seeds) runs four versions in one job: `gnn_v1_fast`, `gnn_v2b` (the detail model),
`gnn_v2b_uniform` (details uniformly random from the same candidates: what the model adds) and `gnn_v2b_share30`
(GNN v2b with 30 % of the draws made moves or removals: GNN v1 learned from today's random details and rarely picks
them, 10-25 % of its mutations). Results: `GNN/data/v2b/summary.md` (how often the best / a random / today's detail
improves GNN v1's moves and removals), `GNN/models/v2b/offline_details.md`, `GNN/results/v2b_convergence`,
`GNN/results/v2b_validation`. The detail choice costs about 0.6-0.8 ms per move or removal (0.2-0.4 % of a run on
the BPIC15 logs).

Result (4 Dec 2026): faster convergence (all logs, 30 s: v2b +1.0, share30 +1.8 objective points; time to 95 %
11.7 s against 17.4 s), the same final F1; the uniform control gains nothing early.

### GNN v2b2: a better detail model, an action model for chosen details, other shares

| File | What |
|---|---|
| `GNN/record_details.py --detail-model ... --detail-share ...` | a second detail recording with the runs choosing as GNN v2b (the trees v2b reaches) |
| `GNN/train_details.py --init-encoder v1_tree --ema 0.995` | the encoder started from GNN v1's, a moving average of the weights |
| `GNN/relabel_details.py` | GNN v1's recordings with every move and removal labelled with the detail model's details (3 tries, as GTM draws them); the trajectory's moves and removals left out |
| `GNN/run_v2b2.py` | every step in one command |

The detail model v2b2 is trained on v2b + v2b2 (about 3x the data) and compared offline with v2b; the action model
v1d_tree is v1_tree's recipe on the relabelled data (`GNN/data/v1d`). The test runs seven versions in one job:
`gnn_v1_fast`, `gnn_v2b_share30` (v2b's best), `gnn_v2b2_s30` / `s50` / `s70` (GNN v1's actions, v2b2's details,
30 / 50 / 70 % moves and removals), `gnn_v2b2` and `gnn_v2b2_head_s30` (v1d_tree's actions, v2b2's details; no
share / 30 %).

Results: `GNN/data/v2b2/summary.md`, `GNN/models/v2b2/offline_details.md`, `GNN/data/v1d/relabel_summary.md` (a
move or removal improves its tree in 28.5 % of the tries with v2b2's details against 15.2 % with random ones),
`GNN/models/v1d_tree/offline_v1d_val.md`, `GNN/results/v2b2_convergence`, `GNN/results/v2b2_validation`. Result
(4 Dec 2026): the action model trained for chosen details is the biggest step, the better detail model adds a little,
and with the new action model no share is needed: **`gnn_v2b2` (called `gnn_v2b2_head` there) became GNN v2**.

### Rejected candidates

Their results are kept; their scripts, versions and models are in the commit before the tag `gnn-v2` (`git checkout
gnn-v2~1 -- <path>`).

- **GNN v2a, better data** (4 Dec 2026; `GNN/run_v2a.py`, version `gnn_v2a`, model `v2a`, only on UCloud): GNN
  v1's model trained on v1's data plus runs recorded with GNN v1 choosing (`record.py --chooser gnn`: the trees a
  GNN-guided run reaches), longer runs and more seeds on the real logs, the best tree labelled more often, and the
  swaps of single-child nodes left out of the labels (`dataset.py --graphs f1n`). Better offline (the best trees'
  top-1 13.1 % against 10.4 %), but slower in GTM (time to 95 % 19.1 s against 16.5 s; BPIC15_2f clearly worse) and
  the same F1: the offline gate did not predict the online result. Results: `GNN/data/v2a/summary.md`,
  `GNN/results/v2a_convergence`, `GNN/results/v2a_validation`.
- **GNN v2b2c, judged on the full log** (4 Dec 2026; `GNN/run_v2b2c.py`, `GNN/judge_on_l.py`, versions `gnn_v2b2c`,
  `gnn_v2b2c_action`, `gnn_v2b2c_detail`, models `v2b2c` and `v1dc_tree`): both of GNN v2's models trained again on
  labels judged on L as well: a mutation only counts as good when it improves the tree on L_f without losing more
  than 0.05 on L (otherwise its label is min(gain on L_f, gain on L)), GTM unchanged. Only 4-10 % of the children
  that improve on L_f are worse on L, so the labels barely changed: offline the same, in GTM slower early (10 s:
  -1.5 points, p 0.001), the same F1, and the trees that are good on L_f and poor on L remain. Results:
  `GNN/data/*l/summary_l.md` (how often an improvement on L_f is worse on L), `GNN/results/v2b2c_offline` (the two
  models' offline evaluations and training histories), `GNN/results/v2b2c_convergence`,
  `GNN/results/v2b2c_validation` (which also repeat GNN v2 against GNN v1).

## GNN v3 (in progress)

GNN v3 builds on GNN v2. The ideas, ranked, are in the project's GNN v3 plan; chosen on the validation logs only (the
benchmark logs were GNN v2's test set).

### GNN v3a: step 0, the joint choice (idea 1) and the final choice on the full log (idea A)

- **Step 0** (`GNN/headroom_v3.py`): on the best trees of GNN v2 runs on the validation logs (generations 10, 25, 50
  and the last), every whole mutation GNN v2 can draw with its probability p(a) p(d | a), evaluated in that order
  (then a random sample of the rest): how much room is left, how far down GNN v2's order the first improving
  mutation is, and, simulated from these numbers, how soon GNN v2's choice and the joint choice draw it (within 30,
  150 and 600 draws; the best tree gets about 29 draws per generation).
- **Idea 1, the joint choice** (`GNNChooser(detail_joint=True)`, column `gnn_detail_joint`, `GTM.py
  --gnn_detail_joint`): GNN v2 does not draw an action again for a tree until all of the tree's actions were drawn,
  so a move or removal tried once with one detail waits for its next detail behind the tree's least likely actions.
  The joint choice samples whole mutations without replacement from p(a) p(d | a): an action keeps the weight of its
  details not drawn yet. No retraining.
- **Idea A, the final choice on the full log** (`final_selection` full, `GTM.py --final_selection full`; a change to
  GTM, so the baseline gets it too): GTM selects on the filtered log L_f and returned its best tree there, which can
  be worse on the full log L (2013-i: every version falls from 94.4 after the first generation to 91.4 on L; the
  L_f-overfit outliers). The run keeps its champions (every new best on L_f) and at the end judges about ten of them
  on L (the last four, then 5, 8, 13, 21, ... back, and the first) and returns the best there. On the earlier
  validation runs this would have added +0.17 to +0.36 objective points on L on average with the last ten champions
  and ~90 % of what judging all of them gives with these ten. The time it needs is kept free at the end of the time
  limit (estimated from the first champion's judgement per node; at most 20 % of the limit). Since 5 Dec 2026 this
  first version is `final_selection` full_reserve, and full is A with a fixed time budget (section "A with a time
  budget" below).
- **The test** (`GNN/run_v3a.py`, UCloud): step 0, then the convergence test and the validation runs (F1) on the 6
  validation logs, 22 seeds, six versions in one job: `gnn_v2b2` (GNN v2, the reference), `gnn_v2_joint`,
  `gnn_v2_full`, `gnn_v3a` (both), `baseline`, `baseline_full`. In the convergence test a version with the final
  choice shows at each point the tree it would return if the run ended there (`champion_full_objective`: the best
  tree on L_f, as for the others); the validation runs record the choice (`final_*` columns of `table_runs.csv`).

```bash
python GNN/run_v3a.py --memory-gb 280
```

Results to read: `GNN/results/v3a_headroom/summary.md`, `GNN/results/v3a_convergence`, `GNN/results/v3a_validation`.

Results (4 Dec 2026):

- **Step 0**: on the trees where GNN v2's runs stopped (50 generations without improvement), half still have an
  improving single mutation (about 5 of ~2,100; median gain +0.22), but GNN v2 ranks the first one about 800th, with
  99 % of its probability before it: it draws one within 600 draws (about 20 generations) in 10 % of the trees, the
  joint choice in 26 %. Early in a run the first improving mutation is near the top (rank ~30) and both choices find
  it equally fast. The limit on stuck trees is the models' ranking, not the order of the draws.
- **Idea 1 rejected**: slower early (10 s: -0.65, p 0.08; up to -2.1 on BPIC15_5f) and worse at 60 s (-0.61, p 0.03),
  F1 -0.008 (p 0.36), 7 runs with F1 below 0.9 against 3: it reaches BPIC15_1f's L_f-overfit tree more often (F1
  0.14) and, on Receipt (5 of 22 runs), trees that score well on GTM's objective but have pm4py precision ~0.6
  (F1 ~0.72).
- **Idea A kept**: with GNN v2 no runs below F1 0.9 (GNN v2: 3, two of them L_f-overfit trees with F1 0.14 and 0.18;
  e.g. BPIC15_1f seed 19: the champion 13 back, +26.4 on L, F1 0.98), mean F1 0.980 against 0.968, F1 >= 0.95 in
  98 % of the runs against 95 %, full-log objective +0.40 (not significant in the paired tests: it changes few runs,
  but those a lot). It chose an older champion in 39 % of the runs; the choice takes ~0.9 s (0.7 s kept free). With
  the joint choice it is significant (F1 +0.013, p 0.02); it cannot catch Receipt's trees (they are fine on the full
  log too). For the baseline it changes nothing measurable. In the convergence test no difference at 60 s (this job
  had no large full-log drops for GNN v2).
- So `gnn_v3a` is not better than GNN v2; `gnn_v2_full` (GNN v2 + idea A) has the best mean rank on F1 (2.50, GNN
  v2 2.67). Next: the ranking on stuck trees (ideas 2 and 3 of the plan).

### GNN v3b: both models retrained on the trees GNN v2 + A reaches (idea 2)

The reference is now GNN v2 + A (`GNN/versions/gnn_v2_full`). Step 0 of GNN v3a showed that where GNN v2 gets stuck
the improving mutations exist but rank around 800th. GNN v3b labels the trees GNN v2 + A itself reaches, every whole
mutation of them, and retrains both models on that (an expert-iteration round):

| File | What it does |
|---|---|
| `GNN/record_v3b.py` | GNN v2 + A runs (training logs, seeds from 6000; validation logs for `v3b_val`); the best tree at generations 5, 10, 20, 40, 80, 160, 320 and the last labelled: swaps and loops 3 tries, moves and removals every detail (at most 400). Writes both data formats: `details/` (`dataset_details.py`, the detail model) and `runs/` (`dataset.py`, the action model; a move's or removal's candidates stored in its row). `--relabel` gives every move and removal objectives drawn with a detail model from the stored candidates (no evaluation) |
| `GNN/eval_v3b.py` | the offline check: on `v3b_val`'s trees, the rank of the first improving mutation, the chance per draw and within 30 / 150 / 600 draws, for each pair of models (GNN v2's, GNN v3b's, and the two mixed pairs) -> `GNN/results/v3b_offline` |
| `GNN/run_v3b.py` | every step in one command: record, the detail model `v3b` (on v2b + v2b2 + v3b), GNN v1's data relabelled with it (`v1e`) and v3b's (`v3bl`), the action model `v3b_tree` (on v1e + v3bl), the offline check, and the convergence and validation runs of `gnn_v2_full`, `gnn_v3b`, `gnn_v3b_action` and `gnn_v3b_detail` |

```bash
python GNN/run_v3b.py --memory-gb 280
```

Results (5 Dec 2026; `GNN/data/v3b*/summary.md`, `GNN/models/v3b/offline_details.md`,
`GNN/models/v3b_tree/offline_v3bl_val.md`, `GNN/results/v3b_offline`, `v3b_convergence`, `v3b_validation`):

- **Data**: 324 runs, 1,400 trees, ~1,300 mutations each (39,149 moves and removals with all their details); some
  mutation improves 92 % of the early trees, 64 % of the middle ones, 35 % of the last ones (validation: 50 %). The
  detail recordings v2b and v2b2 were not on UCloud, so the detail model `v3b` learned from v3b alone (the trees GNN
  v2 + A reaches from generation 5 on, no crossover children).
- **Offline, better on these trees**: detail model v3b against v2b2 on v3b_val: top-1 improves 5.96 % against 4.76 %,
  finds 42 % of the available improvements against 34 %. Action model v3b_tree against v1d_tree on v3bl_val: top-1
  10.9 % against 7.7 %. Both together (`GNN/eval_v3b.py`): the first improving mutation at rank 36 instead of 66
  (last trees: 479 instead of 864), within 600 draws on the last trees 29 % instead of 16 %. But on GNN v1's data
  (early, random-run trees) v3b's details improve less often than v2b2's (a try improves 25.1 % against 28.5 %).
- **In GTM, slower early**: every version with a new model is slower in the first generations (10 s against GNN v2 +
  A: both -2.8, action model only -2.3, detail model only -2.1, all p < 0.001; BPIC15_2f about -10), and equal from
  30 s on.
- **The new detail model improves the final trees a little**: `gnn_v3b_detail` (v1d_tree + v3b): F1 +0.003 (p
  0.008), precision +0.007 (p 0.001), full-log objective +0.16 (p 0.006), mean F1 0.983 against 0.980, no run below
  F1 0.9, best mean rank (1.67); BPIC15_1f +0.55 at 60 s (19 of 22 seeds). The new action model does not help
  (`gnn_v3b_action` F1 -0.003, p 0.28; `gnn_v3b` -0.0006, p 0.78).
- Likely cause of the slow start: what the new models were not trained on (the first generations from the inductive
  miner's trees, the crossover children: about 64 % of the mutated children).
- **Dropped** (5 Dec 2026): GNN v2 + A (`gnn_v2_full`) stays the reference.

### GNN v3c: an adaptive number of mutations per child

GTM gives every mutated child one mutation. With `mutation_count` adaptive (`src/MutationCount.py`, column
`mutation_count`, `GTM.py --mutation_count adaptive`; a change to the mutator, so the baseline can have it too) a
mutated child gets k = 1, 2 or 3 mutations in a row, each chosen by the GNN on the tree so far (one batch per step).
k is drawn for each child from what worked recently in the run: per k, the share of the evaluated children made with
k mutations that beat their best parent by more than 0.05, counts multiplied by 0.8 every generation; 30 % of the
draws are uniform (every k keeps being tried), the rest take the fewest mutations whose share is within one point of
the best k's, so a run where hardly anything succeeds goes back to one mutation, as GTM. No retraining.

- **Why** (a local probe on GNN v2's trees, 5 Dec 2026): early in a run two GNN-chosen mutations improved the best tree
  much more often than one on some logs (BPIC15_4f: 55 % of the children against 11 %) and less often on others
  (BPIC15_1f: 3 % against 6 %); on the trees where the runs got stuck no number of mutations helped (1 improvement in
  ~3,300 children with two or three mutations; the second step often undoes the first). Expected: faster early in
  some runs, the same final quality. A look-ahead (checking the tree after the first mutation, or the GNN's forecast
  of it) was tried in the same probe and dropped: checking costs an evaluation and lost per evaluation to two
  mutations without it (22 % against 37 % of the children better), and the GNN's forecast did not tell the paths
  apart (AUC 0.55).
- **The test** (`GNN/run_v3c.py`, UCloud): the convergence test and the validation runs (F1) on the 6 validation logs,
  22 seeds, five versions in one job: `gnn_v2_full` (the reference), `gnn_v3c`, `gnn_v3c_k2` (always two mutations:
  is the adaptive choice needed?), `baseline_full` and `baseline_v3c` (the adaptive count with random mutations: is
  the GNN needed?). `table_runs.csv` of the validation runs has, per run, the mutated children made with k = 1, 2, 3
  mutations (`children_k*`), of them evaluated (`evaluated_k*`) and better than their best parent (`improved_k*`).

```bash
python GNN/run_v3c.py --memory-gb 280
```

Results to read: `GNN/results/v3c_convergence`, `GNN/results/v3c_validation`.

**Results of the first round** (UCloud, 5 Dec 2026; all 660 + 660 runs ok). Against GNN v2 + A, GTM's objective on the
full log (paired by seed, all logs):

| Version | gen 10 | 10 s | 30 s | 60 s | Validation F1 | Time to 95 % |
|---|---|---|---|---|---|---|
| gnn_v2_full | - | - | - | - | 0.982 | 10.2 s |
| gnn_v3c (first adaptive rule) | +0.42 (p .002) | +0.35 (p .06) | +0.04 | +0.02 | +0.0016 (p .03) | 9.8 s |
| gnn_v3c_k2 (always two) | +0.82 (p < .001) | +0.81 (p < .001) | +0.26 (p .001) | +0.20 (p .02) | +0.0018 (p .02) | 8.9 s |

- Always two mutations is ahead at every point of the run (largest on Receipt: +1.06 at 60 s, 19 of 22 seeds; the one
  exception BPIC15_2f, -0.32 at 60 s) and has the best mean F1 rank (1.5; the first adaptive rule 2.0, GNN v2 + A
  2.5). The GNN's share of the run: 3.1 % -> 7.2 % (12.4 % on HospBilling). Simplicity unchanged.
- The first adaptive rule gave 69 % of the children one mutation although children with two or three beat their best
  parent about twice as often (3.4 / 3.5 % against 1.5 %, on every log): its margin of one point was too wide for rates
  of 1-3 %. Against always two: -0.19 at 60 s (p .03).
- Without the GNN (random mutations), the first adaptive rule also helps the baseline (F1 +0.016, p .006; mostly
  BPIC15_2f), but there two random mutations beat the parent hardly more often than one (2.4 % against 2.0 %); GNN v3c
  stays 0.024 F1 above it.

**Second round** (`GNN/run_v3c2.py`): always three mutations (`gnn_v3c_k3`: is two the best number?) and the improved
adaptive choice (`gnn_v3c_ts`, `mutation_count` thompson): for each child k = 1, 2 or 3 by Thompson sampling, a success
rate drawn for every k from Beta(1 + successes, 1 + failures) of the run's children with k mutations (counts x 0.97 per
generation, about the last 30 generations), the k with the highest draw: no margin, no fixed exploration share, a k
that works better is used more in proportion to how sure the counts are. In a simulation with the first round's
rates (1.5 / 3.4 / 3.5 %) it gives one mutation to 11-19 % of the children. Versions in one job: `gnn_v2_full`,
`gnn_v3c` (the first rule, for the paired test of the improvement), `gnn_v3c_ts`, `gnn_v3c_k2`, `gnn_v3c_k3`.

```bash
python GNN/run_v3c2.py --memory-gb 280
```

Results to read: `GNN/results/v3c2_convergence`, `GNN/results/v3c2_validation`.

**Results of the second round** (UCloud, 5 Dec 2026; all 660 + 660 runs ok). Against GNN v2 + A, GTM's objective on the
full log (paired by seed, all logs):

| Version | gen 10 | 10 s | 30 s | 60 s | Validation F1 | Time to 95 % | GNN share |
|---|---|---|---|---|---|---|---|
| gnn_v2_full | - | - | - | - | 0.9812 | 10.5 s | 3.3 % |
| gnn_v3c (first adaptive rule) | +0.98 (p < .001) | +0.48 (p .08) | +0.05 | +0.03 | +0.0007 (p .63) | 9.3 s | 4.9 % |
| gnn_v3c_ts (Thompson sampling) | +1.07 (p < .001) | +0.43 (p .001) | -0.13 | +0.01 | +0.0018 (p .013) | 8.6 s | 7.5 % |
| gnn_v3c_k2 (always two) | +0.98 (p < .001) | +0.72 (p < .001) | +0.22 (p < .001) | +0.22 (p < .001) | +0.0017 (p .053) | 8.0 s | 7.5 % |
| gnn_v3c_k3 (always three) | +1.25 (p < .001) | +0.73 (p < .001) | +0.19 (p .003) | +0.24 (p < .001) | +0.0023 (p .016) | 9.3 s | 10.5 % |

- Always two replicates the first round (60 s: +0.22, 74 / 29 pairs; the first round +0.20); BPIC15_2f, the first
  round's exception, is now +0.38 (p < .001): that was noise.
- Always three against always two: ahead at generation 10 (+0.26, p .02), the same afterwards (60 s +0.02, F1 +0.0006,
  p .12); the GNN's share 10.5 % (18.6 % on HospBilling) against 7.5 %, simplicity -0.008 (p .04).
- Thompson sampling is no better than the first rule (60 s -0.01, F1 +0.0011, p .18) and behind always two late in the
  run (30 s -0.35, p .01; 60 s -0.21, p .007; F1 the same). In its own runs children with one, two and three mutations
  beat their parent almost equally often (1.75 / 2.15 / 2.18 %; the first rule's 1.5 / 3.4 % came from using the
  numbers at different stages), so it used them almost equally (28 / 36 / 36 %): the success of a single child hardly
  shows what two mutations are worth over a run, and an adaptive choice cannot learn it from that.

### GNN v3d: a second-step model for always two mutations

With always two mutations (`gnn_v3c_k2`) GNN v2 chooses the second mutation on the tree after the first, with the
parent's objective as input, but its models were trained to improve the tree they see, not to make the child beat its
parent. A local probe (5 Dec 2026; 6 validation logs, the best tree at generation 10 and at the end, 3 GNN-drawn first
mutations each, every second mutation evaluated): the GNN's first mutation is mostly a loop that costs ~0.1; a second
mutation that makes the child beat the parent exists after 9 of 18 first mutations at generation 10 and 1 of 18 at the
end, but GNN v2 ranks it 100th-800th (the parent's own improving mutations: 5th-350th) and draws it almost never; the
second draw gives the parent back in only 0-7 %.

GNN v3d trains a separate pair of models for a child's second mutation (`src/Mutator.py` step chooser, columns
`gnn_step_model` and `gnn_step_detail_model`, `GTM.py --gnn_step`/`--gnn_step_details`); the first mutation stays GNN
v2's, so the fast start is not at stake (GNN v3b changed both and started slower).
- Data (`GNN/record_v3d.py`): always-two runs on the training logs; for the best tree P at generations 5, 10, 20, 40,
  80, 160, 320 and the last one, 3 first mutations drawn by the run's GNN as the mutator draws them; on each tree after
  the first mutation every second mutation labelled against P (GNN v3b's labelling: swaps and loops 3 tries, moves and
  removals every detail candidate); the rows have that tree with P's objective as `tree_obj`, so the rest of GNN v3b's
  pipeline applies unchanged. Validation set: the validation logs, 4 seeds.
- Models: the detail model `v3d` fine-tuned from v2b2 and the action model `v3d_tree` fine-tuned from v1d_tree (new
  option `--init` of `GNN/train_details.py` and `GNN/train.py`: start from a trained model, learning rate 5e-4; the
  start is judged as epoch 0 and kept if training does not beat it on the validation data).
- Offline check (`GNN/eval_v3b.py --second-step` on v3d_val): the rank of the second mutations that make the child beat
  its parent under GNN v2's models, the new pair and the two mixed pairs.
- Test: convergence and validation (F1) on the 6 validation logs, 22 seeds: `gnn_v3c_k2` (the reference), `gnn_v3d`,
  `gnn_v3d_action` (only the second-step action model), `gnn_v3d_detail` (only the second-step detail model),
  `gnn_v2_full` (one mutation, for the comparison with the old reference).

```bash
python GNN/run_v3d.py --memory-gb 280
```

Results to read: `GNN/data/v3d/summary.md` and `v3d_val/summary.md` (how often a second mutation makes the child beat
its parent), `GNN/models/v3d/offline_details.md`, `GNN/models/v3d_tree/offline_v3dl_val.md`,
`GNN/results/v3d_offline/summary.md`, `GNN/results/v3d_convergence`, `GNN/results/v3d_validation`.

**Results** (UCloud, 5 Dec 2026; all 660 + 660 test runs ok).
- Offline (v3d_val: 336 trees after a first mutation, from 112 parents): the new pair ranks the second mutations that
  make the child beat its parent much higher: first one at rank 63 (GNN v2's models: 214), a draw finds one 11.8 % of
  the time (6.9 %); middle of the runs 1.8 % (0.2 %), the end 0.6 % (0.02 %).
- Online, against always two with GNN v2's models (`gnn_v3c_k2`), GTM's objective on the full log:

| Version | gen 10 | 10 s | 30 s | 60 s | Validation F1 | Full objective (validation) | Time to 95 % |
|---|---|---|---|---|---|---|---|
| gnn_v3c_k2 | - | - | - | - | 0.9828 | - | 9.4 s |
| gnn_v3d (both new) | +0.17 | -0.13 (p .04) | -0.07 | -0.12 (p .02) | -0.0022 (p .002) | -0.12 (p .01) | 9.4 s |
| gnn_v3d_action | -0.47 | -0.46 (p .001) | -0.11 (p .05) | -0.20 (p .002) | -0.0014 (p .04) | -0.11 (p .007) | 8.7 s |
| gnn_v3d_detail | +0.44 (p .001) | +0.20 (p .01) | +0.20 (p .03) | +0.12 (p .15) | +0.0019 (p .17) | +0.19 (p .015) | 7.4 s |
| gnn_v2_full (one mutation) | -0.90 (p < .001) | -0.70 (p < .001) | -0.17 (p .006) | -0.23 (p .001) | -0.0030 (p < .001) | -0.24 (p < .001) | 9.8 s |

- The new detail model helps, the new action model hurts, as in GNN v3b. Mean F1: gnn_v3d_detail 0.9847 (the
  highest so far), gnn_v3c_k2 0.9828, gnn_v3d 0.9806, gnn_v2_full 0.9798; runs with F1 < 0.95: 1 / 3 / 4 / 3.
- A likely part of why the action model hurts: with GNN v2's action model 15 % of the always-two children give the
  parent back or a duplicate and are rejected without an evaluation; the new action model avoids that (10 %), so more
  children are evaluated without beating their parent more often (2.2 % against 2.4 % of the evaluated ones) and the
  runs make fewer generations (gnn_v3d_action 318, gnn_v3c_k2 341 on average).
- Always two against one mutation, a third time: ahead at every point (60 s +0.23, F1 +0.0030).

**Confirmation run** (`GNN/run_v3d_confirm.py`): gnn_v3d_detail was the best of three new versions, so it gets a run of
its own against gnn_v3c_k2 on 44 new seeds (100-143), the convergence test and the validation runs on the 6 validation
logs. Decided before the run: confirmed if gnn_v3d_detail is ahead with p < 0.05 at 10 s of the convergence test and in
the full objective of the validation runs; 60 s and F1 say whether it lasts to the end.

```bash
python GNN/run_v3d_confirm.py --memory-gb 280
```

Results to read: `GNN/results/v3d_confirm_convergence`, `GNN/results/v3d_confirm_validation`.

**Confirmed** (UCloud, 5 Dec 2026; 528 + 528 runs ok). gnn_v3d_detail against gnn_v3c_k2, 44 new seeds:

| | gen 10 | 10 s | 30 s | 60 s | Validation F1 | Full objective (validation) | Time to 95 % |
|---|---|---|---|---|---|---|---|
| gnn_v3d_detail - gnn_v3c_k2 | +0.22 (p .005) | +0.20 (p < .001) | +0.17 (p .003) | +0.15 (p .014) | +0.0023 (p .017) | +0.21 (p < .001) | 7.7 s against 8.3 s |

- Both decided criteria are met (10 s, the validation runs' full objective), and the gain lasts to the end (60 s, F1).
  Precision +0.0031 (p .001), generalization +0.0047 (p .046), simplicity +0.0033 (n.s.); mean F1 0.9849 against
  0.9826; ahead on every log in the full objective, largest on Receipt (+0.61) and BPIC15_1f (+0.32); the one loss
  HospBilling's F1 (-0.0014, p < .001; its full objective +0.09). The GNN's share of the run unchanged (7.3 %).

### GNN v3

**GNN v3 = `gnn_v3d_detail`** (chosen 5 Dec 2026; `GNN/versions/gnn_v3`, the same settings): GNN v2's models
(v1d_tree + v2b2, tau and eps 0.1) with the final choice on the full log (A, `final_selection` full), always two
mutations per mutated child (`mutation_count` 2), the second mutation chosen by v1d_tree with the second-step detail
model v3d (`gnn_step_model`, `gnn_step_detail_model`). Its steps, each chosen on the validation logs:

| Step | Version | Against the step before (validation logs, 60 s) |
|---|---|---|
| GNN v2 | gnn_v2b2 | - |
| + A: the final choice on the full log | gnn_v2_full | no F1 outliers below 0.9 (GNN v2: 3); F1 +0.0125 (p .63) |
| + always two mutations | gnn_v3c_k2 | three runs: +0.20, +0.22, +0.23 at 60 s (p <= .023) |
| + the second-step detail model | gnn_v3 (gnn_v3d_detail) | +0.12 at 60 s (p .15); confirmed on 44 new seeds: +0.15 (p .014), F1 +0.0023 (p .017) |

On the benchmark logs (the test set): `tests/final/run_final_v3.py` runs the baseline, the baseline + A, GNN v2 and
the three steps to GNN v3 in one job (the benchmark and the convergence test, 22 seeds; `--main-only`: baseline, GNN
v2, GNN v3); results in `GNN/results/v3_benchmark`, `v3_convergence`.

```bash
python tests/final/run_final_v3.py --memory-gb 280 --memory-share 1.0
```

**Results on the benchmark logs** (the test set, first run after the choice; 5 Dec 2026; 22 seeds, 1320 + 1320 runs;
2 of gnn_v3c_k2's pm4py evaluations timed out). Benchmark (stagnation stop) and convergence test (60 s):

| Version | Mean F1 | F1 >= 0.95 | Full objective vs baseline | Objective at 60 s vs baseline | Time to 95 % |
|---|---|---|---|---|---|
| baseline | 0.9733 | 79 % | - | - | 12.4 s |
| baseline + A | 0.9744 | 89 % | +0.26 (p .004) | +0.34 (p .004) | 13.4 s |
| GNN v2 | 0.9772 | 85 % | +0.16 (p .07) | +0.21 (p .015) | 4.6 s |
| + A (gnn_v2_full) | 0.9825 | 98 % | +0.65 (p < .001) | +0.64 (p < .001) | 6.8 s |
| + always two (gnn_v3c_k2) | 0.9830 | 97 % | +0.74 (p < .001) | +0.76 (p < .001) | 5.8 s |
| + second-step detail model = GNN v3 | 0.9833 | 98 % | +0.74 (p < .001) | +0.77 (p < .001) | 5.3 s |

- GNN v3 against GNN v2: F1 +0.0060 (p < .001), full objective +0.58 (p < .001), +0.56 at 60 s (134 / 56 pairs, p <
  .001), simplicity +0.011 (p .02), generalization +0.014 (p .004); against the baseline + A: F1 +0.0089, full
  objective +0.48 (both p < .001). Mean F1 rank: gnn_v3c_k2 2.1, GNN v3 2.9, GNN v2 + A 3.1, GNN v2 4.0, baseline + A
  4.2, baseline 4.7 (Friedman p .016).
- The steps on the test set: A gives the most (F1 +0.0053, full objective +0.49, 60 s +0.43; all p < .001; 2013-i +3.03
  in every seed: the L_f / L mismatch), always two a little more (F1 +0.0004, p .009; full objective +0.08, p .03; 60 s
  +0.13, p < .001), the second-step detail model nothing measurable (F1 +0.0002, p .54; full objective +0.002; 60 s
  +0.00), although it was confirmed on the validation logs. GNN v3 stays as chosen: picking another version now would
  be choosing on the test set.
- Runs whose best tree fell by more than 1 point on the full log: baseline 29, GNN v2 26, GNN v3 1.
- A's cost on the two largest logs: the first judgement on the full log (after generation 0, to know the cost per node)
  takes ~7 s on 2019 (A versions are still at the first population at 5 s, 76 against 92 at 10 s; caught up by 20 s,
  which is why GNN v3's 10 s mean against GNN v2 is -1.16 while its median is +0.20), and the reserve for the final
  choice (capped at 12 s) leaves 48 s of search on 2019 and 2017. On 2017 GNN v2 + A ends below GNN v2 (91.69 against
  92.25), GNN v3 above it (92.37).
- The GNN's share of a run: GNN v3 8.7 % (highest 15 %), GNN v2 4.0 %.

### A with a time budget

A as first built took too much time on the largest logs: about 7 s for the first champion's judgement after the first
generation (2019), and a reserve of up to 12 s (2017, 2019), where its final check then took 18-20 s and gained nothing
(2019 +0.04, 2017 -0.56); on the other 8 benchmark logs its check took 0.01-1.3 s, and that is where its gain is. Since
5 Dec 2026 `final_selection` full is A with a fixed budget (`src/GeneticAlgorithm.py`, the first version is
`full_reserve`):
- the search stops at 97.5 % of the time limit (the budget, 2.5 %: 1.5 s of 60 s); nothing is judged or estimated
  during the run;
- at the end the full log is set up for the judging (from the activity sequences only: the same scores, about twice
  as fast) and the candidates are judged as before (the newest, then 1, 2, 3, 5, 8, 13, ... back, then the first
  champion) while the budget lasts; a judgement that has started is finished;
- if the setup alone took more than half the budget (the largest logs, where one judgement takes seconds), nothing is
  judged: the run returns its best tree on the filtered log, as GTM.
- Replayed on the runs of `tests/final/run_final_v3.py` with each run's judgement times, 1.5 s keeps every champion A
  chose on the validation logs and on the benchmark logs except 2017 and 2019 (where A gained nothing); 1.2 s would
  have missed 2 RTF runs. The first champion stays a candidate: on 2013-i A chose it in all 22 runs (its +3 points).
- The test (`tests/final/run_final_v3_budget.py`): the validation logs (gnn_v3 with the first A against the budgeted
  A, 22 seeds), then the benchmark and the convergence test on the benchmark logs with every version of
  `tests/final/run_final_v3.py` (now with the budgeted A) and gnn_v3_reserve (`--main-only`: baseline, GNN v2, GNN v3,
  gnn_v3_reserve). The change was motivated by the first benchmark run's times, so this is not a first run on the test
  set.

```bash
python tests/final/run_final_v3_budget.py --memory-gb 280 --memory-share 1.0
```

Results to read: `GNN/results/v3_budget_val_convergence`, `v3_budget_val_validation`, `v3_budget_benchmark`,
`v3_budget_convergence`.

**Results** (UCloud, 6 Dec 2026; 264 + 264 validation runs and 1540 + 1540 benchmark runs ok, 3 pm4py evaluations timed
out). The budgeted A (gnn_v3) against the first A (gnn_v3_reserve):

| | 10 s | 60 s | F1 | Full objective | Time to 95 % | Run time (stagnation stop) |
|---|---|---|---|---|---|---|
| Validation logs | -0.04 | -0.03 | +0.0007 (p .23) | -0.06 (p .41) | 6.6 s against 6.8 s | 21.6 s against 22.5 s |
| Benchmark logs | +2.06 (p < .001) | +0.03 (p .97) | -0.0002 (p .95) | -0.01 (p .84) | 4.7 s against 6.2 s | 14.9 s against 19.1 s |

- The same quality, no log significantly different; much less time where A was slow: 2019 +17.6 and 2017 +3.3 at
  10 s, 2017 +0.58 at 20 s (p .006); runs with the stagnation stop 2017 44.5 s instead of 60.9 s (the first A ran
  over the limit), 2019 22.3 s instead of 46.8 s.
- Skipped (the setup took more than half the budget): 2017 and 2019 in all 22 runs (setup 1.2 and 2.4 s), RTF in 10
  of 22 (setup ~1 s) without a measurable loss there (60 s 0.00, F1 -0.0007, n.s.), HospBilling in 7 of 22 on the
  validation logs (its setup 0.46 s in most runs, 1.1-1.5 s in these). The final check otherwise 0.01-1.5 s.
- The steps with the budgeted A (benchmark, against the step before): A +0.28 at 60 s (p .002), F1 +0.0053 (p <
  .001); always two +0.17 at 60 s (p .002), F1 -0.0004, simplicity +0.010 (p .03); the second-step detail model +0.05
  at 60 s (p .17), +0.11 at 20 and 30 s (p .005, .03), full objective +0.10 (p .015), F1 +0.0014 (p .15).
- GNN v3 (budgeted A) against GNN v2: F1 +0.0063, full objective +0.59, +0.50 at 60 s, simplicity +0.014 (p .003);
  against the baseline: F1 +0.0085, +0.87 at 60 s; against the baseline + A: F1 +0.0044 (p .004), +0.42 at 60 s.
  Mean F1: baseline 0.975, baseline + A 0.979, GNN v2 0.977, + A 0.982, + always two 0.982, GNN v3 0.983 (first A
  0.983). Full-log drops: baseline 29 runs, GNN v2 24, GNN v3 1. The GNN's share of a run 9.2 %.

### The final comparison: the GTM paper's GTM against ours, with and without GNN v3

Set up 6 Dec 2026: GNN v3 (`gnn_v3`) is the GNN and the baseline + A (`baseline_full`) the baseline, so the four
versions are a 2 x 2 of the GTM (the paper's published code or ours) and the GNN (without or with GNN v3):

| Version | GTM | GNN | Folder |
|---|---|---|---|
| original | the GTM paper's published code with its hyperparameters (`tests/original_gtm`) | - | `GNN/versions/original` |
| original_gnn | the same | GNN v3's mutation choice | `GNN/versions/original_gnn_v3` |
| ours | ours with A (the final choice on the full log, budgeted) and the fast evaluation (third job, 7 Dec) | - | `GNN/versions/baseline_full_fast` (first job: `baseline_full`, second: `baseline_full_direct`) |
| ours_gnn | the same | GNN v3 | `GNN/versions/gnn_v3_fast` (first job: `gnn_v3`, second: `gnn_v3_direct`) |

- ours and ours_gnn differ only by the GNN: GNN v2's models (v1d_tree + v2b2), always two mutations, the second by
  v1d_tree with the second-step detail model v3d. original_gnn adds exactly these to the paper's GTM. A is a change
  to GTM (`baseline_full` has it too), so the paper's GTM keeps returning its best tree on its filtered log.
- In the paper's GTM (`tests/original_gtm/original.GNNTournamentMutator`): its tournaments and crossovers, then one GNN
  call for every child to be mutated (with its probability 0.8), the second mutation of those children in one more
  call; moves and removals with chosen details are applied by `original.apply_detail` (the same trees as ours,
  checked by `tests/test_gnn.py`, except that a node only leaves its parent when the original's validity rule allows
  it, as in the original's own mutations). The GNN sees the tournament's best parent's objective and crossover = True.
- Local check (10 s runs, 2020-rfp and 2013-i, 2 seeds): all four versions run in both tests; the GNN's share of a
  run 4 % in the paper's GTM, 16 % in ours (2 local cores).
- The test (`tests/final/run_final_original_v3.py`, 22 seeds, 60 s, stagnation 50 in the benchmark, the full 60 s in
  the convergence test): paired tests of every version against original, ours_gnn against ours and against
  original_gnn, and original_gnn against ours.

- Run again 7 Dec 2026 with the direct evaluation in our GTM (README "Direct evaluation": the same net built
  without pm4py, 1.4-1.6x more generations per second): ours = `baseline_full_direct`, ours_gnn = `gnn_v3_direct`;
  the paper's GTM, with and without the GNN, keeps its own evaluation code. Local check (Receipt, 1 seed, 10 s): all
  four run in both tests. `--evaluation usual` gives the first job's versions and folders.

- Third job, 7 Dec 2026, with the fast evaluation in our GTM (README "Fast replay": the direct evaluation's net replayed
  by our own replay, src/FastReplay; the same scores to the last bit, runs 2-10x faster): ours = `baseline_full_fast`,
  ours_gnn = `gnn_v3_fast`. And with the new test design: each run without a time limit (stagnation 50), the whole
  runs in `<folder>_no_limit`, the same runs stopped at 60 s in `<folder>` (tests/README.md). The job first checks the
  installed replay (`tests/test_fast_replay.py`). Local check (Receipt, 1 seed, cut at 10 s): all four run in both
  tests. `--evaluation direct` / `usual` give the second / first job's versions and folders.

```bash
pip install ./src/FastReplay                                                    # once, on the machine of the job
python tests/final/run_final_original_v3.py --memory-gb 280 --memory-share 1.0   # fast evaluation (default)
```

Results to read: `GNN/results/final_original_fast_benchmark` and `final_original_fast_convergence` (the runs stopped
at 60 s), `..._no_limit` (the whole runs); the second job: `GNN/results/final_original_direct_*`, the first job:
`GNN/results/final_original_benchmark`, `final_original_convergence`.

### Model size: smaller and bigger models (validation logs)

Set up 6 Dec 2026. Does a bigger GNN improve GTM's results, and does a smaller one keep them while making GTM faster?
GNN v3's three models (the action model v1d_tree, the detail model v2b2, the second-step detail model v3d; all
48 wide x 4 layers, ~91k-101k parameters) are trained again at other sizes with their own recipes on the same data,
and every size runs in GTM as GNN v3 with only the models changed (`GNN/versions/gnn_v3_<S>`).

| Size | Action model | Detail models | Note |
|---|---|---|---|
| 16 x 2 (h16l2) | 6.1k | 7.4k | ~15x smaller |
| 32 x 3 (h32l3) | 31.8k | 36.5k | ~3x smaller |
| 48 x 4 (h48l4) | 90.8k | 101k | the control: GNN v3's size, retrained the same way |
| 96 x 4 (h96l4) | 357k | 396k | wider |
| 64 x 6 (h64l6) | 234k | 252k | deeper (a node sees 6 steps of the tree instead of 4) |

- Per size: v1d_tree_S (`GNN/train.py`, v1d, tree only, as v1d_tree), v2b2_S (`GNN/train_details.py` on v2b + v2b2,
  the encoder started from v1d_tree_S, since v2b2's start v1_tree exists only at 48 x 4), v3d_S (fine-tuned from
  v2b2_S on v3d, as v3d). The sizes train in parallel; early stopping on the same validation data as before.
- The control (48 x 4 retrained) is the reference of the paired tests, so the comparison is between sizes trained the
  same way; gnn_v3 (the original models) runs too. If a dataset is missing on UCloud the runner records it again with
  the command that made it first (`GNN/results/size_offline.md` lists what was made); the control then also shows
  what recording and retraining alone change.
- What a smaller model can save: the GNN is ~7 % of a validation run (9 % on the benchmark), and of the GNN's time
  the forward pass is only about a third (the input graphs ~42 %, sampling 10-12 %: `claude/gnn_speed.md`). Local
  check (Receipt, 2 cores, untrained models): 4.0 ms per GNN call at 16 x 2, 6.0 at 48 x 4, 11.4 at 96 x 4. So a
  smaller model can make a run at most a few % faster, and a bigger one costs a few % more GNN time per run (fewer
  generations in the 60 s).
- Offline (`size_offline.md`): parameters, best epoch, training minutes and the validation metrics of every model.
  Online: the convergence test (full 60 s, F1 over time) and the validation runs (stagnation 50; F1, run time,
  `gnn_summary.md`: ms per GNN call and the GNN's share of the run), the 6 validation logs, 22 seeds.
- Local check (`--quick`: 2 epochs x 10 steps on a tiny recording): all sizes train, export, load in GTM and run in
  the validation test; the compiled forward pass matches NumPy at 16 x 2, 32 x 3, 96 x 4 and 64 x 6
  (`tests/test_gnn.py`).

```bash
python GNN/run_size.py --memory-gb 280                                # everything (~2-3 h if the data is there)
python GNN/run_size.py --steps data --dry-run                         # what data would be recorded again
python GNN/run_size.py --sizes 16x2 24x3 48x4 128x4 --memory-gb 280   # other sizes (keep 48x4, the control)
```

Results to read: `GNN/results/size_offline.md`, `GNN/results/size_convergence`, `GNN/results/size_validation`.

### Surrogate: which children are worth evaluating? (step 2 of cheaper evaluation)

Set up 7 Dec 2026, on top of the direct evaluation ([README](../README.md#-direct-evaluation)). Evaluating children is
most of a run's time; a GNN that predicts a child's worth before it is evaluated could let GTM evaluate only the
promising ones (step 3, not built yet). This step only records data, trains the surrogate and judges it offline.

- Data (`GNN/record_surrogate.py`): GNN v3 runs as used (`gnn_v3_direct`, 60 s, stagnation 50); a hook in the mutator
  (`Mutator.child_recorder`) keeps every child that enters the population, i.e. every child GTM evaluates, with its
  exact objective, its best parent's objective, the crossover flag and its number of mutations. No extra evaluation.
  Generations 0-9 and then every 3rd, at most 3,000 children per run. Training logs (`s1`, seeds 8000+) and the 6
  validation logs x 4 seeds (`s1_val`, seeds 9000+).
- Samples (`GNN/dataset_surrogate.py`): the child's graph with its best parent's objective and the crossover flag (as
  the chooser sees a tree), the exact change of the simplicity terms (10 arc degree + 10 refined simplicity, from
  `src/TreeNet.simplicity_terms`: no replay) and the targets (objective change; replay change = objective change -
  simplicity change; improves = change > 0.05).
- Model (`GNN/model.ValueGNN`, NumPy `src/gnn/infer.SurrogateModel`): GNN v3's encoder (started from v1d_tree) on the
  child; a head on [virtual node, mean and max of the nodes, global features, simplicity change] gives an improve
  logit and the predicted replay change; the predicted objective change = predicted replay change + exact simplicity
  change. Trained on whole generations: BCE on improves, Huber on the replay change, ListNet within a generation.
- Gate (`GNN/train_surrogate.py`, pre-registered before any real result): per generation of the validation runs,
  evaluate only the surrogate's top 50 %; it must (1) close at least half of the gap between random and the best
  possible ranking in the share of improving children kept, (2) at least 0.4 of it at generation >= 50, (3) keep more
  than ranking by the exact simplicity change alone, (4) cost less than a quarter of an evaluation per child. Report
  with 25 / 50 / 75 %, AUC, Spearman, by stage and log: `GNN/results/surrogate_offline.md`.
- Local check (2 logs for training, BPIC15_4f for validation, 20 s runs, 2 epochs): every step runs; 0.39-0.48 ms per
  surrogate call vs 10 ms per evaluation on BPIC15_4f (1.9 ms on Receipt/HospBilling); NumPy = PyTorch (3.8e-6);
  the simplicity change alone was already a strong score there.

```bash
python GNN/run_surrogate.py --memory-gb 280          # record, record_val, samples, train (+ report); ~1 h
```


### Room for the new mutation types on GNN v3's trees

The new mutation types (`src/MutationChoice.py`, `tests/final/run_mutations.py`) were tested with GTM's random
choice only. A GNN could learn where they help, so before training a GNN with new action slots
`GNN/headroom_mutations.py` measures what there is to learn: GTM runs with GNN v3 (`GNN/versions/gnn_v3_fast`, no
time limit, stagnation 50, seeds 3000+) on the 6 validation logs, and for the best tree at generations 10, 25, 50 and
the last one every single mutation of each type evaluated on L_f: GNN v3's types (swap, removal and move with every
detail, loop of a leaf on either side) and the new ones (swap keeping the order, optional part XOR(x, tau), loop of a
block on either side, reorder of neighbours in a sequence). Per tree: does an old type improve it (gain above 0.05),
does a new type improve it with a model no old mutation makes ("new adds"), and does only a new type improve it
("only new"; trees where every old mutation was evaluated). Decision: retrain the GNN with new slots only if the new
types add improvements where the old ones have none, mainly on the trees where the runs got stuck.

```bash
python GNN/headroom_mutations.py --memory-gb 280     # -> GNN/results/mutations_headroom (summary.md); ~45-60 min
```

Results (UCloud, 9 Dec 2026; `GNN/results/mutations_headroom`): 48 runs, 155 trees, every old mutation evaluated
on every tree.

| Trees | n | Old improves | New improves | New adds | Only new |
|---|---|---|---|---|---|
| all | 155 | 70 % | 23 % | 17 % | 1 % |
| early (generation <= 10) | 48 | 88 % | 60 % | 50 % | 2 % |
| middle | 81 | 69 % | 6 % | 2 % | 0 % |
| stuck (last generation) | 26 | 42 % | 4 % | 4 % | 0 % |

Share of a type's mutations that improve the tree (early / stuck): block loop 8.6 % / 0.34 %, reorder 3.4 % / 0,
swap keeping the order 1.6 % / 0, optional 0.23 % / 0; old: swap 2.3 % / 0, removal 1.5 % / 0, move 1.2 % / 0.12 %
(42 % of stuck trees have an improving move). The best gain of a new type beats the best old one by more than 0.05 on
3 trees (2 early, 1 stuck: Receipt, +0.11 against +0.05). Reading: the new types help early, where the old ones
already improve almost every tree, and add nothing where GNN v3 gets stuck, so a GNN with new slots has nothing to
learn there: not retrained (decision rule above). This also fits the random-choice test: there the gains came from
where runs go early on BPIC15_2f.

### Local search when a run is stuck (built, not tested)

The same test showed that an old mutation still improves 42 % of the trees where GNN v3's runs stopped: the runs end
next to better trees they did not draw. `local_search` = stuck (`src/LocalSearch.py`, 9 Dec 2026; main README) lets
such a run evaluate every single mutation of its best tree, climb while a step gains more than 0.05, and go back to
the GA when that improved the tree. Not tested and not used (decided 9 Dec): it would cover up that the GNN does not
find these mutations near the end of a run instead of the GNN learning to find them (next section). The option stays,
off by default (versions `GNN/versions/baseline_ls`, `gnn_v3_ls`; `tests/final/run_local_search.py`).

### The stuck model: GNN v3's mutations while a run is stuck (no gain, not used)

Tested on UCloud (9 Dec 2026): no gain worth keeping; GNN v3 stays as it is (the option stays, off by default).

Near the end of a run GNN v3 ranks the improving mutations about as low as chance: on GNN v2's stuck trees the first
improving one sat at median rank ~800 of ~2,100 (GNN v3a step 0), and an old mutation still improves 42 % of the trees
where GNN v3's runs stopped. GNN v3b trained both models on trees of every stage: better offline on the last trees
(rank 864 -> 479), but slower early in real runs. The stuck model keeps the early part of a run as it is: once the best
tree has not improved for 10 generations (setting `gnn_stuck_after`; `src/Mutator.py`), a child's first mutation is
chosen by a separate pair of models trained only on the trees where GNN v3's runs are stuck; as soon as the best tree
improves, GNN v3 chooses again. A stuck tree's improvement is one mutation, so the main version gives a mutated child
one mutation while stuck (`gnn_stuck_count` 1).

- Data (`GNN/record_stuck.py`): GNN v3 runs (`gnn_v3_fast`, 120 s, stagnation 50) on the training logs (seeds from
  8000; 8 per real log, 24 PDC logs per year, 300 synthetic); the best tree when the run has gone 10, 20, 30 and 40
  generations without improvement (in every stuck phase) and where it stopped, every whole mutation labelled on L_f as
  in GNN v3b (`record_v3b._label`); the validation logs the same with 8 seeds (`stuck_val`).
- Models: the detail model `stuck` fine-tuned from v2b2 and the action model `stuck_tree` fine-tuned from v1d_tree
  (the action model on the moves and removals relabelled with the new detail model), early stopping on `stuck_val`;
  the start is kept if training does not beat it.
- Offline check (`GNN/eval_v3b.py --stuck`): the rank of the improving mutations of the validation logs' stuck trees,
  GNN v3's first-step models against the new pair and the mixed pairs (`GNN/results/stuck_offline`; optimistic:
  `stuck_val` is also the early-stopping data).
- Test: convergence and validation runs on the 6 validation logs, 22 seeds; versions `gnn_v3_fast` (the reference),
  `gnn_v3_stuck1` (one mutation while stuck, GNN v3's models: the control), `gnn_v3_stuck` (one mutation, the stuck
  model), `gnn_v3_stuck_action` / `gnn_v3_stuck_detail` (only one of the two models new), `gnn_v3_stuck2` (the stuck
  model with GNN v3's two mutations); paired tests against `gnn_v3_fast`, `gnn_v3_stuck1` against the three versions
  with new models, `gnn_v3_stuck` against `gnn_v3_stuck2` (`GNN/results/stuck_convergence`, `stuck_validation`).
  Every run of our GTM now records its stuck phases (`stuck_*` in `table_runs.csv`): how often it went 10 generations
  without improvement, how often it got out with an improvement, the generations and children made while stuck, and
  how many of those children beat their best parent by more than 0.05.

```bash
python GNN/run_stuck.py                     # record, record_val, ..., gate, convergence, validation, recompute
python GNN/run_stuck.py --main-only         # the test with gnn_v3_fast, gnn_v3_stuck1 and gnn_v3_stuck only
python GNN/run_stuck.py --quick             # a small trial of every step (delete its folders before the real run)
```
