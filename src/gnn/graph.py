"""The GNN's input graph for one process tree: the tree's nodes (pre-order, as tree.get_all_nodes() and as
src/gnn/serialize.py writes them, so node i here is node i of an Action) with their features, tied to the activity
nodes of the log (src/gnn/log_context.py) through their activity leaves. NumPy only (it runs inside GTM).

Tree node features (TREE_FEATURES):
    kind (sequence, XOR, parallel, loop, activity, tau), depth, number of children and of non-tau children, position
    among siblings (relative, first, last), subtree size, share of L_f's activities below it, root, share of tau
    children; and how the node's children behave in L_f (for operator nodes, else 0):
        cover          share of variants with any activity below the node
        cooccur        children together (Jaccard over variants, mean over neighbouring children)
        before         the first activity of a child before the first of the next child (of the variants with both)
        strictly       a child completely done before the next one starts (last before first)
        one_child      variants (with the node's activities) that have exactly one child's activities
        all_children   variants that have every child's activities
        repeats        variants where an activity below the node occurs more than once
    These are what the operators mean: a sequence fits `strictly`, an XOR fits `one_child`, a parallel fits
    `all_children` with `before` near one half, a loop fits `repeats`.
Global features (GLOBAL_FEATURES): the log's (LOG_FEATURES), the tree's objective (or its parent's, for a crossover
child that is not evaluated yet) / 100, whether the tree is a crossover child, the tree's size.

Actions are scored per node in N_SLOTS slots: an operator node has a swap to each operator and a removal, an activity
leaf a move and a loop (SLOTS). Which slots are allowed comes from src/gnn/actions.allowed_actions.
"""
from dataclasses import dataclass
from typing import List, Optional, Tuple

import numpy as np

from src.gnn import fast
from src.gnn.log_context import LOG_FEATURES, LogContext

# the compiled tree features (src/gnn/fast.py) when Numba is there; False: the NumPy code below (the reference)
USE_FAST = fast.AVAILABLE

KINDS = ["SEQ", "XOR", "AND", "O", "activity", "tau"]
KIND_INDEX = {"SEQ": 0, "XOR": 1, "AND": 2, "O": 3, "OR": 2, "<>": 2}  # OR and <> do not occur in GTM's trees
ACTIVITY, TAU = 4, 5
TREE_FEATURES = ["seq", "xor", "and", "loop", "activity", "tau", "depth", "children", "non_tau_children",
                 "position", "first", "last", "size", "activity_share", "root", "tau_share",
                 "cover", "cooccur", "before", "strictly", "one_child", "all_children", "repeats"]
GLOBAL_FEATURES = list(LOG_FEATURES) + ["objective", "crossover", "tree_size"]
SLOTS = [("operator_swap", "SEQ"), ("operator_swap", "XOR"), ("operator_swap", "AND"), ("operator_swap", "O"),
         ("subtree_removal", None), ("leaf_addition", None), ("loop_addition", None)]
SLOT_INDEX = {s: i for i, s in enumerate(SLOTS)}
N_SLOTS = len(SLOTS)


def slot_of(kind: str, operator: Optional[str]) -> int:
    """The slot of an action (operator: the code of a swap's new operator, else None)."""
    return SLOT_INDEX[(kind, operator if kind == "operator_swap" else None)]


@dataclass
class TreeGraph:
    x: np.ndarray            # [n, len(TREE_FEATURES)] float32
    parent: np.ndarray       # [n] int64, -1 for the root
    next_sibling: np.ndarray  # [n] int64, -1 if none
    activity: np.ndarray     # [n] int64, the local activity index of an activity leaf, else -1
    kind: np.ndarray         # [n] int64, index into KINDS
    glob: np.ndarray         # [len(GLOBAL_FEATURES)] float32
    non_tau: Optional[np.ndarray] = None   # [n] int64, children that are not tau
    n_children: Optional[np.ndarray] = None  # [n] int64

    @property
    def n(self) -> int:
        return len(self.kind)


def _flatten(value) -> Tuple[List[int], List[int], List[int], List[int]]:
    """Pre-order kinds, parents, activity ids and depths of a serialized tree (iterative: trees can be deep)."""
    kinds, parents, acts, depths = [], [], [], []
    stack = [(value, -1, 0)]
    pop, push = stack.pop, stack.append
    while stack:
        v, p, dep = pop()
        i = len(kinds)
        parents.append(p)
        depths.append(dep)
        if v is None:
            kinds.append(TAU)
            acts.append(-1)
        elif v.__class__ is int:
            kinds.append(ACTIVITY)
            acts.append(v)
        else:
            kinds.append(KIND_INDEX[v[0]])
            acts.append(-1)
            for child in reversed(v[1:]):
                push((child, i, dep + 1))
    return kinds, parents, acts, depths


