import unittest

from src.ProcessTree import Operator, ProcessTree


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


if __name__ == "__main__":
    unittest.main()
