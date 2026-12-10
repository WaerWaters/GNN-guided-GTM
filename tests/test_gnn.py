"""Tests of the GNN-guided mutation's building blocks (src/gnn). Run from the repository root: python -m pytest tests

That the random chooser keeps GTM's runs unchanged was checked when it was written (2 Dec 2026: the same best objective
in every generation and the same final tree as the code before, with and without a recorder, on 2013-cp, 2013-op,
2020-ptc and 2020-rfp, seeds 0 and 1); that needs the event logs, so it is not repeated here.
"""
import os
import random
import unittest

import numpy as np

from src.Mutator import canonical, deep_copy_tree
from src.ProcessTree import Operator, ProcessTree
from src.RandomTreeGenerator import BottomUpRandomBinaryGenerator
from src.gnn import actions
from src.gnn.graph import N_SLOTS, SLOTS, TREE_FEATURES, allowed_from_graph, allowed_slots, build_graph, slot_of
from src.gnn.infer import GNNModel, batch_graphs
from src.gnn.log_context import LogContext
from src.gnn.serialize import tree_to_value, value_to_tree

ACTIVITIES = [f"act {i}, (x)" for i in range(9)]  # commas and brackets in names must survive serialization


def random_trees(n, seed=0):
    random.seed(seed)
    return BottomUpRandomBinaryGenerator().generate_population(ACTIVITIES, n).get_population()


class ActionTests(unittest.TestCase):
    def test_every_allowed_action_gives_a_strictly_valid_tree(self):
        for tree in random_trees(40):
            for action in actions.allowed_actions(tree):
                for repeat in range(3):  # the secondary choices are random
                    copy = deep_copy_tree(tree)
                    node = copy.get_all_nodes()[action.node]
                    child = actions.apply(copy, action.kind, node, action.operator, ACTIVITIES)
                    self.assertTrue(child.is_strictly_valid(ACTIVITIES), (str(tree), action))

    def test_swap_and_loop_always_change_the_model(self):
        for tree in random_trees(40, seed=1):
            for action in actions.allowed_actions(tree):
                if action.kind not in ("operator_swap", "loop_addition"):
                    continue
                copy = deep_copy_tree(tree)
                node = copy.get_all_nodes()[action.node]
                child = actions.apply(copy, action.kind, node, action.operator, ACTIVITIES)
                self.assertNotEqual(canonical(child), canonical(tree), (str(tree), action))

    def test_swap_sets_the_chosen_operator(self):
        for tree in random_trees(20, seed=2):
            for action in actions.allowed_actions(tree):
                if action.kind != "operator_swap":
                    continue
                copy = deep_copy_tree(tree)
                node = copy.get_all_nodes()[action.node]
                actions.apply(copy, action.kind, node, action.operator, ACTIVITIES)
                self.assertEqual(node.operator, action.operator)

    def test_root_is_never_removed(self):
        for tree in random_trees(20, seed=3):
            self.assertNotIn(actions.Action("subtree_removal", 0), actions.allowed_actions(tree))

    def test_candidates_match_the_random_choice_lists(self):
        tree = random_trees(1, seed=4)[0]
        self.assertEqual(actions.candidates(tree, "operator_swap"), tree.get_all_operator_nodes())
        self.assertEqual(actions.candidates(tree, "loop_addition"),
                         [n for n in tree.get_all_leaf_nodes() if n.label is not None])


class SerializeTests(unittest.TestCase):
    def test_round_trip(self):
        index = {a: i for i, a in enumerate(ACTIVITIES)}
        for tree in random_trees(30, seed=5):
            loop = ProcessTree(operator=Operator.LOOP)
            loop.add_child(ProcessTree(label=ACTIVITIES[0]))
            loop.add_child(ProcessTree())  # a tau
            tree.add_child(loop)
            back = value_to_tree(tree_to_value(tree, index), ACTIVITIES)
            self.assertEqual(str(back), str(tree))
            self.assertTrue(all(c.parent is n for n in back.get_all_nodes() for c in n.children))


