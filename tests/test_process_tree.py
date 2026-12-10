import os
import random
import sys
import unittest

from src.ProcessTree import Operator, ProcessTree

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "bayesian_optimization"))
import bo_common  # noqa: E402  (tree_record / tree_from_record: the trees saved by the validation)


class ProcessTreeValidityTests(unittest.TestCase):
    def make_loop(self, *children):
        loop = ProcessTree(operator=Operator.LOOP)
        for child in children:
            loop.add_child(child)
        return loop

    def make_tau(self):
        return ProcessTree()

    def make_activity(self, label):
        return ProcessTree(label=label)

    def test_loop_with_tau_as_second_child_is_valid(self):
        loop = self.make_loop(self.make_activity("a"), self.make_tau())

        self.assertTrue(loop.is_valid())

    def test_loop_with_tau_as_first_child_is_valid(self):
        loop = self.make_loop(self.make_tau(), self.make_activity("a"))

        self.assertTrue(loop.is_valid())

    def test_nested_loop_with_tau_is_valid(self):
        sequence = ProcessTree(operator=Operator.SEQUENCE)
        sequence.add_child(self.make_activity("a"))
        sequence.add_child(self.make_loop(self.make_activity("b"), self.make_tau()))
        sequence.add_child(self.make_activity("c"))

        self.assertTrue(sequence.is_valid())

    def test_loop_with_two_activities_remains_valid(self):
        loop = self.make_loop(self.make_activity("a"), self.make_activity("b"))

        self.assertTrue(loop.is_valid())

    def test_loop_with_only_tau_children_remains_invalid(self):
        loop = self.make_loop(self.make_tau(), self.make_tau())

        self.assertFalse(loop.is_valid())


class TreeRecordTests(unittest.TestCase):
    """bo_common.tree_record / tree_from_record give back the same tree (the validation's trees.jsonl)."""

    def test_same_tree(self):
        from tests.test_tree_net import ACTIVITIES, gtm_trees, random_tree
        rng = random.Random(3)
        trees = list(gtm_trees(50, 3)) + [random_tree(rng, ACTIVITIES) for _ in range(200)]
        odd = ProcessTree(operator=Operator.SEQUENCE)
        for label in ("a, b", "x (1)", "\u00e6\u00f8\u00e5", None):   # commas, brackets, other letters, tau
            odd.add_child(ProcessTree(label=label))
        for tree in trees + [odd]:
            back = bo_common.tree_from_record(bo_common.tree_record(tree))
            self.assertEqual(str(back), str(tree))
            self.assertEqual(bo_common.tree_record(back), bo_common.tree_record(tree))
            stack = [back]
            while stack:   # every child knows its parent
                n = stack.pop()
                self.assertTrue(all(c.parent is n for c in n.children))
                stack.extend(n.children)

    def test_deep_tree(self):
        root = node = ProcessTree(operator=Operator.SEQUENCE)
        for i in range(20000):   # deeper than Python's recursion limit
            child = ProcessTree(operator=Operator.XOR)
            node.add_child(ProcessTree(label=f"a{i}"))
            node.add_child(child)
            node = child
        node.add_child(ProcessTree(label="end"))
        node.add_child(ProcessTree())
        back = bo_common.tree_from_record(bo_common.tree_record(root))
        self.assertEqual(bo_common.tree_size(back), bo_common.tree_size(root))
        self.assertEqual(bo_common.tree_record(back), bo_common.tree_record(root))


if __name__ == "__main__":
    unittest.main()
