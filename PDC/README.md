# Process Discovery Contest

This section checks how our miners would score in the Process Discovery Contest (PDC). It runs them on the PDC 2025
data set and scores them the way the contest scores a submitted model. The question it answers: could GNN-guided GTM
compete in [PDC 2027](https://icpmconference.org/2027/process-discovery-contest/) (submission deadline 8 January
2027)?

Not pursued (6 Dec 2026). Its code (`pdc.py`: the data set, alignment costs, the classification, the score and the
contest's example miners; `run_pdc.py`: download, calibrate, references, discover, summary) was removed in the cleanup
of 10 Dec 2026; a copy of the repository just before the cleanup is `backup_before_cleanup_2026-12-10.zip`
(git-ignored, on the PC). Its results stay:

| File | What it holds |
|---|---|
| `results/<name>/` | `scores.csv` (one row per miner and training log), `calibration.csv`, `summary.md` |

## The contest

- **Data.** 96 configurations of one synthetic model, named `pdc2025_ABCDEF`:
  - A: long-term dependencies
  - B: loops (none, simple, complex)
  - C: OR constructs
  - D: invisible tasks
  - E: optional tasks
  - F: duplicate tasks

  Each configuration has three training logs of 1000 traces, `pdc2025_ABCDEFGH`, with GH = 00 clean, 10 noisy, or 11 noisy with 20 traces marked positive and 20 marked negative. It also has a test log, a base log and a ground-truth log.
- **Score.** A model is discovered from each of the 288 training logs. A test trace is classified positive when it fits the model strictly better than the base trace at the same position.
  - P is the share of truly positive test traces classified positive.
  - N is the share of truly negative ones classified negative.
  - F = 2PN / (P + N).
  - The end score is the mean F over the 288 logs.
- **Published results on PDC 2025** (end score %): Pyrrhus 91.8 (winner 2024 and 2025), UiPath 89.0, DisCoveR 84.1, Trace 84.0, Directly Follows 49.5, Flower 0.0. On the PDC 2027 data set Pyrrhus scores 91.9 and Trace 82.1.

## How "fits better" is decided

The contest does not say. Both rules below use optimal alignments (pm4py), where a log move and a visible model move cost 1 each and invisible moves are free. Both are computed:

| Rule | Test trace positive when | Evidence |
|---|---|---|
| **cost** (main score) | its alignment cost is strictly lower than the base trace's | Reproduces the contest's published Trace scores on PDC 2025 exactly: end score 84.0 %, P 78.2 %, N 91.1 %. The fitness rule gives 91.4 % there. |
| fitness | its alignment fitness, 1 − cost / (trace length + the model's shortest visible run), is strictly higher | Reproduces the ground-truth logs with the true models (`calibrate`). The cost rule does not: one true model gave 953 of 1000 traces. |

So the ground truth appears to be computed with fitness, but the contest's scoring of discovered models matches cost. The cost rule is the main score. It is worth asking the organizer (Eric Verbeek, h.m.w.verbeek@tue.nl) to confirm before relying on it.

The `calibrate` and `references` steps make these checks on every run.

## Alignments

pm4py's A* alignments are far too slow on some of GTM's models. On models of the loop configurations, A* aligned only
28 of 60 traces in 4 minutes. `pdc.TreeAligner` computes the same optimal costs directly on the process tree. It
works because GTM's trees contain every activity at most once, so an event can only be matched by the one leaf with
its label:

- **AND:** the children align their own events independently.
- **SEQ and LOOP:** the trace splits into consecutive segments, found by dynamic programming over a table of costs
  per tree node and segment.
- **XOR:** takes its cheapest child.

It is exact and takes about 0.1–0.4 s for all ~1,800 test and base traces of a model, compiled with numba. Checked
against pm4py's A* on 8 models: no difference on any trace A* finished. The runner repeats this check on 10 traces
of every discovered model (`--check`, reported in `summary.md`).

pm4py's A* is still used for the true models in `calibrate`, and for a tree with an activity twice (never the case
for GTM). A trace it does not align within the time limits (30 s per trace, 1800 s per model) counts as fitting
worse than every aligned trace.

## How it was run (the code was removed on 10 Dec 2026)

```bash
python PDC/run_pdc.py                       # all steps, GNN v3 and the baseline, 60 s per run
python PDC/run_pdc.py --versions gnn_v3=GNN/versions/gnn_v3 baseline=GNN/versions/baseline_full \
    original=GNN/versions/original          # also the GTM paper's GTM
python PDC/run_pdc.py --steps summary       # rebuild summary.md
python PDC/run_pdc.py --logs 6 --time-limit 10 --out PDC/results/smoke   # a short check
```

- **Data.** The data is downloaded into `GNN/GNN_training/event_logs/contest/pdc2025/` (about 19 MB) and checked against the published md5 sums. Without internet, put the five zip files from the [data set page](https://doi.org/10.4121/7212a73a-1eac-4a08-8c01-973dca020822.v1) in `.../contest/pdc2025/zips/`.
- **Requirements.** It needs pm4py and scipy. Numba is optional: it speeds up the Trace miner.
- **Time.** On 48 vCPUs, expect about 20–30 minutes with the default versions. Each GTM run is up to 60 s (stagnation stop 50) plus a short alignment check. The calibration with pm4py on the 96 true models takes up to about 6 minutes for the hardest configurations.
- **Leakage.** GNN v3's training data included some PDC 2025 training logs (the logs named in `GNN/data/{v1,v1d,v2b,v2b2,v3d}/runs.csv`). `summary.md` therefore also gives the scores on the logs the GNN never saw.

## What this test does not cover

- **The submission.** A real submission is a `Discover.bat` run on the organizers' Windows machine. It would have to run Python with pm4py, numba and the compiled replay extension, and write a PNML file.
- **The time limit.** The contest allows an average of 10 minutes per training log, discovery and classification together. Here the discovery time is set by `--time-limit`.

## Results on PDC 2025 (UCloud, 6 Dec 2026; `results/pdc2025/summary.md`)

GNN v3 and the baseline (60 s runs, stagnation stop 50, seed 0) score about 51 % under the cost rule. That is level
with the Directly Follows example miner and far below the Trace example miner (84.0 %) and the winner (91.8 %).

| Miner | End score (%) | P (%) | N (%) | Discovery (s) |
|---|---|---|---|---|
| Pyrrhus (published, winner) | 91.8 | 91.7 | 91.9 | |
| Trace (ours; published 84.0) | 84.0 | 78.2 | 91.1 | |
| Directly Follows (published) | 49.5 | 36.7 | 89.0 | |
| baseline | 51.9 | 42.3 | 81.9 | 25.3 |
| gnn_v3 | 50.6 | 40.3 | 78.3 | 17.3 |

- **The test is faithful.**
  - The Trace miner gets exactly the published 84.0 % on all 288 logs (cost rule).
  - On the true models, the fitness rule matches the ground truth on all 96,000 traces except 2 traces that were
    not aligned in time; the cost rule matches 99.85 %.
  - The tree aligner and pm4py's A* agreed on all 5,760 checked traces of the 576 discovered models.
- **Where GTM loses: positive accuracy (40–42 %).** A positive test trace has to fit strictly better than its base
  trace. GTM's models are too general, so test and base traces often fit equally well. The fitness rule, which
  separates equal costs by trace length, gives 76–79 % (Trace there: 91.4 %).
- **Every log type scores about the same:** clean, noisy and pre-classified all land between 49 and 52 %.
- **By model feature:**
  - No loops: 68–71 %. Simple loops: 44–47 %. Complex loops: 38–40 %.
  - Duplicate tasks: 44–47 % against 57 % without.
  - Long-term dependencies make no difference for GTM (50.5 vs 50.6 %).
  - GTM beats the Trace miner on only 8 of the 288 logs, all from the no-long-term-dependency, simple-loop,
    OR configurations (`01100x`, `01110x`, `01111x`).
- **The filter keeps very little:** a median of 33 of about 700 variants (6–79). F falls as more variants are
  kept (correlation −0.63 to −0.72; more varied logs are also harder). The objective on L_f barely predicts F
  (correlation 0.16–0.24).
- **GNN v3 against the baseline:** −1.3 points (p 0.04; 135 logs worse, 95 better). GNN v3 reaches a higher
  objective on L_f (median 92.7 against 91.6) and stops sooner (17 against 25 s), but that does not carry over to
  this score.
- **On the 249 logs the GNN never saw:** the same (gnn_v3 50.7 %, baseline 51.7 %).
