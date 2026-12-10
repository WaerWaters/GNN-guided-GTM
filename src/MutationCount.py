"""How many mutations a mutated child gets (GNN v3: two).

GTM gives every mutated child one mutation. With a mutation count k, a mutated child gets k mutations in a row, each
chosen by the chooser (the GNN, or GTM's random choice) on the tree so far. The count also keeps statistics for the
result tables: per k, the children made, of them evaluated, and of those better than their best parent by more than
GAIN (known one generation later, when the child has been evaluated; a child that was not added to the population is
not evaluated and does not count).

Why (the GNN v3 plan, 5 Dec 2026): early in a run two GNN-chosen mutations improved the best tree much more often than
one on some logs, and in full runs always two mutations beat one at every point of the run. Adaptive counts (k = 1, 2
or 3 per child from what worked recently) were tried and dropped (their code was removed on 10 Dec 2026).
"""
from typing import Optional

GAIN = 0.05


class MutationCount:
    def __init__(self, k: int):
        """k: the number of mutations of every mutated child (2, 3, ...)."""
        self.fixed = int(float(k))
        if self.fixed < 1:
            raise ValueError(f"a mutation count must be at least 1, not {k!r}")
        self.gain = GAIN
        self.reset()

    @classmethod
    def from_setting(cls, value) -> Optional["MutationCount"]:
        """The mutation_count column: empty or 1 -> None (one mutation per child, GTM as it was), 2, 3, ... (fixed)."""
        v = str(value if value is not None else "").strip().lower()
        if v in ("", "1", "1.0"):
            return None
        try:
            k = int(float(v))
        except ValueError:
            raise ValueError(f"mutation_count must be empty or a number of mutations, not {value!r}")
        return None if k == 1 else cls(k)

    def reset(self):
        """A new run."""
        self.pending = []   # (child, k, its best parent's objective), not evaluated yet
        self.counts = {f"{what}_k{self.fixed}": 0 for what in ("children", "evaluated", "improved")}

    def draw(self) -> int:
        """The number of mutations of the next mutated child."""
        self.counts[f"children_k{self.fixed}"] += 1
        return self.fixed

    def track(self, child, k: int, parent_objective):
        """A child that was added to the new population (it will be evaluated before the next generation)."""
        if parent_objective is not None:
            self.pending.append((child, k, parent_objective))

    def new_generation(self):
        """Called when the next population is made: the last generation's children have been evaluated."""
        for child, k, parent in self.pending:
            objective = child.get_fitness()
            if objective is None:   # not evaluated (the time limit came first)
                continue
            self.counts[f"evaluated_k{k}"] += 1
            self.counts[f"improved_k{k}"] += int(objective > parent + self.gain)
        self.pending = []

    def summary(self) -> dict:
        """Counts over the run: children made with k mutations, of them evaluated, of those better than their best
        parent."""
        return dict(self.counts)