class GraphTests(unittest.TestCase):
    """The GNN's input graph (src/gnn/graph.py, src/gnn/log_context.py)."""

    def setUp(self):
        rng = random.Random(7)
        self.variants = [[rng.randrange(len(ACTIVITIES)) for _ in range(rng.randint(2, 12))] for _ in range(40)]
        self.variants.append(list(range(len(ACTIVITIES))))  # every activity occurs
        self.ctx = LogContext(self.variants)
        self.index = {a: i for i, a in enumerate(ACTIVITIES)}

    def test_log_context(self):
        ctx = self.ctx
        self.assertEqual(ctx.n_activities, len(ACTIVITIES))
        self.assertTrue(np.all(np.isfinite(ctx.act_features)))
        self.assertTrue(np.all((ctx.edge_features >= 0) & (ctx.edge_features <= 1)))
        self.assertEqual(len(ctx.edge_src), len(ctx.edge_features))
        self.assertFalse(np.any(ctx.edge_src == ctx.edge_dst))
        # an activity that starts every variant
        ctx2 = LogContext([[0, 1, 2], [0, 2], [0, 1, 1]])
        self.assertAlmostEqual(float(ctx2.act_features[0, 2]), 1.0)   # starts
        self.assertAlmostEqual(float(ctx2.act_features[1, 4]), 0.5)   # repeats in one of its two variants

    def test_graph_is_deterministic_and_matches_the_tree(self):
        for tree in random_trees(30, seed=8):
            value = tree_to_value(tree, self.index)
            g1 = build_graph(value, self.ctx, 80.0, False)
            g2 = build_graph(value, self.ctx, 80.0, False)
            self.assertTrue(np.array_equal(g1.x, g2.x))
            self.assertEqual(g1.x.shape, (len(tree.get_all_nodes()), len(TREE_FEATURES)))
            self.assertTrue(np.all(np.isfinite(g1.x)))
            nodes = tree.get_all_nodes()
            for i, node in enumerate(nodes):   # pre-order, as Action.node
                parent = -1 if node.parent is None else next(j for j, m in enumerate(nodes) if m is node.parent)
                self.assertEqual(g1.parent[i], parent)
                self.assertEqual(g1.activity[i] >= 0, node.operator is None and bool(node.label))

    def test_allowed_slots_cover_the_allowed_actions(self):
        for tree in random_trees(20, seed=9):
            nodes, slots, acts = allowed_slots(tree)
            self.assertEqual(len(set(zip(nodes.tolist(), slots.tolist()))), len(acts))
            self.assertTrue(np.all((slots >= 0) & (slots < N_SLOTS)))
            for n, s, a in zip(nodes, slots, acts):
                kind, op = SLOTS[s]
                self.assertEqual(kind, a.kind)
                if op is not None:
                    self.assertEqual(op, a.operator.value)
        self.assertEqual(slot_of("loop_addition", None), N_SLOTS - 1)

    def test_allowed_actions_from_the_graph(self):
        for tree in random_trees(40, seed=10):
            g = build_graph(tree_to_value(tree, self.index), self.ctx, None, False)
            nodes, slots, _ = allowed_slots(tree)
            n2, s2 = allowed_from_graph(g)
            self.assertEqual(sorted(zip(nodes.tolist(), slots.tolist())), sorted(zip(n2.tolist(), s2.tolist())))

    def test_numpy_forward_matches_pytorch(self):
        try:
            import torch
        except ImportError:
            self.skipTest("PyTorch is not installed (only needed for training)")
        import os
        import sys
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "GNN"))
        from model import GNN, to_torch
        graphs = [build_graph(tree_to_value(t, self.index), self.ctx, 70.0, i % 2 == 0)
                  for i, t in enumerate(random_trees(12, seed=11))]
        for use_activities in (True, False):
            torch.manual_seed(0)
            model = GNN(hidden=16, layers=3, use_activities=use_activities).eval()
            weights = {k: v.detach().numpy() for k, v in model.state_dict().items()}
            numpy_model = GNNModel(weights, {"model": model.config})
            b = batch_graphs(graphs, self.ctx, use_activities)
            with torch.no_grad():
                z_t, g_t = model(to_torch(b))
            z_n, g_n = numpy_model.forward_batch(b)
            self.assertLess(float(np.abs(z_t.numpy() - z_n).max()), 1e-4)
            self.assertLess(float(np.abs(g_t.numpy() - g_n).max()), 1e-4)
            scores = numpy_model.score(graphs, self.ctx)
            self.assertEqual([len(s) for s in scores], [g.n for g in graphs])

    def test_operator_features_read_the_log(self):
        # a log where a always comes before b, and c and d never occur together
        ctx = LogContext([[0, 1, 2], [0, 1, 3], [0, 1, 2], [0, 1, 3]])
        seq = build_graph(["SEQ", 0, 1, ["XOR", 2, 3]], ctx, None, False)
        xor = TREE_FEATURES.index("one_child")
        strictly = TREE_FEATURES.index("strictly")
        self.assertAlmostEqual(float(seq.x[0, strictly]), 1.0)   # a, b, then the XOR: in order
        self.assertAlmostEqual(float(seq.x[3, xor]), 1.0)        # the XOR of c and d: one child per variant
        par = build_graph(["AND", ["XOR", 2, 3], 0, 1], ctx, None, False)
        self.assertLess(float(par.x[0, strictly]), 1.0)


class FastPathTests(unittest.TestCase):
    """The compiled kernels (src/gnn/fast.py) against the NumPy reference: the same tree features and allowed actions,
    scores within float32 rounding, the same draws."""

    def setUp(self):
        from src.gnn import fast
        if not fast.AVAILABLE:
            self.skipTest("Numba is not installed (the NumPy reference runs instead)")
        random.seed(3)
        self.variants = [[random.randrange(len(ACTIVITIES)) for _ in range(random.randint(2, 12))] for _ in range(40)]
        self.ctx = LogContext(self.variants)
        self.index = {a: i for i, a in enumerate(ACTIVITIES)}

    def _both(self, fn):
        import src.gnn.chooser as C
        import src.gnn.graph as G
        import src.gnn.infer as I
        flags = (G.USE_FAST, I.USE_FAST, C.USE_FAST)
        try:
            out = []
            for on in (False, True):
                G.USE_FAST = I.USE_FAST = C.USE_FAST = on
                out.append(fn())
            return out
        finally:
            G.USE_FAST, I.USE_FAST, C.USE_FAST = flags

    def test_same_features_and_actions(self):
        from src.gnn.chooser import GNNChooser
        for tree in random_trees(60, seed=12):
            value = tree_to_value(tree, self.index)
            ref, got = self._both(lambda: build_graph(value, self.ctx, 75.0, True))
            np.testing.assert_array_equal(ref.x, got.x)
            for f in ("parent", "next_sibling", "activity", "kind", "non_tau", "n_children", "glob"):
                np.testing.assert_array_equal(getattr(ref, f), getattr(got, f))
            z = np.zeros((ref.n, N_SLOTS), np.float32)
            a, b = self._both(lambda: GNNChooser._actions(ref, z))
            np.testing.assert_array_equal(a[0], b[0])
            np.testing.assert_array_equal(a[1], b[1])
        # no variants, and an activity the log does not have
        empty = LogContext([])
        ref, got = self._both(lambda: build_graph(["SEQ", 0, ["XOR", 1, None]], empty, None, False))
        np.testing.assert_array_equal(ref.x, got.x)

    def test_same_scores(self):
        import os
        path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "GNN", "models", "v1_tree",
                            "weights.npz")
        model = GNNModel.load(path)
        graphs = [build_graph(tree_to_value(t, self.index), self.ctx, 70.0, i % 2 == 0)
                  for i, t in enumerate(random_trees(15, seed=13))]
        ref, got = self._both(lambda: model.score(graphs, self.ctx))
        for r, g in zip(ref, got):
            self.assertEqual(r.shape, g.shape)
            self.assertLess(float(np.abs(r - g).max()), 1e-4)

    def test_same_scores_at_other_model_sizes(self):
        # GNN/run_size.py: models smaller and bigger than 48 x 4 run through the same compiled forward pass
        try:
            import torch
        except ImportError:
            self.skipTest("PyTorch is not installed (only needed for training)")
        import os
        import sys
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "GNN"))
        from model import GNN
        graphs = [build_graph(tree_to_value(t, self.index), self.ctx, 70.0, i % 2 == 0)
                  for i, t in enumerate(random_trees(10, seed=14))]
        for hidden, layers in ((16, 2), (32, 3), (96, 4), (64, 6)):
            torch.manual_seed(hidden + layers)
            net = GNN(hidden=hidden, layers=layers, use_activities=False).eval()
            model = GNNModel({k: v.detach().numpy() for k, v in net.state_dict().items()}, {"model": net.config})
            ref, got = self._both(lambda: model.score(graphs, self.ctx))
            for r, g in zip(ref, got):
                self.assertEqual(r.shape, g.shape)
                self.assertLess(float(np.abs(r - g).max()), 1e-4, f"{hidden} x {layers}")

    def test_same_draws(self):
        from src.gnn.chooser import GNNChooser
        rng = np.random.default_rng(1)
        for tau, eps in ((0.1, 0.1), (0.001, 0.0)):
            chooser = GNNChooser("unused", tau=tau, eps=eps)
            for t in range(30):
                n = int(rng.integers(1, 80))
                entry = (np.arange(n), rng.integers(0, N_SLOTS, n), rng.normal(0, 3, n).astype(np.float32))
                full = chooser._with_probabilities(entry)
                for k in range(n + 2):   # the cached probabilities and the ones made on the spot give the same draw
                    random.seed(k)
                    a = chooser._sample(entry, None)
                    random.seed(k)
                    b = chooser._sample(full, None)
                    self.assertEqual(a, b)


