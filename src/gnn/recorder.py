"""Records every mutation of a GTM run, as training data for the GNN: the tree before, the action, the child, and what
became of the child. It makes no random calls, so a run with a recorder is the same run as without one.

What one record holds (one JSON object per line in a gzip file; the first line is a header with the run's activity
list, which the trees index into, see src/gnn/serialize.py):
    g             the generation the child was made for (1 = the first new population)
    kind, node    the mutation type and the index of its node in the tree before (pre-order, get_all_nodes())
    op            for an operator swap the operator the node got (may be its old one: GTM's random choice allows it)
    crossover     whether the tree before was a crossover child (then not evaluated: before_obj is null)
    before, after the trees (serialized)
    before_obj    GTM's objective of the tree before, when known (the best parent was evaluated)
    parent_obj    GTM's objective of the tournament's best parent (always known): for a crossover child the tree
                  it came from, so a mutation can be compared with where the child started, not only with the
                  crossover child (which is usually worse than its parent)
    outcome       added, same_as_parent or duplicate (only added children are evaluated by GTM)
    after_obj     GTM's objective of the child, when GTM evaluated it (added children; read one generation later)
Labels for the other trees are computed afterwards by evaluating the saved trees (GNN/record.py).
"""
import gzip
import json
from typing import Iterable, Optional

from src.ProcessTree import ProcessTree
from src.gnn.actions import Action
from src.gnn.serialize import tree_to_value


class MutationRecorder:
    def __init__(self, activities: Iterable[str], info: Optional[dict] = None):
        self.activities = sorted(activities)
        self.index = {a: i for i, a in enumerate(self.activities)}
        self.info = dict(info or {})
        self.generation = 0
        self.rows = []      # finished records
        self.pending = []   # this generation's records whose child may still be evaluated: (record, child)

    def on_generation(self):
        """Called when a new population is started: the children of the last one have been evaluated by now."""
        self._finish()
        self.generation += 1

    def record(self, before: ProcessTree, action: Action, child: ProcessTree, crossover: bool, outcome: str,
               parent: Optional[ProcessTree] = None):
        row = {"g": self.generation, "kind": action.kind, "node": action.node,
               "op": action.operator.value if action.operator is not None else None, "crossover": crossover,
               "before": tree_to_value(before, self.index), "after": tree_to_value(child, self.index),
               "before_obj": before.get_fitness(), "outcome": outcome, "after_obj": None,
               "parent_obj": parent.get_fitness() if parent is not None else None}
        self.pending.append((row, child))

    def _finish(self):
        for row, child in self.pending:
            row["after_obj"] = child.get_fitness()
            self.rows.append(row)
        self.pending = []

    def save(self, path: str):
        """Writes the header and every record (gzip, one JSON object per line)."""
        self._finish()
        with gzip.open(path, "wt", encoding="utf-8") as fh:
            fh.write(json.dumps({"header": True, "activities": self.activities, "records": len(self.rows),
                                 **self.info}) + "\n")
            for row in self.rows:
                fh.write(json.dumps(row, separators=(",", ":")) + "\n")


def load(path: str):
    """(header, records) of a saved recording."""
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        header = json.loads(fh.readline())
        rows = [json.loads(line) for line in fh]
    return header, rows
