"""pm4py's metrics as the result tables report them (tests/bayesian_optimization/bo_common.py): the same tree always
gets the same numbers, and the token replay spread over processes gives exactly the numbers of the replay in one.

pm4py's token replay depends on the order of the net's objects in sets (hashed by address) and on the silent
transitions' names, so before 8 Dec 2026 a tree with many silent transitions could get a different fitness from one
evaluation to the next; bo_common.pm4py_net makes that order and those names come from the net's structure."""
import os
import random
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tests", "bayesian_optimization"))
import bo_common  # noqa: E402

RECEIPT = os.path.join(ROOT, "GNN", "GNN_training", "event_logs", "bo_candidates",
                       "Receipt phase of an environmental permit application process (‘WABO’), CoSeLoG project.xes")


def receipt_trees(el, n_gtm=3, n_random=3, seed=5):
    """Trees over Receipt's activities: GTM's random trees after mutations (some activities made skippable:
    XOR(a, tau)), and any-shape trees with silent leaves."""
    from src.Mutator import deep_copy_tree
    from src.ProcessTree import Operator, ProcessTree
    from src.RandomTreeGenerator import BottomUpRandomBinaryGenerator
    from src.gnn import actions
    from tests.test_tree_net import random_tree
    acts = sorted({e.activity for t in el.traces for e in t.events})
    rng = random.Random(seed)
    random.seed(seed)
    trees = []
    for tree in BottomUpRandomBinaryGenerator().generate_population(acts, n_gtm).get_population():
        for _ in range(rng.randint(5, 20)):
            allowed = actions.allowed_actions(tree)
            if not allowed:
                break
            a = rng.choice(allowed)
            copy = deep_copy_tree(tree)
            tree = actions.apply(copy, a.kind, copy.get_all_nodes()[a.node], a.operator, acts)
        for _ in range(3):   # skippable activities, XOR(a, tau): trees with silent transitions
            leaves = [n for n in tree.get_all_leaf_nodes() if n.label is not None and n.parent is not None]
            if leaves:
                leaf = rng.choice(leaves)
                inner = ProcessTree(label=leaf.label)
                leaf.label, leaf.operator, leaf.children = None, Operator.XOR, []
                leaf.add_child(inner)
                leaf.add_child(ProcessTree())
        trees.append(tree)
    trees += [random_tree(rng, rng.sample(acts, rng.randint(4, len(acts)))) for _ in range(n_random)]
    return trees


@unittest.skipUnless(os.path.exists(RECEIPT), "the Receipt log is not here")
class ParallelReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from src.FileLoader import FileLoader
        from src.SupressPrints import SuppressPrints
        with SuppressPrints():
            cls.el = FileLoader.load_eventlog(RECEIPT)
        cls.log = cls.el.to_pm4py()
        cls.trees = receipt_trees(cls.el)

    def test_net_as_pm4py_converts_it(self):
        from src.GeneticAlgorithm import call_with_big_stack
        for tree in self.trees:
            net0, im0, fm0 = call_with_big_stack(tree.to_pm4py_pn)
            net, im, fm = bo_common.pm4py_net(tree)
            self.assertEqual(len(net.places), len(net0.places))
            self.assertEqual(len(net.arcs), len(net0.arcs))
            self.assertEqual(sorted(str(t.label) for t in net.transitions),
                             sorted(str(t.label) for t in net0.transitions))
            self.assertEqual(sorted(im.values()), sorted(im0.values()))
            self.assertEqual(sorted(fm.values()), sorted(fm0.values()))
            self.assertEqual(sorted(p.name for p in net.places), sorted(p.name for p in net0.places))

    def test_same_numbers_every_time_and_over_processes(self):
        for tree in self.trees:
            first = bo_common.replay_metrics(self.log, *bo_common.pm4py_net(tree))
            filler = [object() for _ in range(1234)]   # other objects, other addresses
            again = bo_common.replay_metrics(self.log, *bo_common.pm4py_net(tree))
            spread = bo_common.replay_metrics(self.log, *bo_common.pm4py_net(tree), bo_common.tree_record(tree), 2)
            self.assertEqual(first, again)
            self.assertEqual(first, spread)
            del filler

    def test_metrics_with_and_without_processes(self):
        tree = self.trees[-1]
        one = bo_common._pm4py_metrics(self.el, tree, 0)
        two = bo_common._pm4py_metrics(self.el, tree, 0, 2)
        self.assertEqual(one, two)
        self.assertEqual(set(one), {"fitness", "precision", "f1", "simplicity", "generalization"})


class LimitTests(unittest.TestCase):
    """bo_common._with_timeout: the time limit and the memory limit (a run's pm4py metrics must not take the job past
    the machine's memory)."""

    def test_memory_limit(self):
        import signal
        import time

        def grow():
            blocks = []
            for _ in range(200):   # up to 1 GB, 5 MB at a time
                blocks.append(bytearray(5 * 1024 ** 2))
                time.sleep(0.01)
            return len(blocks)
        before = signal.getsignal(signal.SIGUSR1)
        with self.assertRaises(bo_common._MemoryLimit):
            bo_common._with_timeout(grow, None, memory_gb=0.1)
        self.assertIs(signal.getsignal(signal.SIGUSR1), before)
        self.assertEqual(bo_common._with_timeout(lambda: 7, 5, memory_gb=0.5), 7)
        self.assertIs(signal.getsignal(signal.SIGUSR1), before)

    def test_time_limit(self):
        import time
        with self.assertRaises(bo_common._Timeout):
            bo_common._with_timeout(lambda: time.sleep(3), 1, memory_gb=1)
        self.assertEqual(bo_common._with_timeout(lambda: 3, 1), 3)


if __name__ == "__main__":
    unittest.main()