class ChooserTests(unittest.TestCase):
    """GTM with the GNN chooser (an untrained model: only that the run works, not that it is good)."""

    def test_gtm_runs_with_the_gnn_chooser(self):
        try:
            import torch
        except ImportError:
            self.skipTest("PyTorch is not installed (needed here only to make a model)")
        import os
        import sys
        import tempfile
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "GNN"))
        from model import GNN
        from src.EventLog import EventLog
        from src.GeneticAlgorithm import GeneticAlgorithm
        from src.SupressPrints import SuppressPrints
        from src.gnn.chooser import GNNChooser
        from src.utils import build_hyperparameters
        torch.manual_seed(0)
        model = GNN(hidden=16, layers=2, use_activities=False)
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "weights.npz")
            np.savez(path, __config__=np.array('{"model": %s}' % str(model.config).replace("'", '"')
                                               .replace("False", "false").replace("True", "true")),
                     **{k: v.detach().numpy() for k, v in model.state_dict().items()})
            random.seed(1)
            rng = random.Random(1)
            log = EventLog.from_trace_list(["".join(rng.choice("abcdefg") for _ in range(rng.randint(3, 8)))
                                            for _ in range(200)])
            chooser = GNNChooser(path, tau=0.3, eps=0.1)
            hp = build_hyperparameters(20, 4, 0, 10, 0.75, 0.6, 0.05, 0.98, 0.0, 0.05, chooser=chooser)
            ga = GeneticAlgorithm()
            with SuppressPrints():
                best = ga.run(eventlog=log, stagnation_limit=None, time_limit=4, **hp)
        activities = sorted(log.unique_activities())
        self.assertTrue(best.is_strictly_valid(activities))
        self.assertGreater(len(ga.monitor.generations), 2)
        stats = chooser.summary()
        self.assertGreater(stats["calls"], 0)
        self.assertEqual(stats["fallbacks"], 0)
        for population in ga.monitor.populations[1:]:
            for tree in population.get_population():
                self.assertTrue(tree.is_strictly_valid(activities))


    def test_control_choosers(self):
        """The GNN chooser's sampling without the GNN: valid runs, and the type weighting gives every mutation type
        the same chance."""
        from src.EventLog import EventLog
        from src.GeneticAlgorithm import GeneticAlgorithm
        from src.SupressPrints import SuppressPrints
        from src.gnn.chooser import ControlChooser
        from src.gnn.graph import structure_graph
        from src.utils import build_hyperparameters
        index = {a: i for i, a in enumerate(ACTIVITIES)}
        control = ControlChooser("type")
        for tree in random_trees(10, seed=12):
            g = structure_graph(tree_to_value(tree, index))
            nodes, slots, scores = control._actions(g, weights=control._weights)
            p = np.exp(scores)
            self.assertAlmostEqual(float(p.sum()), 1.0, places=6)
            types = np.where(slots < 4, 0, slots - 3)
            for t in np.unique(types):
                self.assertAlmostEqual(float(p[types == t].sum()), 1.0 / len(np.unique(types)), places=6)
        rng = random.Random(2)
        log = EventLog.from_trace_list(["".join(rng.choice("abcdef") for _ in range(rng.randint(3, 7)))
                                        for _ in range(150)])
        activities = sorted(log.unique_activities())
        for weighting in ("type", "uniform"):
            random.seed(3)
            chooser = ControlChooser(weighting)
            hp = build_hyperparameters(20, 4, 0, 10, 0.75, 0.6, 0.05, 0.98, 0.0, 0.05, chooser=chooser)
            ga = GeneticAlgorithm()
            with SuppressPrints():
                best = ga.run(eventlog=log, stagnation_limit=None, time_limit=3, **hp)
            self.assertTrue(best.is_strictly_valid(activities))
            self.assertGreater(chooser.summary()["calls"], 0)
            self.assertEqual(chooser.summary()["fallbacks"], 0)

    def test_sampling_with_eps_0_and_a_low_tau(self):
        """eps 0 and a tiny tau (the edges of the final tuning's space): every action is still drawn once before
        any repeats, in the order of the scores (the others' weights underflow next to the top action)."""
        from src.gnn.chooser import GNNChooser
        chooser = GNNChooser("unused.npz", tau=0.01, eps=0.0)
        nodes = np.array([0, 1, 2, 3])
        slots = np.array([4, 4, 5, 6])
        scores = np.array([2.0, -30.0, 5.0, 1.0])
        random.seed(0)
        drawn = [chooser._sample((nodes, slots, scores), "tree")[1] for _ in range(4)]
        self.assertEqual(drawn, [2, 0, 3, 1])
        self.assertEqual(chooser._sample((nodes, slots, scores), "tree")[1], 2)   # all drawn: starts again
        with self.assertRaises(ValueError):
            GNNChooser("unused.npz", tau=0.0, eps=0.1)

    def test_chooser_columns(self):
        """A settings row's chooser columns: eps 0 stays 0, an empty column gives the default; a removed option may
        only appear with its default value (src/utils.REMOVED_SETTINGS)."""
        from src.utils import chooser_from_row
        row = {"chooser": "gnn", "gnn_model": "GNN/models/v1_tree/weights.npz", "gnn_tau": 0.05, "gnn_eps": 0.0}
        c = chooser_from_row(row)
        self.assertEqual((c.tau, c.eps), (0.05, 0.0))
        c = chooser_from_row(dict(row, gnn_tau="", gnn_eps="0"))
        self.assertEqual((c.tau, c.eps), (0.1, 0.0))
        self.assertIsNone(chooser_from_row({"chooser": ""}))
        self.assertIsNotNone(chooser_from_row(dict(row, gnn_scope="all", gnn_detail_joint="")))
        for key, value in (("gnn_scope", "best_parent"), ("gnn_detail_joint", "1"), ("local_search", "stuck"),
                           ("mutations", "all"), ("type_choice", "thompson"), ("gnn_stuck_after", "10")):
            with self.assertRaises(ValueError):
                chooser_from_row(dict(row, **{key: value}))


