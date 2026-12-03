"""Choosers pick the mutation GTM applies to a tree: the type, the node and, for an operator swap, the new operator.

RandomChooser is GTM as it was: a uniformly random type, then a uniformly random node of the kind that type needs, with
the same random calls in the same order as before, so the same seed gives the same run.

GNNChooser samples from a trained GNN's scores (src/gnn/infer.py) over the tree's allowed actions:
    p(a) = (1 - eps) softmax(s(a) / tau) + eps / |A|
so it keeps some randomness (always taking the top action would give the same child again and again, which GTM
rejects as a duplicate). It scores the trees of a generation in batches (TournamentMutator's batched loop), keeps
the scores of trees it has seen (the best parent is often mutated in many generations), and falls back to the random
choice for a tree it cannot score. It does not repeat an action on the same tree until all of the tree's actions
have been drawn (sampling without replacement, over the whole run): the best parent is mutated about a dozen times
per generation and often for many generations, and a repeated action mostly gives a child GTM rejects as a duplicate
(of a child of an earlier round or an elite tree made from it in an earlier generation). It also leaves out the
operator swaps of nodes with a single child (SEQ(a), XOR(a) and AND(a) are the same model: the child would equal
the tree). scope "best_parent" uses the GNN only for mutations of a tournament's best parent and the random choice
for crossover children. The model is loaded and the log's context built in set_log, so both count in the run's time.

ControlChooser is the GNN chooser without the GNN (fixed probabilities), the control for what the GNN's scores add.
"""
import math
import random
import time
from collections import OrderedDict
from typing import List, Optional, Sequence, Tuple

from src.ProcessTree import ProcessTree, Operator
from src.gnn.actions import MUTATION_TYPES, candidates

SWAP_OPERATORS = [Operator.SEQUENCE, Operator.XOR, Operator.PARALLEL, Operator.LOOP]


class RandomChooser:
    """Today's choice: random.choice over the four types, then random.choice over that type's candidate nodes."""
    name = "random"
    batched = False

    def choose(self, tree: ProcessTree) -> Tuple[str, ProcessTree, Optional[Operator]]:
        kind = random.choice(MUTATION_TYPES)
        node = random.choice(candidates(tree, kind))
        return kind, node, None


