"""The budgeted tuner (tests/smac/tune_budget.py) with a made-up run: the rounds, successive halving, today's setting,
the budget, resuming, the check and the chosen setting's file."""
import csv
import os
import random
import shutil
import sys
import tempfile
import types
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tests", "smac"))
import tune_budget as T  # noqa: E402

LOGS = ["BPIC14_f", "BPIC15_3f"]


def fake_run(task):
    """A made-up objective: better with a larger population and stagnation limit near 100, plus seed noise."""
    row = task["row"]
    rng = random.Random(f"{task['key']}|{task['seed']}|{task['log']}")
    score = 90 + 0.02 * int(row["population_size"]) - abs(task["stagnation_limit"] - 100) / 50 \
        + rng.gauss(0, 0.5) + (1 if task["log"] == "BPIC14_f" else 0)
    return {"key": task["key"], "seed": task["seed"], "log": task["log"], "status": "ok", "score": round(score, 4),
            "run_s": 5, "task_s": 6, "stopped_by": "stagnation", "error": ""}


def args_for(out, hours, round_size=9, space="stagnation_gnn", version="gnn_v3_fast"):
    return types.SimpleNamespace(
        version=os.path.join(ROOT, "GNN", "versions", version),
        space=space if space.endswith(".json") else os.path.join(ROOT, "tests", "smac", "spaces", f"{space}.json"),
        hours=hours, out_dir=out, logs=LOGS, event_logs_dir="/nowhere", time_limit=60, round_size=round_size,
        check_top=2, check_seeds=3, cost_cap=3.0, sd_floor=0.25, margin=1.0, workers=4, tasks_per_worker=10,
        log_cache=2, stall_minutes=10, seed=0, stages=[1, 3, 9, 27])


class TuneBudgetTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def study(self, hours, **kw):
        s = T.Study(args_for(self.dir, hours, **kw), run=fake_run)
        s.run()
        return s

    def test_round_zero_and_halving(self):
        """A budget for round 0 only (234 s; round 0 needs 195 s and the check 27): 8 Sobol settings + today's; 1 seed
        each, then 3 of them get 3, 1 of those 9 and 27; today's setting gets every stage (27 seeds) and the check."""
        s = self.study(hours=0.065)
        seeds = {k: s.done_seeds(k) for k in s.params}
        self.assertEqual(s.state["rounds_started"], 1)
        self.assertEqual(len(s.params), 9)
        self.assertEqual(seeds[s.inc_key], 27)
        others = sorted((v for k, v in seeds.items() if k != s.inc_key), reverse=True)
        self.assertEqual(others, [27, 3, 3] + [1] * 5)
        with open(os.path.join(self.dir, "best_parameters_bo.csv"), newline="") as fh:
            row = next(csv.DictReader(fh))
        self.assertIn(int(row["stagnation_limit"]), range(20, 151))
        self.assertEqual(row["gnn_model"], "GNN/models/v1d_tree/weights.npz")
        self.assertEqual(set(s.names) - set(T.GTM_NAMES), {"stagnation_limit", *T.GNN_NAMES})
        chosen = T.C.read_csv(os.path.join(self.dir, "check_summary.csv"))[0]["key"]   # the lowest check cost
        for k in T.GNN_NAMES:   # the chosen setting's own values, in the file GTM reads
            self.assertEqual(float(row[k]), s.params[chosen][k])
        self.assertTrue(os.path.exists(os.path.join(self.dir, "summary.md")))

    def test_budget_and_resume(self):
        """More budget gives more rounds within it; running again with the same budget changes nothing (the same
        settings, no new runs); a bigger budget goes on with the same first rounds."""
        s = self.study(hours=0.6, round_size=7)
        rounds = s.state["rounds_started"]
        self.assertGreater(rounds, 1)
        per_round = [sum(1 for r, _ in s.info.values() if r == i) for i in range(rounds)]
        self.assertEqual(per_round[0], 7)              # today's + 6 Sobol
        self.assertTrue(all(n == 7 for n in per_round[1:]), per_round)
        self.assertLessEqual(s.state["elapsed_s"], 0.6 * 3600)
        keys, runs = list(s.params), len(s.cache)
        again = self.study(hours=0.6, round_size=7)
        self.assertEqual(list(again.params), keys)
        self.assertEqual(len(again.cache), runs)
        more = self.study(hours=1.2, round_size=7)
        self.assertEqual(list(more.params)[:len(keys)], keys)
        self.assertGreater(more.state["rounds_started"], rounds)

    def test_finds_the_better_region(self):
        """With the made-up objective the chosen setting has a larger population than today's 41."""
        self.study(hours=1.5)
        with open(os.path.join(self.dir, "best_parameters_bo.csv"), newline="") as fh:
            row = next(csv.DictReader(fh))
        self.assertGreater(int(row["population_size"]), 41)

    def narrow_space(self):
        """wide_gnn.json's parameters (no stagnation limit) with the restricted ranges of stagnation_gnn.json."""
        import json
        with open(args_for(self.dir, 1, space="wide_gnn").space) as fh:
            wide = json.load(fh)
        with open(args_for(self.dir, 1).space) as fh:
            restricted = json.load(fh)
        narrow = {k: (restricted[k] if k != "description" else "test") for k in wide}
        path = os.path.join(self.dir, "narrow.json")
        with open(path, "w") as fh:
            json.dump(narrow, fh)
        return path

    def test_warm_start(self):
        """Continuing a study in a wider space: the earlier settings (with their rounds) and runs are history, nothing
        runs again, the same cost scale; the rounds go on after the earlier last one, without a Sobol round; the time
        counts from 0; new settings reach outside the earlier space; running the same command again changes nothing;
        refused: a space that does not contain the earlier settings, and a study with other parameters (one that
        searched the stagnation limit continued in a space without it)."""
        narrow = self.narrow_space()
        first = os.path.join(self.dir, "first")
        s1 = T.Study(args_for(first, 0.3, round_size=7, space=narrow), run=fake_run)
        s1.run()
        ran = [k for k in s1.params if s1.done_seeds(k)]
        calls = []

        def counting(task):
            calls.append((task["key"], task["seed"], task["log"]))
            return fake_run(task)

        wide = os.path.join(self.dir, "wide")
        b = args_for(wide, 0.3, round_size=7, space="wide_gnn")
        b.warm_start = first
        s2 = T.Study(b, run=counting)
        s2.run()
        for k in ran:
            self.assertEqual(s2.params[k], s1.params[k])
            self.assertEqual(s2.info[k], s1.info[k])
        self.assertFalse(set(calls) & set(s1.cache))           # no earlier run again
        self.assertEqual(s2.norm, s1.norm)
        new = [k for k in s2.params if k not in s1.params]
        self.assertTrue(new)
        self.assertGreaterEqual(min(s2.info[k][0] for k in new), s1.state["rounds_started"])
        self.assertNotIn("sobol", {s2.info[k][1] for k in new})
        self.assertLessEqual(s2.state["elapsed_s"], 0.3 * 3600)
        self.assertGreater(s2.state["elapsed_s"], 0)
        _, small = T.load_space(narrow)
        outside = [k for k in new if any(not small[n][0] <= s2.params[k][n] <= small[n][1] for n in small)]
        self.assertTrue(outside)
        with open(os.path.join(wide, "summary.md"), encoding="utf-8") as fh:
            self.assertIn("Continued from", fh.read())
        n_calls = len(calls)
        again = T.Study(b, run=counting)                      # the same command again: a resume
        again.run()
        self.assertEqual(list(again.params), list(s2.params))
        self.assertEqual(len(calls), n_calls)
        c = args_for(os.path.join(self.dir, "back"), 0.3, round_size=7, space=narrow)
        c.warm_start = wide
        with self.assertRaises(SystemExit):
            T.Study(c, run=fake_run)
        with_stagnation = os.path.join(self.dir, "with_stagnation")
        T.Study(args_for(with_stagnation, 0.065, round_size=7), run=fake_run).run()
        d = args_for(os.path.join(self.dir, "other"), 0.3, round_size=7, space="wide_gnn")
        d.warm_start = with_stagnation
        with self.assertRaises(SystemExit):
            T.Study(d, run=fake_run)

    def test_fixed_stagnation(self):
        """A space without stagnation_limit (wide_gtm.json): every run stops at the fixed limit (50), which the
        chosen setting's file carries; today's setting maps back exactly."""
        seen = set()

        def recording(task):
            seen.add(task["stagnation_limit"])
            self.assertEqual(int(task["row"]["stagnation_limit"]), 50)
            return fake_run(task)

        s = T.Study(args_for(self.dir, 0.05, space="wide_gtm", version="baseline_full_fast"), run=recording)
        s.run()
        self.assertEqual(seen, {50})
        self.assertNotIn("stagnation_limit", s.names)
        self.assertEqual(s.incumbent["population_size"], 41)
        with open(os.path.join(self.dir, "best_parameters_bo.csv"), newline="") as fh:
            row = next(csv.DictReader(fh))
        self.assertEqual(int(row["stagnation_limit"]), 50)
        with open(os.path.join(self.dir, "summary.md"), encoding="utf-8") as fh:
            self.assertIn("stagnation limit 50 (not searched)", fh.read())

    def test_gtm_space(self):
        s = self.study(hours=0.05, space="stagnation_gtm", version="baseline_full_fast")
        self.assertNotIn("gnn_tau", s.incumbent)
        with open(os.path.join(self.dir, "best_parameters_bo.csv"), newline="") as fh:
            row = next(csv.DictReader(fh))
        self.assertNotIn("gnn_tau", row)


if __name__ == "__main__":
    unittest.main()