class DetailTests(unittest.TestCase):
    """GNN v2b: the details of moves and removals (src/gnn/details.py), the detail model's NumPy forward pass against
    PyTorch's, and GTM runs that choose details."""

    def setUp(self):
        rng = random.Random(5)
        self.variants = [[rng.randrange(len(ACTIVITIES)) for _ in range(rng.randint(2, 12))] for _ in range(40)]
        self.variants.append(list(range(len(ACTIVITIES))))
        self.ctx = LogContext(self.variants)
        self.index = {a: i for i, a in enumerate(ACTIVITIES)}
        random.seed(9)
        self.trees = random_trees(40, seed=9)
        for t in self.trees:   # loops, taus and moves, so every kind of operator occurs
            for _ in range(random.randint(0, 6)):
                a = random.choice(actions.allowed_actions(t))
                actions.apply(t, a.kind, t.get_all_nodes()[a.node], a.operator, ACTIVITIES)

    def _sources(self, tree):
        return [(a.node, a.kind) for a in actions.allowed_actions(tree)
                if a.kind in ("leaf_addition", "subtree_removal")]

    def test_every_detail_gives_a_valid_tree(self):
        """Every candidate gives a strictly valid tree with all activities, and most give a new model. (When the
        details were built, the candidates were also checked to give the same models as every full move and removal
        of GNN v2's headroom measurement, GNN/headroom.py, now in the git history.) A few candidates can still
        give the tree back: a move into a nested operator of the same kind (SEQ(a, SEQ(b, c)) = SEQ(a, b, c))."""
        from src.gnn import details
        from src.gnn.graph import structure_graph
        for tree in self.trees:
            g = structure_graph(tree_to_value(tree, self.index))
            original = canonical(tree)
            for node, kind in self._sources(tree):
                removal = kind == "subtree_removal"
                target, position, shape = details.candidates(g, node, removal)
                children = set()
                for t, p, sh in zip(target, position, shape):
                    copy = deep_copy_tree(tree)
                    child = actions.apply(copy, kind, copy.get_all_nodes()[node], None, ACTIVITIES,
                                          detail=(int(t), int(p), int(sh)))
                    self.assertTrue(child.is_strictly_valid(ACTIVITIES))
                    children.add(canonical(child))
                if len(target):
                    self.assertTrue(children - {original})

    def test_features(self):
        from src.gnn import details
        for tree in self.trees[:15]:
            g = build_graph(tree_to_value(tree, self.index), self.ctx, 80.0, False)
            for node, kind in self._sources(tree):
                removal = kind == "subtree_removal"
                target, position, shape = details.candidates(g, node, removal)
                f, left, right = details.features(g, self.ctx, node, removal, target, position, shape)
                self.assertEqual(f.shape, (len(target), details.N_DETAIL_FEATURES))
                self.assertTrue(np.all(np.isfinite(f)))
                self.assertTrue(np.all(f[:, 1:6].sum(1) == 1) and np.all(f[:, 6:10].sum(1) == 1))
                for c in range(len(target)):
                    for nb in (left[c], right[c]):     # a neighbour is a child of the target, never the source
                        if nb >= 0:
                            self.assertEqual(g.parent[nb], target[c])
                            self.assertNotEqual(nb, node)

    def test_numpy_detail_model_matches_pytorch(self):
        try:
            import torch
        except ImportError:
            self.skipTest("PyTorch is not installed (only needed for training)")
        import os
        import sys
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "GNN"))
        from model import DetailGNN, to_torch
        import src.gnn.infer as I
        from src.gnn import details
        torch.manual_seed(0)
        model = DetailGNN(hidden=16, layers=3).eval()
        numpy_model = I.DetailModel({k: v.detach().numpy() for k, v in model.state_dict().items()},
                                    {"model": model.config})
        trees = self.trees[:8]
        graphs = [build_graph(tree_to_value(t, self.index), self.ctx, 75.0, i % 2 == 1) for i, t in enumerate(trees)]
        b = batch_graphs(graphs, self.ctx, use_activities=False)
        offsets = np.r_[0, np.cumsum([g.n for g in graphs])]
        cols = {k: [] for k in ("c_src", "c_tgt", "c_left", "c_right", "c_graph", "c_x")}
        per_tree = []
        for j, (tree, g) in enumerate(zip(trees, graphs)):
            node, kind = self._sources(tree)[0]
            removal = kind == "subtree_removal"
            target, position, shape = details.candidates(g, node, removal)
            f, left, right = details.features(g, self.ctx, node, removal, target, position, shape)
            o = offsets[j]
            cols["c_src"].append(np.full(len(target), node + o))
            cols["c_tgt"].append(target + o)
            cols["c_left"].append(np.where(left >= 0, left + o, -1))
            cols["c_right"].append(np.where(right >= 0, right + o, -1))
            cols["c_graph"].append(np.full(len(target), j))
            cols["c_x"].append(f)
            per_tree.append((node, target, left, right, f))
        b.update({k: np.concatenate(v) for k, v in cols.items()})
        with torch.no_grad():
            z_t = model(to_torch(b)).numpy()
        flags = I.USE_FAST
        try:
            for on in ((False, True) if flags else (False,)):
                I.USE_FAST = on
                ht, v = numpy_model.encode(graphs)
                z_n = np.concatenate([numpy_model.score_candidates(ht[offsets[j]:offsets[j + 1]], v[j], *per_tree[j])
                                      for j in range(len(graphs))])
                self.assertLess(float(np.abs(z_t - z_n).max()), 1e-4)
        finally:
            I.USE_FAST = flags

    def test_gtm_runs_with_details(self):
        """GTM with GNN v1's choice and details: by an (untrained) detail model, uniformly random, and with a share of
        the draws made moves or removals. Every population valid; every move and removal got its detail."""
        try:
            import torch
        except ImportError:
            self.skipTest("PyTorch is not installed (needed here only to make the models)")
        import json
        import os
        import sys
        import tempfile
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "GNN"))
        from model import GNN, DetailGNN
        from src.EventLog import EventLog
        from src.GeneticAlgorithm import GeneticAlgorithm
        from src.SupressPrints import SuppressPrints
        from src.gnn.chooser import GNNChooser
        from src.utils import build_hyperparameters
        torch.manual_seed(0)
        with tempfile.TemporaryDirectory() as folder:
            paths = {}
            for name, m in (("v1", GNN(hidden=16, layers=2, use_activities=False)), ("detail", DetailGNN(16, 2))):
                paths[name] = os.path.join(folder, f"{name}.npz")
                np.savez(paths[name], __config__=np.array(json.dumps({"model": m.config})),
                         **{k: v.detach().numpy() for k, v in m.state_dict().items()})
            rng = random.Random(1)
            log = EventLog.from_trace_list(["".join(rng.choice("abcdefg") for _ in range(rng.randint(3, 8)))
                                            for _ in range(200)])
            activities = sorted(log.unique_activities())
            for detail, share in ((paths["detail"], 0.0), ("uniform", 0.0), (paths["detail"], 0.5)):
                random.seed(1)
                chooser = GNNChooser(paths["v1"], tau=0.3, eps=0.1, detail_model=detail, detail_share=share)
                hp = build_hyperparameters(20, 4, 0, 10, 0.75, 0.6, 0.05, 0.98, 0.0, 0.05, chooser=chooser)
                ga = GeneticAlgorithm()
                with SuppressPrints():
                    best = ga.run(eventlog=log, stagnation_limit=None, time_limit=3, **hp)
                self.assertTrue(best.is_strictly_valid(activities))
                for population in ga.monitor.populations[1:]:
                    for tree in population.get_population():
                        self.assertTrue(tree.is_strictly_valid(activities))
                s = chooser.summary()
                self.assertEqual(s["fallbacks"], 0)
                moves = s["kinds"]["subtree_removal"] + s["kinds"]["leaf_addition"]
                self.assertGreater(s["details"], 0)
                self.assertEqual(s["details"] + s["detail_none"], moves)
                if share:
                    self.assertGreater(moves / sum(s["kinds"].values()), share * 0.8)

    def test_detail_columns(self):
        from src.utils import chooser_from_row
        row = {"chooser": "gnn", "gnn_model": "GNN/models/v1_tree/weights.npz", "gnn_detail_model": "uniform",
               "gnn_detail_tau": "0.2", "gnn_detail_eps": "1", "gnn_detail_share": "0.3"}
        c = chooser_from_row(row)
        self.assertEqual((c.detail_path, c.detail_tau, c.detail_eps, c.detail_share), ("uniform", 0.2, 1.0, 0.3))
        c = chooser_from_row(dict(row, gnn_detail_model="", gnn_detail_share=""))
        self.assertEqual((c.detail_path, c.detail_share), (None, 0.0))