def _range_reduce(ufunc, rows: np.ndarray, lo: np.ndarray, hi: np.ndarray, empty) -> np.ndarray:
    """ufunc over rows[lo[i]:hi[i]] for every i (rows: [L, V]; empty ranges give `empty`) -> [len(lo), V]."""
    padded = np.concatenate([rows, np.full((1, rows.shape[1]), empty, dtype=rows.dtype)])
    idx = np.empty(2 * len(lo), dtype=np.int64)
    idx[0::2] = lo
    idx[1::2] = hi
    out = ufunc.reduceat(padded, idx, axis=0)[0::2]
    out[lo >= hi] = empty
    return out


def _context_rows(ctx: LogContext):
    """The log context's per-activity rows over the variants (first and last position, repeats), contiguous, for
    fast.tree_features; made once per context."""
    rows = getattr(ctx, "_fast_rows", None)
    if rows is None:
        rows = (np.ascontiguousarray(ctx.first.T, dtype=np.float64), np.ascontiguousarray(ctx.last.T, dtype=np.float64),
                np.ascontiguousarray((ctx.counts.T >= 2).astype(np.uint8)))
        ctx._fast_rows = rows
    return rows


def _global_features(ctx: LogContext, objective: Optional[float], crossover: bool, n: int) -> np.ndarray:
    return np.concatenate([ctx.log_features,
                           np.array([(objective or 0.0) / 100, float(bool(crossover)), np.log1p(n) / 6],
                                    dtype=np.float32)]).astype(np.float32)


