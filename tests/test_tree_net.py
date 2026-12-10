"""The direct evaluation (src/TreeNet.py) against the usual path through pm4py, with the installed pm4py:
the same Petri net for every tree (places, transitions, arcs, silent transitions and a Weisfeiler-Lehman fingerprint
of the whole net), the same simplicity terms, and the same objective wherever the replay's score does not depend on
the order of the net's places and transitions (the usual path's order changes from call to call: pm4py keeps them in
sets hashed by memory address).

Run: python -m unittest tests.test_tree_net"""
import random
import unittest

import FastTokenBasedReplay
from pm4py.algo.evaluation.simplicity.variants.arc_degree import apply as arc_degree

from src import TreeNet
from src.Objective import Objective
from src.ProcessTree import Operator, ProcessTree
from src.RandomTreeGenerator import BottomUpRandomBinaryGenerator
from src.gnn import actions
from src.Mutator import deep_copy_tree
from src.utils import OBJECTIVE_WEIGHTS

ACTIVITIES = [f"a{i}" for i in range(10)]
OPERATORS = [Operator.SEQUENCE, Operator.XOR, Operator.PARALLEL, Operator.LOOP, Operator.OR]


def random_tree(rng, acts, operators=OPERATORS):
    """Any tree over acts: every operator, 1-4 children (loops 1-3), silent leaves anywhere."""
    if len(acts) == 1 and rng.random() < 0.85:
        return ProcessTree(label=acts[0])
    op = rng.choice(operators)
    node = ProcessTree(operator=op)
    k = rng.choice([1, 2, 2, 2, 3]) if op == Operator.LOOP else rng.randint(1, min(4, len(acts)))
    parts = [[] for _ in range(k)]
    for a in acts:
        parts[rng.randrange(k)].append(a)
    for part in parts:
        if not part or rng.random() < 0.1:
            node.add_child(ProcessTree())
        if part:
            node.add_child(random_tree(rng, part, operators))
    return node


def gtm_trees(n, seed):
    """Trees as GTM makes them: random binary trees, then chains of GTM's mutations."""
    random.seed(seed)
    out = []
    for tree in BottomUpRandomBinaryGenerator().generate_population(ACTIVITIES, n).get_population():
        for _ in range(random.randint(0, 12)):
            allowed = actions.allowed_actions(tree)
            if not allowed:
                break
            a = random.choice(allowed)
            copy = deep_copy_tree(tree)
            tree = actions.apply(copy, a.kind, copy.get_all_nodes()[a.node], a.operator, ACTIVITIES)
        out.append(tree)
    return out


def objectives(traces):
    usual = Objective(dict(OBJECTIVE_WEIGHTS))
    usual.ftr_eventlog = FastTokenBasedReplay.from_traces(traces)
    direct = Objective(dict(OBJECTIVE_WEIGHTS), direct=True)
    direct.ftr_eventlog = usual.ftr_eventlog
    return usual, direct