class V3aTests(unittest.TestCase):
    """The final choice on the full log (GeneticAlgorithm final_selection "full"; GNN v3a's idea A)."""

    def test_final_candidates(self):
        from src.GeneticAlgorithm import final_candidates
        self.assertEqual(final_candidates(0), [])
        self.assertEqual(final_candidates(1), [0])
        self.assertEqual(final_candidates(14), [13, 12, 11, 10, 8, 5, 0])
        self.assertEqual(final_candidates(100), [99, 98, 97, 96, 94, 91, 86, 78, 65, 44, 10, 0])

    def test_final_choice_on_the_full_log(self):
        """final_selection full returns the champion that is best on the full log among those it judged (the newest
        always), records its choice, and keeps to the time limit."""
        import time
        from src.EventLog import EventLog
        from src.GeneticAlgorithm import GeneticAlgorithm
        from src.SupressPrints import SuppressPrints
        from src.utils import build_hyperparameters
        rng = random.Random(2)
        traces = ["".join(rng.choice("abcdefg") for _ in range(rng.randint(3, 8))) for _ in range(300)]
        log = EventLog.from_trace_list(traces)
        random.seed(2)
        hp = build_hyperparameters(20, 4, 0, 10, 0.75, 0.6, 0.05, 0.9, 0.01, 0.05, final_selection="full")
        self.assertEqual(hp["final_selection"], "full")
        ga = GeneticAlgorithm()
        t = time.time()
        with SuppressPrints():
            best = ga.run(eventlog=log, stagnation_limit=None, time_limit=3, **hp)
        self.assertLess(time.time() - t, 3.5)
        choice = ga.final_choice
        self.assertIsNotNone(choice)
        self.assertIs(best, ga.champions[choice["index"]])
        self.assertGreaterEqual(choice["judged"], 1)
        self.assertGreaterEqual(choice["gain"], 0)
        judge = GeneticAlgorithm._full_log_objective(hp["objective"], log)
        self.assertGreaterEqual(judge.fitness(best) + 1e-9, judge.fitness(ga.champions[-1]))
        self.assertAlmostEqual(ga.final_reserve, 0.075)  # 2.5 % of 3 s
        self.assertLess(choice["seconds"], 0.075 + 0.5)
        # without it: GTM as it was (the best tree on the filtered log)
        hp = build_hyperparameters(20, 4, 0, 10, 0.75, 0.6, 0.05, 0.9, 0.01, 0.05)
        ga = GeneticAlgorithm()
        with SuppressPrints():
            best = ga.run(eventlog=log, stagnation_limit=None, time_limit=2, **hp)
        self.assertIsNone(ga.final_choice)
        self.assertIs(best, ga.best_tree)

    def test_budgeted_final_check(self):
        """The budgeted final choice judges the newest first and stops when the budget is used (a started judgement
        is finished), and judges nothing when the setup took more than half the budget; the lean replay log gives
        the same scores."""
        from src.GeneticAlgorithm import judged_within, final_candidates
        order = final_candidates(30)            # 29, 28, 27, 26, 24, 21, 16, 8, 0
        sec = {i: 0.3 for i in range(30)}
        self.assertEqual(judged_within(order, 0.1, sec, 1.5), [29, 28, 27, 26, 24])   # 0.1 + 5 x 0.3 >= 1.5
        self.assertEqual(judged_within(order, 0.8, sec, 1.5), [])                       # setup > half the budget
        self.assertEqual(judged_within(order, 0.1, {i: 3.0 for i in range(30)}, 1.5), [29])
        self.assertEqual(judged_within(order, 5.0, sec, None), order)
        from src.EventLog import EventLog
        from src.Objective import Objective
        from src.GeneticAlgorithm import GeneticAlgorithm
        from src.SupressPrints import SuppressPrints
        from src.utils import build_hyperparameters
        rng = random.Random(4)
        log = EventLog.from_trace_list(["".join(rng.choice("abcdef") for _ in range(rng.randint(2, 7)))
                                        for _ in range(200)])
        random.seed(4)
        hp = build_hyperparameters(20, 4, 0, 10, 0.75, 0.6, 0.05, 0.9, 0.01, 0.05)
        ga = GeneticAlgorithm()
        with SuppressPrints():
            tree = ga.run(eventlog=log, stagnation_limit=None, time_limit=1, **hp)
        lean = GeneticAlgorithm._full_log_objective(hp["objective"], log, lean=True)
        plain = GeneticAlgorithm._full_log_objective(hp["objective"], log)
        self.assertEqual(lean.fitness(tree), plain.fitness(tree))

    def test_columns(self):
        from src.utils import hyperparameters_from_row
        row = {"population_size": "41", "elite_count": "8", "random_count": "0", "tournament_size": "36",
               "tournament_mutation_rate": "0.75", "crossover_probability": "0.6", "log_filtering": "0.002",
               "coverage": "0.98", "min_support": "0.005", "activity_floor": "0.06", "chooser": "gnn",
               "gnn_model": "GNN/models/v1_tree/weights.npz", "gnn_detail_model": "uniform",
               "final_selection": "full"}
        args = hyperparameters_from_row(row)
        self.assertEqual(args["final_selection"], "full")
        args = hyperparameters_from_row(dict(row, final_selection="filtered"))
        self.assertIsNone(args["final_selection"])
        for wrong in ("best", "full_reserve"):   # full_reserve: the first version, removed
            with self.assertRaises(ValueError):
                hyperparameters_from_row(dict(row, final_selection=wrong))


