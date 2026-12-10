"""Our replay (src/FastReplay, the package FastReplay) against FastTokenBasedReplay: the same fitness and precision to
the last bit on the same net (the direct evaluation's, src/TreeNet.py), the same errors, the nets it refuses, and the
objective with evaluation "fast" against "direct".

Run: python -m unittest tests.test_fast_replay (needs: pip install ./src/FastReplay)."""
import os
import random
import unittest

import FastReplay
import FastTokenBasedReplay

from src import TreeNet
from src.Objective import Objective
from src.ProcessTree import Operator, ProcessTree
from src.utils import OBJECTIVE_WEIGHTS
from tests.test_tree_net import ACTIVITIES, OPERATORS, gtm_trees, random_tree


def library(traces, lists, fitness=True, precision=True):
    """FastTokenBasedReplay's (fitness, precision) or the error's type and message."""
    log, net = FastTokenBasedReplay.from_traces(traces), TreeNet.ftr_net(*lists)
    out = []
    for want, fn in ((fitness, lambda: FastTokenBasedReplay.calculate_fitness(log, net, False, False)),
                     (precision, lambda: FastTokenBasedReplay.calculate_precision(log, net))):
        if not want:
            out.append(None)
            continue
        try:
            out.append(fn())
        except Exception as e:
            out.append((type(e).__name__, str(e)))
    return out


def ours(traces, lists, fitness=True, precision=True):
    log, net = FastReplay.Log(traces), FastReplay.Net(*lists)
    out = []
    for want, f, p in ((fitness, True, False), (precision, False, True)):
        if not want:
            out.append(None)
            continue
        try:
            r = FastReplay.evaluate(log, net, f, p)
            out.append(r[0] if f else r[1])
        except Exception as e:
            out.append((type(e).__name__, str(e)))
    return out


def log_for(rng, tree_acts, n=None):
    return [[rng.choice(tree_acts) for _ in range(rng.randint(1, 12))] for _ in range(n or rng.randint(1, 25))]


class FastReplayTests(unittest.TestCase):
    def assert_same(self, traces, tree, **kw):
        lists = TreeNet.net_lists(tree)[:4]
        self.assertTrue(FastReplay.Net(*lists).supported, str(tree))
        self.assertEqual(ours(traces, lists, **kw), library(traces, lists, **kw), str(tree))

    def test_gtm_trees(self):
        rng = random.Random(1)
        for tree in gtm_trees(400, seed=11):
            self.assert_same(log_for(rng, ACTIVITIES), tree)

    def test_any_tree(self):
        rng = random.Random(2)
        for s in range(600):
            acts = rng.sample(ACTIVITIES, rng.randint(1, len(ACTIVITIES)))
            tree = random_tree(random.Random(s), acts)
            self.assert_same(log_for(rng, acts), tree)

    def test_duplicate_traces_and_counts(self):
        rng = random.Random(3)
        for tree in gtm_trees(60, seed=12):
            traces = log_for(rng, ACTIVITIES, 8)
            self.assert_same(traces * 3 + traces[:2], tree)

    def test_odd_names(self):
        """Activities with commas (the precision's prefixes join activities with commas, so ['a,b'] and ['a', 'b']
        share a prefix, as in the library) and activities whose names start with tau (the library takes them for
        silent transitions)."""
        rng = random.Random(4)
        for names in (["a,b", "a", "b", "c"], ["tauA", "x", "taub", "y"], ["", "a", "b,", ","]):
            for s in range(150):
                tree = random_tree(random.Random(s), names)
                self.assert_same(log_for(rng, names), tree)

    def test_missing_activity_gives_the_same_error(self):
        rng = random.Random(5)
        for tree in gtm_trees(40, seed=13):
            traces = log_for(rng, ACTIVITIES, 6) + [["not in the tree"]] + log_for(rng, ACTIVITIES, 3)
            lists = TreeNet.net_lists(tree)[:4]
            got = ours(traces, lists)
            self.assertEqual(got, library(traces, lists))
            self.assertEqual(got[0], ("RuntimeError", "Transition not found: not in the tree"))

    def test_refused_nets_and_logs(self):
        a = ProcessTree(operator=Operator.XOR)
        a.add_child(ProcessTree(label="a"))
        a.add_child(ProcessTree(label="a"))   # two transitions named a
        net = FastReplay.Net(*TreeNet.net_lists(a)[:4])
        self.assertFalse(net.supported)
        with self.assertRaises(ValueError):
            FastReplay.evaluate(FastReplay.Log([["a"]]), net)
        b = ProcessTree(label="sink")   # a transition named as a place
        self.assertFalse(FastReplay.Net(*TreeNet.net_lists(b)[:4]).supported)
        log = FastReplay.Log([["a"], []])
        self.assertTrue(log.empty_trace)
        tree = ProcessTree(label="a")
        lists = TreeNet.net_lists(tree)[:4]
        with self.assertRaises(ValueError):   # precision of a log with an empty trace: left to the library
            FastReplay.evaluate(log, FastReplay.Net(*lists))
        self.assertEqual(FastReplay.evaluate(log, FastReplay.Net(*lists), True, False)[0],
                         library([["a"], []], lists, precision=False)[0])

    def test_objective_fast_equals_direct(self):
        """evaluation "fast" gives the objective of "direct" exactly, also for the nets it refuses (FastTokenBasedReplay
        then) and in check mode (GTM_REPLAY_CHECK)."""
        rng = random.Random(6)
        traces = log_for(rng, ACTIVITIES, 30) + [ACTIVITIES]
        from src.EventLog import EventLog
        log = EventLog.from_trace_list(traces)
        direct = Objective(dict(OBJECTIVE_WEIGHTS), direct=True)
        direct.set_event_log(log, pm4py=False, lean=True)
        os.environ["GTM_REPLAY_CHECK"] = "1"
        try:
            fast = Objective(dict(OBJECTIVE_WEIGHTS), fast=True)
        finally:
            del os.environ["GTM_REPLAY_CHECK"]
        fast.set_event_log(log, pm4py=False, lean=True)
        self.assertTrue(fast.fast and fast.direct and fast.check_fast)
        dup = ProcessTree(operator=Operator.SEQUENCE)
        for x in ACTIVITIES + ["a0"]:
            dup.add_child(ProcessTree(label=x))
        trees = gtm_trees(150, seed=14) + [dup]
        for tree in trees:
            self.assertEqual(fast.fitness(tree), direct.fitness(tree), str(tree))
        self.assertEqual(fast.fast_fallbacks, 1)
        self.assertEqual(fast.check_counts["replay_equal"], len(trees))
        for weights in ({"ftr_precision": 3, "ftr_fitness": 1}, {"ftr_f1_score": 2, "simplicity": 1},
                        {"refined_simplicity": 1}):
            d, f = Objective(weights, direct=True), Objective(weights, fast=True)
            d.set_event_log(log, pm4py=False, lean=True)
            f.set_event_log(log, pm4py=False, lean=True)
            for tree in trees[:40]:
                self.assertEqual(f.fitness(tree), d.fitness(tree))


if __name__ == "__main__":
    unittest.main()