class GNNChooser:
    """Samples mutations from a GNN's scores; see the module text."""
    name = "gnn"
    batched = True

    def __init__(self, model_path: str, tau: float = 0.25, eps: float = 0.2, scope: str = "all",
                 cache_size: int = 4096):
        if scope not in ("all", "best_parent"):
            raise ValueError(f"scope must be 'all' or 'best_parent', not {scope!r}")
        if not tau > 0 or not 0 <= eps <= 1:
            raise ValueError(f"tau must be above 0 and eps between 0 and 1 (tau {tau}, eps {eps})")
        self.model_path = model_path
        self.tau = float(tau)
        self.eps = float(eps)
        self.scope = scope
        self.cache_size = cache_size
        self.model = None
        self.ctx = None
        self.index = None
        self.cache: "OrderedDict[str, tuple]" = OrderedDict()
        self.used = {}   # tree key -> indexes of the actions already drawn for it (until all were drawn)
        self.random = RandomChooser()
        self.stats = {"calls": 0, "trees": 0, "scored": 0, "cache_hits": 0, "fallbacks": 0, "random_scope": 0,
                      "repeats_avoided": 0,
                      "seconds": 0.0, "setup_seconds": 0.0, "kinds": {k: 0 for k in MUTATION_TYPES}}

    def set_log(self, event_log):
        """The run's filtered log (L_f): loads the model and builds the log's context (counted in the run's time)."""
        from src.gnn.infer import GNNModel
        from src.gnn.log_context import LogContext
        t = time.perf_counter()
        if self.model is None:
            self.model = GNNModel.load(self.model_path)
        activities = sorted({e.activity for trace in event_log.traces for e in trace.events})
        self.index = {a: i for i, a in enumerate(activities)}
        self.ctx = LogContext.from_eventlog(event_log, self.index)
        self.cache.clear()
        self.used.clear()
        self.stats["setup_seconds"] += time.perf_counter() - t

    def new_generation(self):
        """Called when a new population is started (the drawn actions are kept for the whole run)."""
        self.stats["generations"] = self.stats.get("generations", 0) + 1

    # ------------------------------------------------------------------ one tree (the unbatched path)
    def choose(self, tree: ProcessTree) -> Tuple[str, ProcessTree, Optional[Operator]]:
        kind, node, op = self.choose_batch([tree], [None], [False])[0]
        return kind, tree.get_all_nodes()[node], op

    # ------------------------------------------------------------------ a batch of trees
    def choose_batch(self, trees: Sequence[ProcessTree], objectives: Sequence[Optional[float]],
                     crossover: Sequence[bool]) -> List[Tuple[str, int, Optional[Operator]]]:
        """For every tree (with its best parent's objective, and whether it is a crossover child): the chosen
        (type, node index in tree.get_all_nodes(), new operator for a swap)."""
        from src.gnn.serialize import tree_to_value
        t0 = time.perf_counter()
        self.stats["calls"] += 1
        self.stats["trees"] += len(trees)
        out: List[Optional[tuple]] = [None] * len(trees)
        todo = {}   # text -> (value, objective, crossover, [positions])
        for i, (tree, obj, cx) in enumerate(zip(trees, objectives, crossover)):
            if cx and self.scope == "best_parent":
                out[i] = self._random(tree)
                self.stats["random_scope"] += 1
                continue
            try:
                value = tree_to_value(tree, self.index)
            except Exception:
                out[i] = self._fallback(tree)
                continue
            tree_key = repr(value)                       # the drawn actions are kept per tree
            key = repr((tree_key, round(obj or 0.0, 6), bool(cx)))   # the scores also depend on these
            if key in self.cache:
                self.cache.move_to_end(key)
                self.stats["cache_hits"] += 1
                out[i] = self._sample(self.cache[key], tree_key)
            elif key in todo:
                todo[key][3].append(i)
            else:
                todo[key] = (value, obj, cx, [i], tree_key)
        if todo:
            keys = list(todo)
            try:
                for k, entry in zip(keys, self._entries([todo[k] for k in keys])):
                    self.cache[k] = entry
                    if len(self.cache) > self.cache_size:
                        self.cache.popitem(last=False)
                    if len(self.used) > self.cache_size:
                        self.used.pop(next(iter(self.used)))
                    for i in todo[k][3]:
                        out[i] = self._sample(entry, todo[k][4]) if entry is not None else self._fallback(trees[i])
                self.stats["scored"] += len(keys)
            except Exception:
                for k in keys:
                    for i in todo[k][3]:
                        if out[i] is None:
                            out[i] = self._fallback(trees[i])
        for kind, _, _ in out:
            self.stats["kinds"][kind] += 1
        self.stats["seconds"] += time.perf_counter() - t0
        return out

    def _entries(self, items):
        """(allowed action nodes, slots, scores) of new trees, items = [(value, objective, crossover, ...)]: one
        batched forward pass of the GNN."""
        from src.gnn.graph import build_graph
        graphs = [build_graph(value, self.ctx, obj, cx) for value, obj, cx, *_ in items]
        logits = self.model.score(graphs, self.ctx)
        return [self._actions(g, z) for g, z in zip(graphs, logits)]

    @staticmethod
    def _actions(g, z=None, weights=None):
        """A tree's allowed actions without the swaps of single-child nodes (SEQ(a) = XOR(a) = AND(a): the child
        would equal the tree), with their scores: the GNN's logits z, or log(weights)."""
        import numpy as np
        from src.gnn.graph import allowed_from_graph
        nodes, slots = allowed_from_graph(g)
        keep = ~((slots < 4) & (g.n_children[nodes] == 1))
        if keep.any():
            nodes, slots = nodes[keep], slots[keep]
        if not len(nodes):
            return None
        scores = z[nodes, slots] if z is not None else np.log(weights(g, nodes, slots))
        return nodes, slots, scores

    def _sample(self, entry, key=None):
        """An action drawn from p(a) = (1 - eps) softmax(s / tau) + eps / |A| (GTM's random generator), over the
        actions not yet drawn for this tree in this generation."""
        from src.gnn.graph import SLOTS
        if entry is None:
            raise ValueError("no allowed action")
        nodes, slots, scores = entry
        n = len(nodes)
        used = self.used.setdefault(key, set()) if key is not None else set()
        if len(used) >= n:
            used.clear()
        top = float(scores.max())
        weights = [math.exp((float(s) - top) / self.tau) for s in scores]
        total = sum(weights)
        p = [(1 - self.eps) * w / total + self.eps / n for w in weights]
        if used:
            self.stats["repeats_avoided"] += 1
            for j in used:
                p[j] = 0.0
        if not sum(p) > 0:
            # eps 0 and a low tau: the remaining actions' weights underflowed to 0 next to the drawn top action. The
            # same distribution (softmax over the remaining actions), computed from their own top score.
            rest = [j for j in range(n) if j not in used]
            top_rest = max(float(scores[j]) for j in rest)
            for j in rest:
                p[j] = math.exp((float(scores[j]) - top_rest) / self.tau)
        r = random.random() * sum(p)
        acc = 0.0
        pick = max(j for j in range(n) if p[j] > 0)
        for j in range(n):
            acc += p[j]
            if r < acc and p[j] > 0:
                pick = j
                break
        used.add(pick)
        kind, op = SLOTS[int(slots[pick])]
        operator = SWAP_OPERATORS[["SEQ", "XOR", "AND", "O"].index(op)] if op is not None else None
        return kind, int(nodes[pick]), operator

    def _random(self, tree):
        kind, node, op = self.random.choose(tree)
        return kind, next(i for i, m in enumerate(tree.get_all_nodes()) if m is node), op

    def _fallback(self, tree):
        self.stats["fallbacks"] += 1
        return self._random(tree)

    def summary(self) -> dict:
        """The run's GNN statistics (for the test scripts)."""
        s = dict(self.stats)
        s["kinds"] = dict(self.stats["kinds"])
        s["ms_per_call"] = 1000 * s["seconds"] / max(s["calls"], 1)
        return s