class V3cTests(unittest.TestCase):
    """The number of mutations of a mutated child (src/MutationCount.py; GNN v3: two)."""

    def test_setting(self):
        from src.MutationCount import MutationCount
        for value in (None, "", "1", 1):
            self.assertIsNone(MutationCount.from_setting(value))
        self.assertEqual(MutationCount.from_setting("2").draw(), 2)
        for wrong in ("many", "thompson", "adaptive"):   # the adaptive counts were removed
            with self.assertRaises(ValueError):
                MutationCount.from_setting(wrong)

    def test_counts(self):
        """The statistics: children made, of them evaluated, of those better than their best parent by > 0.05."""
        from src.MutationCount import MutationCount

        class Child:
            def __init__(self, f):
                self.f = f

            def get_fitness(self):
                return self.f

        count = MutationCount(2)
        for _ in range(4):
            count.draw()
        for f in (1.0, 0.54, None):
            count.track(Child(f), 2, 0.5)
        count.new_generation()
        self.assertEqual(count.summary(), {"children_k2": 4, "evaluated_k2": 2, "improved_k2": 1})

    def test_children_get_k_mutations(self):
        """With a fixed count every mutated child gets that many chooser decisions (the unbatched and the batched
        loop), the run is valid, and a recorder cannot be used with it."""
        from src.EventLog import EventLog
        from src.GeneticAlgorithm import GeneticAlgorithm
        from src.Mutator import TournamentMutator
        from src.MutationCount import MutationCount
        from src.SupressPrints import SuppressPrints
        from src.gnn.chooser import ControlChooser, RandomChooser
        from src.utils import build_hyperparameters
        rng = random.Random(5)
        log = EventLog.from_trace_list(["".join(rng.choice("abcdef") for _ in range(rng.randint(3, 7)))
                                        for _ in range(150)])
        activities = sorted(log.unique_activities())
        for chooser in (RandomChooser(), ControlChooser(weighting="uniform")):
            calls = {"n": 0}
            if chooser.batched:
                original = chooser.choose_batch

                def counted(trees, *a, _o=original):
                    calls["n"] += len(trees)
                    return _o(trees, *a)
                chooser.choose_batch = counted
            else:
                original = chooser.choose

                def counted(tree, _o=original):
                    calls["n"] += 1
                    return _o(tree)
                chooser.choose = counted
            random.seed(6)
            hp = build_hyperparameters(20, 4, 0, 10, 0.75, 0.6, 0.05, 0.98, 0.0, 0.05, chooser=chooser,
                                       mutation_count="3")
            ga = GeneticAlgorithm()
            with SuppressPrints():
                best = ga.run(eventlog=log, stagnation_limit=None, time_limit=2, **hp)
            self.assertTrue(best.is_strictly_valid(activities))
            s = hp["mutator"].mutation_count.summary()
            self.assertEqual(set(s), {"children_k3", "evaluated_k3", "improved_k3"})
            self.assertGreater(s["children_k3"], 0)
            self.assertEqual(calls["n"], 3 * s["children_k3"], type(chooser).__name__)
        with self.assertRaises(ValueError):
            TournamentMutator(4, 0, 10, 0.75, 0.6, recorder=object(), mutation_count=MutationCount(2))

    def test_column(self):
        from src.utils import hyperparameters_from_row
        row = {"population_size": "41", "elite_count": "8", "random_count": "0", "tournament_size": "36",
               "tournament_mutation_rate": "0.75", "crossover_probability": "0.6", "log_filtering": "0.002",
               "coverage": "0.98", "min_support": "0.005", "activity_floor": "0.06"}
        from src.utils import build_hyperparameters
        self.assertIsNone(build_hyperparameters(**hyperparameters_from_row(row))["mutator"].mutation_count)
        hp = build_hyperparameters(**hyperparameters_from_row(dict(row, mutation_count="2")))
        self.assertEqual(hp["mutator"].mutation_count.fixed, 2)