def build_graph(value, ctx: LogContext, objective: Optional[float], crossover: bool) -> TreeGraph:
    """The input graph of one tree. value: the tree as src/gnn/serialize.py writes it, with activity ids as in ctx;
    objective: the tree's objective on L_f, or for a crossover child its best parent's (None if unknown)."""
    kinds_l, parents_l, acts_l, depth_l = _flatten(value)
    n = len(kinds_l)
    local = ctx.local
    kind = np.asarray(kinds_l, dtype=np.int64)
    parent = np.asarray(parents_l, dtype=np.int64)
    act = np.asarray([local.get(a, -1) if a >= 0 else -1 for a in acts_l], dtype=np.int64)
    A = ctx.n_activities
    if USE_FAST:
        first_t, last_t, rep_t = _context_rows(ctx)
        x, next_sibling, non_tau, n_children = fast.tree_features(
            kind, parent, act, np.asarray(depth_l, dtype=np.float64), first_t, last_t, rep_t, A)
        return TreeGraph(x=x, parent=parent, next_sibling=next_sibling, activity=act, kind=kind,
                         glob=_global_features(ctx, objective, crossover, n), non_tau=non_tau, n_children=n_children)

    # subtree sizes: pre-order makes a subtree the range [i, i + size)
    size_l = [1] * n
    for i in range(n - 1, 0, -1):
        size_l[parents_l[i]] += size_l[i]
    depth = np.asarray(depth_l, dtype=np.float64)
    size = np.asarray(size_l, dtype=np.int64)
    is_tau = kind == TAU
    # children grouped by parent, in order (pre-order indexes grow along a parent's children)
    cs = np.arange(1, n)
    ps = parent[1:]
    n_children = np.bincount(ps, minlength=n).astype(np.int64)
    non_tau = np.bincount(ps[~is_tau[1:]], minlength=n).astype(np.int64)
    tau_kids = n_children - non_tau
    order = np.argsort(ps, kind="stable")
    cs, ps = cs[order], ps[order]
    position = np.zeros(n)
    first_child = np.zeros(n)
    last_child = np.zeros(n)
    next_sibling = np.full(n, -1, dtype=np.int64)
    if len(cs):
        new_group = np.r_[True, ps[1:] != ps[:-1]]
        rank = np.arange(len(cs)) - np.flatnonzero(new_group)[np.cumsum(new_group) - 1]
        k = n_children[ps]
        position[cs] = np.where(k > 1, rank / np.maximum(k - 1, 1), 0.0)
        first_child[cs] = rank == 0
        last_child[cs] = rank == k - 1
        same = ps[1:] == ps[:-1]
        next_sibling[cs[:-1][same]] = cs[1:][same]
        # neighbouring non-tau children of operator nodes
        keep = ~is_tau[cs] & (kind[ps] < ACTIVITY)
        ct, pt = cs[keep], ps[keep]
        pair = pt[1:] == pt[:-1]
        pa, pb, owner = ct[:-1][pair], ct[1:][pair], pt[1:][pair]
    else:
        pa = pb = owner = np.zeros(0, dtype=np.int64)

    # the activity leaves below each node: a range of the leaves in pre-order
    leaf_rows = np.flatnonzero(act >= 0)
    cum = np.concatenate([[0], np.cumsum(act >= 0)])
    lo = cum[np.arange(n)]
    hi = cum[np.arange(n) + size]
    activities_below = (hi - lo).astype(np.float64)

    # how the activities below each node occur in the variants (rows: nodes, columns: variants)
    V = ctx.n_variants
    if V and len(leaf_rows):
        cols = act[leaf_rows]
        first = _range_reduce(np.minimum, ctx.first.T[cols], lo, hi, np.inf)
        last = _range_reduce(np.maximum, ctx.last.T[cols], lo, hi, -np.inf)
        rep = _range_reduce(np.maximum, (ctx.counts.T[cols] >= 2).astype(np.uint8), lo, hi, 0) > 0
    else:
        first = np.full((n, V), np.inf)
        last = np.full((n, V), -np.inf)
        rep = np.zeros((n, V), dtype=bool)
    has = first < np.inf
    n_has = has.sum(1).astype(np.float64)
    cover = n_has / max(V, 1)
    repeats = (rep & has).sum(1) / np.maximum(n_has, 1)

    # non-tau children present per variant
    is_op = kind < ACTIVITY
    present = np.zeros((n, V))
    cr = np.flatnonzero(~is_tau)
    cr = cr[cr > 0]
    if len(cr) and V:
        order = np.argsort(parent[cr], kind="stable")
        crs = cr[order]
        ps = parent[crs]
        starts = np.flatnonzero(np.r_[True, ps[1:] != ps[:-1]])
        present[ps[starts]] = np.add.reduceat(has[crs].astype(np.float64), starts, axis=0)
    nt_col = non_tau[:, None]
    one_child = ((present == 1) & has).sum(1) / np.maximum(n_has, 1)
    all_children = ((present == nt_col) & has & (nt_col >= 1)).sum(1) / np.maximum(n_has, 1)

    cooccur = np.zeros(n)
    before = np.full(n, 0.5)
    strictly = np.full(n, 0.5)
    if len(pa) and V:
        pa_, pb_, ow = pa, pb, owner
        both = has[pa_] & has[pb_]
        n_both = both.sum(1).astype(np.float64)
        either = (has[pa_] | has[pb_]).sum(1).astype(np.float64)
        jac = n_both / np.maximum(either, 1)
        safe = np.maximum(n_both, 1)
        bef = np.where(n_both > 0, ((first[pa_] < first[pb_]) & both).sum(1) / safe, 0.5)
        stri = np.where(n_both > 0, ((last[pa_] < first[pb_]) & both).sum(1) / safe, 0.5)
        cnt = np.bincount(ow, minlength=n).astype(np.float64)
        s_j = np.bincount(ow, weights=jac, minlength=n)
        s_b = np.bincount(ow, weights=bef, minlength=n)
        s_s = np.bincount(ow, weights=stri, minlength=n)
        has_pairs = cnt > 0
        cooccur[has_pairs] = s_j[has_pairs] / cnt[has_pairs]
        before[has_pairs] = s_b[has_pairs] / cnt[has_pairs]
        strictly[has_pairs] = s_s[has_pairs] / cnt[has_pairs]

    op = is_op.astype(np.float64)
    x = np.zeros((n, len(TREE_FEATURES)), dtype=np.float32)
    x[np.arange(n), kind] = 1.0
    x[:, 6] = np.log1p(depth) / 4
    x[:, 7] = np.log1p(n_children) / 2
    x[:, 8] = np.log1p(non_tau) / 2
    x[:, 9] = position
    x[:, 10] = first_child
    x[:, 11] = last_child
    x[:, 12] = np.log1p(size) / 6
    x[:, 13] = activities_below / max(A, 1)
    x[0, 14] = 1.0
    x[:, 15] = tau_kids / np.maximum(n_children, 1)
    x[:, 16] = cover
    x[:, 17] = cooccur * op
    x[:, 18] = before * op
    x[:, 19] = strictly * op
    x[:, 20] = one_child * op
    x[:, 21] = all_children * op
    x[:, 22] = repeats

    return TreeGraph(x=x, parent=parent, next_sibling=next_sibling, activity=act, kind=kind,
                     glob=_global_features(ctx, objective, crossover, n), non_tau=non_tau, n_children=n_children)


