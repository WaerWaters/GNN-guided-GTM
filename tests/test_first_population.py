"""The faster first population (src/RandomTreeGenerator.InductiveNoiseInjectionGenerator, 9 Dec 2026) gives the same
trees as before: the inductive miner's tree kept per sample, and pm4py's transitive relations without networkx."""
import os
import random
import unittest
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGS = os.path.join(ROOT, "GNN", "GNN_training", "event_logs", "bo_candidates")


class TransitiveRelationsTests(unittest.TestCase):
    def test_same_as_networkx(self):
        from pm4py.objects.dfg import util as dfu
        from pm4py.objects.dfg.obj import DFG
        from src.RandomTreeGenerator import _INSTALLED, fast_transitive_relations
        original = _INSTALLED[0] if _INSTALLED else dfu.get_transitive_relations
        rng = random.Random(1)
        for trial in range(400):   # self-loops, cycles, start / end activities without arcs, odd names
            acts = [f"a{i}" for i in range(rng.randint(1, 40))] + (["x, (y)", "é"] if trial % 5 == 0 else [])
            graph = Counter({(rng.choice(acts), rng.choice(acts)): 1 for _ in range(rng.randint(0, 4 * len(acts)))})
            dfg = DFG(graph, Counter({rng.choice(acts): 1}), Counter({rng.choice(acts): 1}))
            self.assertEqual(fast_transitive_relations(dfg), original(dfg))


@unittest.skipUnless(os.path.exists(os.path.join(LOGS, "BPIC15_4f.xes")), "the BPIC15_4f log is not here")
class FirstPopulationTests(unittest.TestCase):
    def test_same_trees_and_random_state(self):
        import pm4py
        from pm4py.objects.dfg import util as dfu
        from src.FileLoader import FileLoader
        from src.Filtering import Filtering
        from src.ProcessTree import ProcessTree
        from src.RandomTreeGenerator import _INSTALLED, InductiveNoiseInjectionGenerator
        from src.SupressPrints import SuppressPrints
        with SuppressPrints():
            log = FileLoader.load_eventlog(os.path.join(LOGS, "BPIC15_4f.xes"))
        lf = Filtering.filter_eventlog_rates(log, 0.9823, 0.004784, 0.0577)   # our GTM's filter
        rate = 0.001649
        for seed in range(2):
            random.seed(seed)   # before: every sample through pm4py's miner, with networkx
            fast = dfu.get_transitive_relations
            if _INSTALLED:
                dfu.get_transitive_relations = _INSTALLED[0]
            try:
                with SuppressPrints():
                    before = [str(ProcessTree.from_pm4py(pm4py.discover_process_tree_inductive(
                        Filtering.filter_eventlog_random(lf, rate, include_all_activities=True).to_pm4py())))
                        for _ in range(41)]
            finally:
                dfu.get_transitive_relations = fast
            state = random.getstate()
            random.seed(seed)
            generator = InductiveNoiseInjectionGenerator(rate)
            with SuppressPrints():
                now = [str(generator.generate_tree(lf)) for _ in range(41)]
            self.assertEqual(now, before)
            self.assertEqual(random.getstate(), state)
            self.assertLess(len(generator._trees), 41)   # repeated samples did not run the miner again


if __name__ == "__main__":
    unittest.main()
