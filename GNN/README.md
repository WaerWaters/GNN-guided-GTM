# GNN-guided mutations

GTM picks the type and the place of each mutation at random. The GNN picks them instead: from the tree and the
filtered event log L_f it scores every allowed mutation, and GTM samples from those scores. **GNN v1** is the model
`GNN/models/v1_tree` (no activity nodes) with temperature 0.1 and exploration share 0.1, run with the baseline's
hyperparameters (`GNN/versions/gnn_tree_t01`); its results are [below](#results-of-gnn-v1). **GNN v2**
(`GNN/versions/gnn_v2b2`) adds a second model that chooses where a move or a removal puts its block and in which
shape, and an action model trained for those chosen details ([GNN v2](#gnn-v2)). The plans, with the phases and
their gates, are in the project's plan documents.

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
| `GNN/models/v1_tree/` | GNN v1: `model.pt` (PyTorch), `weights.npz` (what GTM loads), `config.json`, training history |
| `GNN/models/v1d_tree/`, `v2b2/` | GNN v2: the action model and the detail model (`v2b/`: the first detail model, used to record v2b2's data) |
| `GNN/results/` | the results of GNN v1 (phases 5 and 6, the GTM paper's GTM with and without it) and of GNN v2's tests |
| `GNN/data/<dataset>/` | each recording's `runs.csv` and `summary.md` (and the relabelling's); the run files themselves are not in git |
| `tests/original_gtm/`, `tests/final/run_final_original.py` | the GTM paper's published GTM, with and without the GNN |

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
- Not yet run on the benchmark logs (the test set).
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