def structure_graph(value) -> TreeGraph:
    """Only a tree's structure (kind, parent, children counts): enough for allowed_from_graph, without the features
    (for choosers that do not use the GNN)."""
    kinds_l, parents_l, _, _ = _flatten(value)
    n = len(kinds_l)
    kind = np.asarray(kinds_l, dtype=np.int64)
    parent = np.asarray(parents_l, dtype=np.int64)
    ps = parent[1:]
    n_children = np.bincount(ps, minlength=n).astype(np.int64)
    non_tau = np.bincount(ps[kind[1:] != TAU], minlength=n).astype(np.int64)
    empty = np.zeros(0, dtype=np.float32)
    return TreeGraph(x=empty, parent=parent, next_sibling=empty, activity=empty, kind=kind, glob=empty,
                     non_tau=non_tau, n_children=n_children)


# swap targets by [current operator (SEQ, XOR, AND, LOOP)][non-tau children: 0, 1, 2 or more] (src/gnn/actions.py)
_SWAP = np.zeros((4, 3, 4), dtype=bool)
for _cur in range(4):
    _SWAP[_cur, 2] = [True, True, True, _cur != 3]
    _SWAP[_cur, 1] = [True, True, False, False] if _cur == 3 else ([False, True, False, False] if _cur == 0
                                                                   else [True, False, False, False])
    _SWAP[_cur, :, _cur] = False


def allowed_from_graph(g: TreeGraph) -> Tuple[np.ndarray, np.ndarray]:
    """The allowed actions of a (valid) tree as (node indexes, slots), from its graph: the same set as
    src/gnn/actions.allowed_actions, without walking the tree (a removal or a move is allowed when the parent stays
    valid: a sequence or XOR keeps a non-tau child, a parallel or loop keeps a non-tau child and two children)."""
    kind, parent, non_tau, n_children = g.kind, g.parent, g.non_tau, g.n_children
    tau = n_children - non_tau
    nodes, slots = [], []
    ops = np.flatnonzero(kind < 4)
    if len(ops):
        mask = _SWAP[kind[ops], np.minimum(non_tau[ops], 2)]          # [ops, 4]
        r, c = np.nonzero(mask)
        nodes.append(ops[r])
        slots.append(c)
    # removal (non-root operator nodes) and move (activity leaves): the parent must stay valid without the node
    p = np.where(parent >= 0, parent, 0)
    nt_after = non_tau[p] - 1
    pk = kind[p]
    stays = np.where(pk <= 1, nt_after >= 1, (nt_after >= 1) & (nt_after + tau[p] >= 2)) & (parent >= 0)
    rem = np.flatnonzero((kind < 4) & stays)
    nodes.append(rem)
    slots.append(np.full(len(rem), SLOT_INDEX[("subtree_removal", None)]))
    leaves = np.flatnonzero(kind == ACTIVITY)
    mv = leaves[stays[leaves]]
    nodes.append(mv)
    slots.append(np.full(len(mv), SLOT_INDEX[("leaf_addition", None)]))
    nodes.append(leaves)
    slots.append(np.full(len(leaves), SLOT_INDEX[("loop_addition", None)]))
    return np.concatenate(nodes).astype(np.int64), np.concatenate(slots).astype(np.int64)


def allowed_slots(tree) -> Tuple[np.ndarray, np.ndarray, list]:
    """The allowed actions of a ProcessTree as (node indexes, slots, actions), for the GNN chooser."""
    from src.gnn.actions import allowed_actions
    acts = allowed_actions(tree)
    nodes = np.fromiter((a.node for a in acts), dtype=np.int64, count=len(acts))
    slots = np.fromiter((slot_of(a.kind, a.operator.value if a.operator is not None else None) for a in acts),
                        dtype=np.int64, count=len(acts))
    return nodes, slots, acts
