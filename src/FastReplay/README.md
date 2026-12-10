# FastReplay

The token-based replay of [FastTokenBasedReplay](../FastTokenBasedReplay/README.md) (`calculate_fitness(log, net,
False, False)` and `calculate_precision(log, net)`) on a Petri net of numbered places and transitions: the same
fitness and precision to the last bit, 10-40x faster. Our GTM uses it with `evaluation` = `fast` (a column of the
parameters file, or `GTM.py --evaluation fast`); the GTM paper's code keeps FastTokenBasedReplay.

## Install

```bash
pip install ./src/FastReplay
```

Needs a C++17 compiler (on Windows the MSVC Build Tools); scikit-build-core, CMake and pybind11 are fetched
automatically. Run it again after changing `src/fast_replay.cpp`. The code imports the installed package
(`import FastReplay`).

## Use

```python
import FastReplay
log = FastReplay.Log([["a", "b"], ["a", "c"]])                  # the traces' activity sequences
net = FastReplay.Net(places, transitions, arc_src, arc_dst)    # names in order; arc ends: place p >= 0, transition -(t + 1)
fitness, precision = FastReplay.evaluate(log, net)              # fitness=False / precision=False: None for that one
```

Silent transitions are those whose name starts with `tau`; the initial marking is one token in the place `source`,
the final marking one in `sink` (as the nets of `src/TreeNet.py`; `TreeNet.net_lists(tree)` gives the four lists).
`Net.supported` is False (with `Net.reason`) for a net it does not reproduce: two transitions or two places with one
name, a place and a transition with one name, an arc between two places or two transitions, no place `source` or
`sink`; `evaluate` then raises ValueError, and `src/Objective.py` uses FastTokenBasedReplay for that tree. The same
for the precision of a log with an empty trace (FastTokenBasedReplay reads the first event of every trace there).
FastTokenBasedReplay's errors come with its messages (`Transition not found: X`, ...), fitness first.

## Why it is faster, and why the scores are the same

FastTokenBasedReplay keeps every name as a string: it finds a place or transition by scanning all of them, scans every
arc to see whether a transition can fire, copies the whole net (all its strings) for each try to enable a transition
with silent transitions, and keeps markings as string maps. Profiled on trees from real GTM runs (7 Dec 2026,
callgrind) that overhead was nearly all of its time: about 52,000 CPU instructions per event on BPIC15_2f.

FastReplay runs the same algorithm, in the same order, on numbers: each transition has its input and output places,
a marking is a vector of token counts, and a try copies only that vector. Everything the scores depend on is kept as
the library has it:

- the silent paths between places: the same depth-first search from every place over the arcs in their order,
  keeping a path only when it is strictly shorter, to depth 50;
- the candidate silent sequences of a try: from every place with a token too many to every place missing one, both
  in the order of the place names, in a set ordered by length only (so of the sequences of one length only the first
  is kept), tried shortest first; a sequence fired as far as it goes; 10 passes to enable a transition, 3 to reach
  the final marking;
- the visible transitions eventually enabled (precision): the transitions in their order, each with the first
  marking it was found enabled in, at most 100;
- the escaping edges against the log's prefixes, as the library builds them (activities joined with commas, so
  activities containing commas are treated as it treats them);
- every count and both formulas; the traces counted once per distinct trace and multiplied by how often it occurs.

The library's caches (by marking) only spare work that gives the same answer; FastReplay keeps them per call too, and
computes the silent paths once for fitness and precision (the library computes them in each).

## Checks

- `tests/test_fast_replay.py`: GTM-like and arbitrary trees, duplicate traces, odd activity names (commas, names
  starting with tau, the empty name), missing activities (the same error), the refused nets, and the objective with
  `evaluation` fast against direct.
- 7 Dec 2026: every tree evaluated in short GNN v3 runs on BPIC15_2f, BPIC15_4f, Receipt and HospBilling (6,696
  trees) on the run's filtered log, and every ~60th on the full log (up to 100,000 traces): no difference. Random
  trees with random logs (fuzzing): no difference. Runs with `evaluation` direct and fast from the same seed (no time
  limit, `PYTHONHASHSEED` fixed) make the same generations and return the same tree.
- `GTM_REPLAY_CHECK=1` in the environment replays every tree of a run with both and stops at the first difference.

## Speed (7 Dec 2026, local, 2 cores)

Per tree, fitness and precision on the run's filtered log: Receipt 1.4 → 0.1 ms, HospBilling 0.8 → 0.09 ms,
BPIC15_4f 4.2 → 0.28 ms, BPIC15_2f 6.4 → 0.4 ms (the net's lists from Python included); on the full log 20-40x.
Whole runs without a time limit (the same generations): GNN v3 2.0-4.2x faster, baseline + A 3.6-10x faster.