class V3dTests(unittest.TestCase):
    """GNN v3d: other models choose a child's second and later mutations (the step chooser of src/Mutator.py)."""

    def test_step_chooser_chooses_the_later_mutations(self):
        """With always three mutations the chooser makes each child's first choice and the step chooser the other
        two; their statistics add up; a step chooser needs a mutation count and a batched chooser."""
        from src.EventLog import EventLog
        from src.GeneticAlgorithm import GeneticAlgorithm
        from src.Mutator import TournamentMutator
        from src.MutationCount import MutationCount
        from src.SupressPrints import SuppressPrints
        from src.gnn.chooser import ControlChooser, RandomChooser
        from src.utils import build_hyperparameters
        rng = random.Random(7)
        log = EventLog.from_trace_list(["".join(rng.choice("abcdef") for _ in range(rng.randint(3, 7)))
                                        for _ in range(150)])
        activities = sorted(log.unique_activities())
        first, step = ControlChooser(weighting="uniform"), ControlChooser(weighting="type")
        calls = {"first": 0, "step": 0}
        for name, chooser in (("first", first), ("step", step)):
            def counted(trees, *a, _o=chooser.choose_batch, _n=name):
                calls[_n] += len(trees)
                return _o(trees, *a)
            chooser.choose_batch = counted
        random.seed(8)
        hp = build_hyperparameters(20, 4, 0, 10, 0.75, 0.6, 0.05, 0.98, 0.0, 0.05, chooser=first, mutation_count="3",
                                   step_chooser=step)
        ga = GeneticAlgorithm()
        with SuppressPrints():
            best = ga.run(eventlog=log, stagnation_limit=None, time_limit=2, **hp)
        self.assertTrue(best.is_strictly_valid(activities))
        children = hp["mutator"].mutation_count.summary()["children_k3"]
        self.assertGreater(children, 0)
        self.assertEqual(calls["first"], children)
        self.assertEqual(calls["step"], 2 * children)
        s = hp["mutator"].gnn_summary()
        self.assertEqual(s["trees"], first.summary()["trees"] + step.summary()["trees"])
        with self.assertRaises(ValueError):
            TournamentMutator(4, 0, 10, 0.75, 0.6, chooser=ControlChooser(), step_chooser=ControlChooser())
        with self.assertRaises(ValueError):
            TournamentMutator(4, 0, 10, 0.75, 0.6, chooser=RandomChooser(), step_chooser=ControlChooser(),
                              mutation_count=MutationCount(2))

    def test_columns(self):
        """gnn_step_model gives the step chooser, with the row's tau and eps and, by default, its detail model."""
        from src.utils import build_hyperparameters, hyperparameters_from_row
        row = {"population_size": "41", "elite_count": "8", "random_count": "0", "tournament_size": "36",
               "tournament_mutation_rate": "0.75", "crossover_probability": "0.6", "log_filtering": "0.002",
               "coverage": "0.98", "min_support": "0.005", "activity_floor": "0.06", "chooser": "gnn",
               "gnn_model": "GNN/models/v1d_tree/weights.npz", "gnn_tau": "0.2", "gnn_eps": "0.1",
               "gnn_detail_model": "GNN/models/v2b2/weights.npz", "mutation_count": "2"}
        self.assertIsNone(build_hyperparameters(**hyperparameters_from_row(row))["mutator"].step_chooser)
        hp = build_hyperparameters(**hyperparameters_from_row(dict(row, gnn_step_model="GNN/models/v1d_tree/weights.npz")))
        step = hp["mutator"].step_chooser
        self.assertEqual((step.tau, step.eps), (0.2, 0.1))
        self.assertTrue(step.detail_path.endswith(os.path.join("v2b2", "weights.npz")))
        hp = build_hyperparameters(**hyperparameters_from_row(dict(row, gnn_step_model="GNN/models/v1d_tree/weights.npz",
                                                                   gnn_step_detail_model="uniform")))
        self.assertEqual(hp["mutator"].step_chooser.detail_path, "uniform")