class ControlChooser(GNNChooser):
    """The control for the GNN chooser: everything the GNN chooser does except the GNN. The same batched rounds, the
    same allowed actions without single-child swaps, the same sampling without repeats per tree, but fixed
    probabilities instead of the GNN's scores:
        weighting "uniform"   every allowed action equally likely
        weighting "type"      GTM's random choice: each mutation type that has an allowed action equally likely, then
                              each of its actions equally likely (a swap's operators share their node's chance)
    So GNN against control = what the GNN's scores add; control against GTM's random choice = what the sampling
    machinery adds. No model is loaded and no log context is built (only the tree's structure is read)."""
    name = "control"

    def __init__(self, weighting: str = "type", cache_size: int = 4096):
        if weighting not in ("uniform", "type"):
            raise ValueError(f"weighting must be 'uniform' or 'type', not {weighting!r}")
        super().__init__(model_path="", tau=1.0, eps=0.0, scope="all", cache_size=cache_size)
        self.weighting = weighting
        self.name = f"control_{weighting}"

    def set_log(self, event_log):
        t = time.perf_counter()
        activities = sorted({e.activity for trace in event_log.traces for e in trace.events})
        self.index = {a: i for i, a in enumerate(activities)}
        self.cache.clear()
        self.used.clear()
        self.stats["setup_seconds"] += time.perf_counter() - t

    def _entries(self, items):
        from src.gnn.graph import structure_graph
        return [self._actions(structure_graph(value), weights=self._weights) for value, *_ in items]

    def _weights(self, g, nodes, slots):
        import numpy as np
        if self.weighting == "uniform":
            return np.ones(len(nodes))
        # type first (swap 0-3, removal 4, move 5, loop 6), then node, then a swap's operator
        types = np.where(slots < 4, 0, slots - 3)
        present = np.unique(types)
        w = np.zeros(len(nodes))
        for t in present:
            idx = np.flatnonzero(types == t)
            if t == 0:   # a swap: the node first, then its operators
                swap_nodes, per_node = np.unique(nodes[idx], return_counts=True)
                count = dict(zip(swap_nodes.tolist(), per_node.tolist()))
                w[idx] = [1.0 / len(present) / len(swap_nodes) / count[n] for n in nodes[idx].tolist()]
            else:
                w[idx] = 1.0 / len(present) / len(idx)
        return w