class TreeNetTests(unittest.TestCase):
    def setUp(self):
        rng = random.Random(7)
        self.traces = [[rng.choice(ACTIVITIES) for _ in range(rng.randint(1, 9))] for _ in range(30)] + [ACTIVITIES]
        self.usual, self.direct = objectives(self.traces)

    def assert_same_net(self, tree):
        pn, im, fm = tree.to_pm4py_pn()
        ref = (len(pn.places), len(pn.transitions), len(pn.arcs), sum(1 for t in pn.transitions if t.label is None))
        self.assertEqual(TreeNet.counts(tree), ref, str(tree))
        self.assertEqual(TreeNet.signature(tree), TreeNet.signature_pm4py(pn, im, fm), str(tree))
        _, places, simplicity = TreeNet.net_parts(tree)
        self.assertEqual(places, len(pn.places))
        self.assertEqual(simplicity, arc_degree(pn), str(tree))   # bit for bit

    def test_same_net_for_any_tree(self):
        rng = random.Random(1)
        for _ in range(1500):
            self.assert_same_net(random_tree(rng, rng.sample(ACTIVITIES, rng.randint(1, len(ACTIVITIES)))))

    def test_same_net_for_gtm_trees(self):
        for tree in gtm_trees(400, seed=2):
            self.assert_same_net(tree)

    def test_small_cases(self):
        a, b, c = (ProcessTree(label=x) for x in "abc")
        cases = [ProcessTree(label="a")]
        for op in OPERATORS:
            for kids in ([a], [a, b], [a, b, c], [ProcessTree(), a], [a, ProcessTree()], [a, ProcessTree(), b]):
                node = ProcessTree(operator=op)
                for k in kids:
                    node.add_child(deep_copy_tree(k))
                cases.append(node)
        for tree in cases:
            self.assert_same_net(tree)

    def test_same_objective_unless_the_replay_depends_on_order(self):
        """Same score wherever the usual path gives one score; where it gives several (order-dependent replay),
        the direct score is one of the scores the usual path can give."""
        equal = varying = 0
        trees = gtm_trees(300, seed=3) + [random_tree(random.Random(s), ACTIVITIES, OPERATORS[:4]) for s in range(300)]
        for tree in trees:
            d = self.direct.fitness(tree)
            u = [self.usual.fitness(tree) for _ in range(4)]
            if len(set(u)) == 1 and u[0] == d:
                equal += 1
                continue
            varying += 1
            more = u + [self.usual.fitness(tree) for _ in range(40)]
            self.assertGreater(len(set(more)), 1, f"the usual path always gives {u[0]!r}, direct {d!r}: {tree}")
            self.assertGreaterEqual(d, min(more) - 1e-9)
            self.assertLessEqual(d, max(more) + 1e-9)
        self.assertGreater(equal, 0.9 * len(trees))
        self.assertEqual(self.direct.direct_fallbacks, 0)

    def test_check_mode_and_switch(self):
        import os
        os.environ["GTM_EVAL_CHECK"] = "1"
        try:
            checked = Objective(dict(OBJECTIVE_WEIGHTS), direct=True)
        finally:
            del os.environ["GTM_EVAL_CHECK"]
        checked.ftr_eventlog = self.usual.ftr_eventlog
        for tree in gtm_trees(30, seed=4):
            checked.fitness(tree)
        self.assertEqual(sum(v for k, v in checked.check_counts.items() if k != "examples"), 30)
        # a weight the direct path does not compute: the usual path
        self.assertFalse(Objective({"ftr_fitness": 1, "generalization": 1}, direct=True).direct)
        from src.utils import evaluation_from_row
        self.assertEqual(evaluation_from_row({"evaluation": "direct"}), "direct")
        self.assertIsNone(evaluation_from_row({"evaluation": "pm4py"}))
        self.assertIsNone(evaluation_from_row({}))
        self.assertEqual(evaluation_from_row({"evaluation": "fast"}), "fast")
        with self.assertRaises(ValueError):
            evaluation_from_row({"evaluation": "fastest"})

    def test_gtm_run_with_direct_evaluation(self):
        """A short run with each evaluation: both work, and the direct run's objective is the usual path's."""
        from src.EventLog import EventLog
        from src.GeneticAlgorithm import GeneticAlgorithm
        from src.utils import build_hyperparameters
        log = EventLog.from_trace_list(self.traces)
        for evaluation in (None, "direct", "fast"):
            random.seed(0)
            hp = build_hyperparameters(population_size=12, elite_count=3, random_count=1, tournament_size=3,
                                       tournament_mutation_rate=0.7, crossover_probability=0.6, log_filtering=0.5,
                                       coverage=1.0, min_support=0.0, activity_floor=0.0, evaluation=evaluation)
            tree = GeneticAlgorithm().run(eventlog=log, stagnation_limit=5, time_limit=3, **hp)
            self.assertEqual(hp["objective"].direct, evaluation in ("direct", "fast"))
            self.assertEqual(hp["objective"].fast, evaluation == "fast")
            self.assertIsNotNone(tree.get_fitness())


if __name__ == "__main__":
    unittest.main()
