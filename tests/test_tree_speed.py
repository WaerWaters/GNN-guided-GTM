"""The faster tree helpers of src/Mutator.py (9 Dec 2026) give exactly what the earlier code gave: canonical() the
same strings as the two-pass normal form, deep_copy_tree() the same trees with the attributes ProcessTree.__init__
sets, in its order."""
import os
import random
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from src.ProcessTree import ProcessTree, Operator  # noqa: E402
from src.Mutator import canonical, deep_copy_tree  # noqa: E402

_UNORDERED = (Operator.XOR, Operator.PARALLEL, Operator.OR)
_MERGEABLE = (Operator.SEQUENCE, Operator.XOR, Operator.PARALLEL)


def _old_normal_form(node):   # the code before 9 Dec 2026
    if node.operator is None:
        return ("leaf", node.label if node.label is not None else "tau")
    op = node.operator
    kids = [_old_normal_form(c) for c in node.children]
    if op in _MERGEABLE + (Operator.OR,) and len(kids) == 1:
        return kids[0]
    if op in _MERGEABLE:
        merged = []
        for k in kids:
            merged.extend(k[1] if k[0] == op else [k])
        kids = merged
    if op in _UNORDERED:
        kids = sorted(kids, key=_old_text)
    elif op == Operator.LOOP and len(kids) > 2:
        kids = kids[:1] + sorted(kids[1:], key=_old_text)
    return (op, kids)


def _old_text(form):
    if form[0] == "leaf":
        return form[1]
    return f"{form[0]}(" + ",".join([_old_text(k) for k in form[1]]) + ")"


def random_tree(rng, depth=0):
    if depth > 4 or rng.random() < 0.35:
        return ProcessTree(label=rng.choice(["a", "b", "c", "d", "e", None, "a,b", "f(g)", "tau"]))
    tree = ProcessTree(operator=rng.choice([Operator.SEQUENCE, Operator.XOR, Operator.PARALLEL, Operator.LOOP,
                                            Operator.OR]))
    for _ in range(rng.randint(1, 4)):
        tree.add_child(random_tree(rng, depth + 1))
    return tree


class TreeSpeedTests(unittest.TestCase):
    def setUp(self):
        rng = random.Random(0)
        self.trees = [random_tree(rng) for _ in range(5000)]

    def test_canonical_as_before(self):
        for tree in self.trees:
            self.assertEqual(canonical(tree), _old_text(_old_normal_form(tree)))

    def test_deep_copy_as_before(self):
        self.assertEqual(list(vars(deep_copy_tree(ProcessTree(label="a")))), list(vars(ProcessTree())))
        for tree in self.trees[:1000]:
            tree.fitness = 1.0
            copy = deep_copy_tree(tree)
            old, new = tree.get_all_nodes(), copy.get_all_nodes()
            self.assertEqual(len(old), len(new))
            index = {id(n): i for i, n in enumerate(new)}
            old_index = {id(n): i for i, n in enumerate(old)}
            for a, b in zip(old, new):
                self.assertIsNot(a, b)
                self.assertEqual((a.operator, a.label, len(a.children)), (b.operator, b.label, len(b.children)))
                self.assertIsNone(b.fitness)
                if a is tree:
                    self.assertIsNone(b.parent)
                else:
                    self.assertEqual(index[id(b.parent)], old_index[id(a.parent)])
            self.assertEqual(str(copy), str(tree))


if __name__ == "__main__":
    unittest.main()