class DeepTreeTests(unittest.TestCase):
    def test_scoring_a_deep_tree_after_the_run(self):
        """A tree thousands of levels deep (GTM has no size limit) is scored with GTM's big stack after the run;
        Python's default stack ends in a RecursionError."""
        import os
        import sys
        from src.EventLog import EventLog
        from src.GeneticAlgorithm import call_with_big_stack
        from src.Objective import Objective
        from src.SupressPrints import SuppressPrints
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "bayesian_optimization"))
        import bo_common as C
        log = EventLog.from_trace_list(["abc", "acb", "abcc"] * 10)
        tree = ProcessTree(operator=Operator.SEQUENCE)
        for a in "abc":
            tree.add_child(ProcessTree(label=a))
        for _ in range(3000):
            outer = ProcessTree(operator=Operator.SEQUENCE)
            outer.add_child(tree)
            tree = outer
        self.assertEqual(C.tree_size(tree), (3004, 3002))
        objective = Objective(dict(C.OBJECTIVE))
        with SuppressPrints():
            objective.set_event_log(log)
            with self.assertRaises(RecursionError):
                objective.fitness(tree)
            score = call_with_big_stack(objective.fitness, tree)
        self.assertGreater(score, 0)


class OriginalGTMTests(unittest.TestCase):
    def _original(self):
        import os
        import sys
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        sys.path.insert(0, os.path.join(root, "tests", "original_gtm"))
        import original
        return root, original

    def test_original_runs_with_and_without_the_gnn(self):
        """The GTM paper's published code (tests/original_gtm) runs on our event log, with its random mutations, with
        the GNN choosing them, and with GNN v3 (details, two mutations, the second-step models); its best tree
        converts to ours with every activity."""
        import csv
        import os
        import numpy as np
        from src.EventLog import EventLog
        from src.SupressPrints import SuppressPrints
        root, original = self._original()
        log = EventLog.from_trace_list(["abcd", "acbd", "abcbcd", "ad"] * 10)
        rows = {}
        for version in ("original", "original_gnn_v3"):
            with open(os.path.join(root, "GNN", "versions", version, "best_parameters_bo.csv")) as fh:
                rows[version] = next(csv.DictReader(fh))
        # the GNN's action model alone (as GNN v1 chose them): GNN v3's row without its details, count and step models
        rows["original_gnn"] = {k: v for k, v in rows["original_gnn_v3"].items()
                                if k not in ("gnn_detail_model", "mutation_count", "gnn_step_model",
                                             "gnn_step_detail_model")}
        for version, settings in rows.items():
            models = [settings.get(k) for k in ("gnn_model", "gnn_detail_model", "gnn_step_model",
                                                "gnn_step_detail_model") if settings.get(k)]
            if any(not os.path.exists(os.path.join(root, m)) for m in models):
                continue
            random.seed(0)
            np.random.seed(0)
            ga, hp = original.new_run(settings)
            with SuppressPrints():
                best = original.run_ga(ga, hp, log, 2, 50)
            tree = original.to_our_tree(best)
            self.assertEqual(str(tree), str(best))
            self.assertEqual(sorted(tree.get_all_activities()), list("abcd"))
            self.assertGreater(len(ga.monitor.generations), 1)
            mutator = hp["mutator"]
            if version != "original":
                self.assertGreater(mutator.chooser.summary()["calls"], 0)
                self.assertEqual(mutator.chooser.summary()["fallbacks"], 0)
            if version == "original_gnn_v3":
                counts = mutator.mutation_count.summary()
                self.assertGreater(counts["children_k2"], 0)
                self.assertGreater(counts["evaluated_k2"], 0)
                step = mutator.step_chooser.summary()
                self.assertGreater(step["calls"], 0)
                self.assertEqual(step["fallbacks"], 0)
                self.assertEqual(step["trees"], mutator.chooser.summary()["trees"])   # every mutated child twice
                summary = mutator.gnn_summary()
                self.assertGreater(summary["details"], 0)
                self.assertEqual(summary["calls"], mutator.chooser.summary()["calls"] + step["calls"])

    def test_original_details_as_ours(self):
        """A move or a removal with a chosen detail gives the same tree on an original tree as ours does
        (src/gnn/actions.apply_detail), whenever the original's validity rule lets the node leave its parent."""
        from src.Mutator import deep_copy_tree
        from src.RandomTreeGenerator import BottomUpRandomBinaryGenerator
        from src.gnn import actions, details
        from src.gnn.graph import structure_graph
        from src.gnn.serialize import tree_to_value
        _, original = self._original()
        from gtm_original.Mutator import deep_copy_tree as copy_original
        from gtm_original.ProcessTree import ProcessTree as OT, Operator as OO

        def to_original(node, parent=None):
            new = OT(operator=OO(node.operator.value) if node.operator is not None else None, label=node.label,
                     parent=parent)
            new.children = [to_original(child, new) for child in node.children]
            return new
        activities = list("abcdefg")
        index = {a: i for i, a in enumerate(activities)}
        random.seed(3)
        compared = 0
        for tree in BottomUpRandomBinaryGenerator().generate_population(activities, n=12).get_population():
            theirs = to_original(tree)
            self.assertEqual(str(theirs), str(tree))
            g = structure_graph(tree_to_value(tree, index))
            for action in actions.allowed_actions(tree):
                if action.kind not in ("subtree_removal", "leaf_addition"):
                    continue
                for detail in zip(*details.candidates(g, action.node, action.kind == "subtree_removal")):
                    detail = tuple(int(x) for x in detail)
                    ours = deep_copy_tree(tree)
                    ours = actions.apply_detail(ours, action.kind, ours.get_all_nodes()[action.node], detail)
                    t = copy_original(theirs)
                    node = t.get_all_nodes()[action.node]
                    node.parent.children.remove(node)
                    allowed = node.parent.is_valid()   # the original's rule
                    t = copy_original(theirs)
                    out = original.apply_detail(t, action.kind, t.get_all_nodes()[action.node], detail)
                    if allowed:
                        self.assertEqual(str(out), str(ours))
                        compared += 1
                    else:   # put back at the end, as the original's move and removal do
                        self.assertEqual(sorted(str(c) for c in out.get_all_nodes()),
                                         sorted(str(c) for c in theirs.get_all_nodes()))
        self.assertGreater(compared, 500)


if __name__ == "__main__":
    unittest.main()
