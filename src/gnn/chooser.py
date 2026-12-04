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

GNN v2b (detail_model): for a move or a removal the chooser also picks the details (src/gnn/details.py: where the
block goes, at which position, in which shape) instead of leaving them random: a second model (infer.DetailModel)
scores every candidate of the chosen source and one is drawn from p(c) = (1 - detail_eps) softmax(s(c) / detail_tau)
+ detail_eps / |C|; detail_model "uniform" draws every candidate equally likely (the control: the larger choice of
details without the model). The choices then come as (kind, node, operator, detail), detail = (target, position,
shape) or None (today's random details). detail_share > 0 makes that share of the draws a move or a removal (drawn
from the GNN's distribution over the tree's moves and removals; when the tree has one not yet drawn): GNN v1 learned
from today's random details, so it rarely picks the two mutations whose details v2b chooses.
"""
import random
import time
from collections import OrderedDict
from typing import List, Optional, Sequence, Tuple

import numpy as np

from src.ProcessTree import ProcessTree, Operator
from src.gnn import fast
from src.gnn.actions import MUTATION_TYPES, candidates

# the compiled allowed actions (src/gnn/fast.py) when Numba is there; False: graph.allowed_from_graph (the reference)
USE_FAST = fast.AVAILABLE

SWAP_OPERATORS = [Operator.SEQUENCE, Operator.XOR, Operator.PARALLEL, Operator.LOOP]
DETAIL_KINDS = ("subtree_removal", "leaf_addition")   # the mutations whose details GNN v2b chooses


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

    def __init__(self, model_path: str, tau: float = 0.1, eps: float = 0.1, scope: str = "all",
                 cache_size: int = 4096, detail_model: Optional[str] = None, detail_tau: float = 0.1,
                 detail_eps: float = 0.1, detail_share: float = 0.0):
        if scope not in ("all", "best_parent"):
            raise ValueError(f"scope must be 'all' or 'best_parent', not {scope!r}")
        if not tau > 0 or not 0 <= eps <= 1:
            raise ValueError(f"tau must be above 0 and eps between 0 and 1 (tau {tau}, eps {eps})")
        if detail_model is not None and (not detail_tau > 0 or not 0 <= detail_eps <= 1):
            raise ValueError(f"detail_tau must be above 0 and detail_eps between 0 and 1 ({detail_tau}, "
                             f"{detail_eps})")
        self.model_path = model_path
        self.tau = float(tau)
        self.eps = float(eps)
        self.scope = scope
        # GNN v2b: None = today's random details; "uniform" = every detail equally likely; else a DetailModel's path
        self.detail_path = detail_model or None
        self.detail_tau = float(detail_tau)
        self.detail_eps = float(detail_eps)
        self.detail_share = float(detail_share)
        if not 0 <= self.detail_share <= 1:
            raise ValueError(f"detail_share must be between 0 and 1, not {detail_share}")
        self.detail = None
        self.detail_cache: "OrderedDict[str, tuple]" = OrderedDict()
        if USE_FAST:
            fast.warm_up()   # compile the kernels now, not inside the run's clock
        if self.detail_path is not None:
            from src.gnn import details
            details.warm_up()
        self.cache_size = cache_size
        self.model = None
        self.ctx = None
        self.index = None
        self.cache: "OrderedDict[str, tuple]" = OrderedDict()
        self.used = {}   # tree key -> indexes of the actions already drawn for it (until all were drawn)
        self.random = RandomChooser()
        self.stats = {"calls": 0, "trees": 0, "scored": 0, "cache_hits": 0, "fallbacks": 0, "random_scope": 0,
                      "repeats_avoided": 0, "details": 0, "detail_candidates": 0, "detail_none": 0,
                      "detail_seconds": 0.0,
                      "seconds": 0.0, "setup_seconds": 0.0, "kinds": {k: 0 for k in MUTATION_TYPES}}

    def set_log(self, event_log):
        """The run's filtered log (L_f): loads the model and builds the log's context (counted in the run's time)."""
        from src.gnn.infer import GNNModel
        from src.gnn.log_context import LogContext
        t = time.perf_counter()
        if self.model is None:
            self.model = GNNModel.load(self.model_path)
        if self.detail is None and self.detail_path not in (None, "uniform"):
            from src.gnn.infer import DetailModel
            self.detail = DetailModel.load(self.detail_path)
        activities = sorted({e.activity for trace in event_log.traces for e in trace.events})
        self.index = {a: i for i, a in enumerate(activities)}
        self.ctx = LogContext.from_eventlog(event_log, self.index)
        self.cache.clear()
        self.detail_cache.clear()
        self.used.clear()
        self.stats["setup_seconds"] += time.perf_counter() - t

    def new_generation(self):
        """Called when a new population is started (the drawn actions are kept for the whole run)."""
        self.stats["generations"] = self.stats.get("generations", 0) + 1

    # ------------------------------------------------------------------ one tree (the unbatched path)
    def choose(self, tree: ProcessTree) -> Tuple:
        kind, node, op, *detail = self.choose_batch([tree], [None], [False])[0]
        return (kind, tree.get_all_nodes()[node], op, *detail)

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
        values, score_keys = [None] * len(trees), [None] * len(trees)   # for the details (GNN v2b)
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
            values[i], score_keys[i] = value, key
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
                            values[i] = None
        for kind, *_ in out:
            self.stats["kinds"][kind] += 1
        if self.detail_path is not None:
            out = self._add_details(out, values, score_keys, objectives, crossover)
        self.stats["seconds"] += time.perf_counter() - t0
        return out

    # ------------------------------------------------------------------ GNN v2b: the details of moves and removals
    def _add_details(self, out, values, keys, objectives, crossover):
        """The choices with their details: (kind, node, operator, detail) for every tree; detail = (target,
        position, shape) for a move or a removal of a scored tree, else None (today's random details)."""
        from src.gnn import details
        t0 = time.perf_counter()
        result = [(*o, None) for o in out]
        todo = [i for i, o in enumerate(out) if o[0] in DETAIL_KINDS and values[i] is not None]
        if not todo:
            return result
        if self.detail is not None:
            self._embed([i for i in todo], values, keys, objectives, crossover)
        for i in todo:
            kind, node, op = out[i]
            removal = kind == "subtree_removal"
            if self.detail is None:                               # "uniform": the control
                from src.gnn.graph import structure_graph
                g = structure_graph(values[i])
                target, position, shape = details.candidates(g, node, removal)
                p = None
            else:
                g, ht, v = self.detail_cache[keys[i]]
                target, position, shape = details.candidates(g, node, removal)
                if len(target):
                    feats, left, right = details.features(g, self.ctx, node, removal, target, position, shape)
                    scores = self.detail.score_candidates(ht, v, node, target, left, right, feats)
                    s = np.asarray(scores, dtype=np.float64)
                    w = np.exp((s - s.max()) / self.detail_tau)
                    p = (1 - self.detail_eps) * w / w.sum() + self.detail_eps / len(s)
            n = len(target)
            if not n:
                self.stats["detail_none"] += 1
                continue
            if p is None:
                pick = min(int(random.random() * n), n - 1)
            else:
                cum = np.cumsum(p)
                pick = min(int(np.searchsorted(cum, random.random() * cum[-1], side="right")), n - 1)
            self.stats["details"] += 1
            self.stats["detail_candidates"] += n
            result[i] = (kind, node, op, (int(target[pick]), int(position[pick]), int(shape[pick])))
        self.stats["detail_seconds"] += time.perf_counter() - t0
        return result

    def _embed(self, todo, values, keys, objectives, crossover):
        """The detail model's encoder on the trees not in its cache (one batch); keeps (graph, ht, v) per tree."""
        from src.gnn.graph import build_graph
        new = {}
        for i in todo:
            k = keys[i]
            if k in self.detail_cache:
                self.detail_cache.move_to_end(k)
            elif k not in new:
                new[k] = build_graph(values[i], self.ctx, objectives[i], crossover[i])
        if not new:
            return
        graphs = list(new.values())
        ht, v = self.detail.encode(graphs)
        off = 0
        for j, (k, g) in enumerate(new.items()):
            self.detail_cache[k] = (g, ht[off:off + g.n], v[j])
            off += g.n
            if len(self.detail_cache) > 512:
                self.detail_cache.popitem(last=False)

    def _entries(self, items):
        """(allowed action nodes, slots, scores) of new trees, items = [(value, objective, crossover, ...)]: one
        batched forward pass of the GNN."""
        from src.gnn.graph import build_graph
        graphs = [build_graph(value, self.ctx, obj, cx) for value, obj, cx, *_ in items]
        logits = self.model.score(graphs, self.ctx)
        return [self._with_probabilities(self._actions(g, z)) for g, z in zip(graphs, logits)]

    @staticmethod
    def _actions(g, z=None, weights=None):
        """A tree's allowed actions without the swaps of single-child nodes (SEQ(a) = XOR(a) = AND(a): the child
        would equal the tree), with their scores: the GNN's logits z, or log(weights)."""
        from src.gnn.graph import allowed_from_graph
        if USE_FAST:
            nodes, slots = fast.allowed_actions(g.kind, g.parent, g.non_tau, g.n_children)
            if not len(nodes):   # nothing but single-child swaps: keep those, as below
                nodes, slots = allowed_from_graph(g)
        else:
            nodes, slots = allowed_from_graph(g)
            keep = ~((slots < 4) & (g.n_children[nodes] == 1))
            if keep.any():
                nodes, slots = nodes[keep], slots[keep]
        if not len(nodes):
            return None
        scores = z[nodes, slots] if z is not None else np.log(weights(g, nodes, slots))
        return nodes, slots, scores

    def _probabilities(self, scores) -> np.ndarray:
        """p(a) = (1 - eps) softmax(s / tau) + eps / |A| over a tree's allowed actions (summed in order, as the
        draw's running sum)."""
        s = np.asarray(scores, dtype=np.float64)
        w = np.exp((s - s.max()) / self.tau)
        return (1 - self.eps) * w / np.cumsum(w)[-1] + self.eps / len(s)

    def _with_probabilities(self, entry):
        """A scored tree's entry with its action probabilities, computed once (the entry is kept in the cache)."""
        return None if entry is None else (*entry[:3], self._probabilities(entry[2]))

    def _sample(self, entry, key=None):
        """An action drawn from p(a) = (1 - eps) softmax(s / tau) + eps / |A| (GTM's random generator: one draw),
        over the actions not yet drawn for this tree (entry: nodes, slots, scores and, once computed, p)."""
        from src.gnn.graph import SLOTS
        if entry is None:
            raise ValueError("no allowed action")
        nodes, slots, scores = entry[:3]
        p = entry[3] if len(entry) > 3 else self._probabilities(scores)
        n = len(nodes)
        used = self.used.setdefault(key, set()) if key is not None else set()
        if len(used) >= n:
            used.clear()
        if used:
            self.stats["repeats_avoided"] += 1
            p = p.copy()
            drawn = np.fromiter(used, dtype=np.int64, count=len(used))
            p[drawn] = 0.0
            if not p.sum() > 0:
                # eps 0 and a low tau: the remaining actions' weights underflowed to 0 next to the drawn top action.
                # The same distribution (softmax over the remaining actions), computed from their own top score.
                rest = np.ones(n, dtype=bool)
                rest[drawn] = False
                s = np.asarray(scores, dtype=np.float64)
                p[rest] = np.exp((s[rest] - s[rest].max()) / self.tau)
        if self.detail_share and random.random() < self.detail_share:
            # GNN v2b: this draw is a move or a removal (from the same distribution, restricted to them)
            moves = (slots == 4) | (slots == 5)
            if (p[moves] > 0).any():
                p = np.where(moves, p, 0.0)
        cum = np.cumsum(p)
        r = random.random() * cum[-1]
        pick = int(np.searchsorted(cum, r, side="right"))   # the first action whose running sum passes r
        if pick >= n or p[pick] <= 0:                        # r rounded up to the total: the last possible action
            pick = int(np.flatnonzero(p > 0)[-1])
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
        return [self._with_probabilities(self._actions(structure_graph(value), weights=self._weights))
                for value, *_ in items]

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
