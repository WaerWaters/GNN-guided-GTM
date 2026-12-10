"""The safety limits of the tests' runs (8 Dec 2026: one run of the second mutation job never ended and grew until
UCloud killed the whole job): GTM's max_seconds for a run without a time limit, and run_validation.run_tasks, which
kills a run's process past its memory or time and goes on with the others."""
import os
import sys
import time
import types
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tests", "bayesian_optimization"))
sys.path.insert(0, os.path.join(ROOT, "tests", "validation"))
import run_validation as V  # noqa: E402

RECEIPT = os.path.join(ROOT, "GNN", "GNN_training", "event_logs", "bo_candidates",
                       "Receipt phase of an environmental permit application process (‘WABO’), CoSeLoG project.xes")


def quick(task):   # module level: the spawned processes find it by name
    return {"log": task["log"], "version": "v", "seed": task["seed"], "status": "ok", "error": ""}


def grow(task):
    blocks = []
    for _ in range(400):   # up to 2 GB, 5 MB at a time
        blocks.append(bytearray(5 * 1024 ** 2))
        time.sleep(0.02)
    return quick(task)


def hang(task):
    time.sleep(60)
    return quick(task)


class RunTasksTests(unittest.TestCase):
    def setUp(self):
        V.MEASURED["fake"] = 0.1
        self.args = types.SimpleNamespace(run_memory_gb=0.5, run_kill_s=4, mem_margin=1.05)

    def run_all(self, fn, seeds=(0, 1)):
        done, stopped = [], []
        tasks = [dict(log="fake", seed=s) for s in seeds]
        V.run_tasks(tasks, self.args, 2, 100, lambda r, i: done.append(r), fn=fn,
                    stopped=lambda task, reason, i: stopped.append((task["seed"], reason)))
        return done, stopped

    def test_normal_runs(self):
        done, stopped = self.run_all(quick)
        self.assertEqual(sorted(r["seed"] for r in done), [0, 1])
        self.assertEqual(stopped, [])

    def test_memory(self):
        self.args.run_kill_s = 30
        t0 = time.time()
        done, stopped = self.run_all(grow)
        self.assertEqual(done, [])
        self.assertEqual(sorted(s for s, _ in stopped), [0, 1])
        self.assertTrue(all("GB" in reason for _, reason in stopped))
        self.assertLess(time.time() - t0, 20)

    def test_time(self):
        t0 = time.time()
        done, stopped = self.run_all(hang, seeds=(0,))
        self.assertEqual(done, [])
        self.assertEqual(len(stopped), 1)
        self.assertIn("s (--run-kill-s)", stopped[0][1])
        self.assertLess(time.time() - t0, 15)


@unittest.skipUnless(os.path.exists(RECEIPT), "the Receipt log is not here")
class MaxSecondsTests(unittest.TestCase):
    def test_search_stops(self):
        import random
        import numpy as np
        from src.FileLoader import FileLoader
        from src.GeneticAlgorithm import GeneticAlgorithm
        from src.SupressPrints import SuppressPrints
        from src.utils import build_hyperparameters
        with SuppressPrints():
            el = FileLoader.load_eventlog(RECEIPT)
        settings = V.load_settings(os.path.join(ROOT, "GNN", "versions", "baseline_full_fast", "best_parameters_bo.csv"),
                                   "baseline_full_fast")
        random.seed(0)
        np.random.seed(0)
        ga = GeneticAlgorithm()
        t0 = time.time()
        with SuppressPrints():   # stagnation never reached: only max_seconds ends it
            tree = ga.run(eventlog=el, stagnation_limit=10 ** 9, time_limit=None, max_seconds=3,
                          **build_hyperparameters(**V.hp_arguments(settings)))
        self.assertTrue(ga.capped)
        self.assertIsNotNone(tree)
        self.assertLess(time.time() - t0, 15)


if __name__ == "__main__":
    unittest.main()
