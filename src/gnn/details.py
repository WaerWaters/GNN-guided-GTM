"""GNN v2b: the details of a move (leaf_addition) and of a removal (subtree_removal), chosen instead of random.

Today a move puts the leaf at the end of a random operator node, and a removal puts the removed activities back as a
new random binary subtree at the end of a random operator node. GNN v2b keeps GNN v1's choice of the action (which
node, which type) and lets a second model choose where the block goes and in which shape (GNN/headroom.py, in the
git history: the best
trees GTM gets stuck on can mostly be improved by a move or a removal with chosen details, rarely by today's).

A detail = (target, position, shape), over the tree's pre-order node indexes before the mutation:
    target    an operator node outside the moved or removed subtree
    position  where the block goes among the target's children once the source has left (0 = first)
    shape     what goes there (SHAPES): "subtree" = the source itself (the leaf of a move, the removed subtree of a
              removal: a subtree move); for a removal also "seq", "xor", "and" = one operator over the removed
              activities (two or more), or "leaf" = the single removed activity
Only positions that give different models (src/Mutator.canonical) are offered: every position of a sequence, one
of an XOR or a parallel (appended; their children are unordered), and a loop's do (position 0) and redo (appended;
the redo children are unordered). The source's own place with shape "subtree" is left out (the child would be the
tree). These are GNN/headroom.py's full moves and removals without the equivalent positions.

DETAIL_FEATURES of a candidate (the model also reads the GNN embeddings of the source, the target and the block's
neighbours there): the mutation (move or removal) and shape; the target's operator, whether it is the source's parent
or above it, its depth, its distance from the source's parent; the position; and how the block's activities S behave
in L_f's variants next to the target's other activities T (cover both ways, Jaccard, S strictly before T or after,
T repeats), next to the left and the right neighbour at that position (Jaccard, strictly before / after), and on
their own (S repeats, how often exactly one / all of S occur, S in the order of its leaves).

The kernels are compiled with Numba when it is there (src/gnn/fast.py's njit; without it they run as plain Python,
slowly). The same code makes the training data (GNN/dataset_details.py) and runs in GTM (src/gnn/chooser.py).
"""
import numpy as np

from src.gnn.fast import AVAILABLE, njit

SHAPES = ("subtree", "seq", "xor", "and", "leaf")
SEQ, XOR, AND, LOOP, ACTIVITY, TAU = 0, 1, 2, 3, 4, 5
DETAIL_FEATURES = [
    "removal", "shape_subtree", "shape_seq", "shape_xor", "shape_and", "shape_leaf",
    "target_seq", "target_xor", "target_and", "target_loop",
    "same_parent", "target_above", "target_depth", "distance",
    "position", "position_first", "position_last", "target_children",
    "t_jaccard", "s_given_t", "t_given_s", "s_before_t", "t_before_s", "t_empty", "t_repeats",
    "has_left", "left_jaccard", "left_before_s", "s_before_left",
    "has_right", "right_jaccard", "s_before_right", "right_before_s",
    "s_repeats", "s_one", "s_all", "s_order", "s_activities"]
N_DETAIL_FEATURES = len(DETAIL_FEATURES)
MOVE_SLOT, REMOVAL_SLOT = 5, 4   # src/gnn/graph.SLOTS


# ------------------------------------------------------------------------------------------------ the tree's shape
@njit(cache=True)
def _structure(kind, parent):
    """Subtree sizes, children counts, children in order (CSR: start, kids), each node's rank among its siblings,
    depths."""
    n = kind.shape[0]
    size = np.ones(n, np.int64)
    for i in range(n - 1, 0, -1):
        size[parent[i]] += size[i]
    n_children = np.zeros(n, np.int64)
    for i in range(1, n):
        n_children[parent[i]] += 1
    start = np.zeros(n + 1, np.int64)
    for i in range(n):
        start[i + 1] = start[i] + n_children[i]
    kids = np.empty(max(n - 1, 0), np.int64)
    fill = start[:n].copy()
    rank = np.zeros(n, np.int64)
    depth = np.zeros(n, np.int64)
    for i in range(1, n):        # pre-order: a parent's children come in increasing index order
        p = parent[i]
        rank[i] = fill[p] - start[p]
        kids[fill[p]] = i
        fill[p] += 1
        depth[i] = depth[p] + 1
    return size, n_children, start, kids, rank, depth


@njit(cache=True)
def _n_shapes(kind, lo, hi, removal):
    """The shapes of a source: a move only its leaf; a removal the subtree and, by its number of activities, one
    operator over them (two or more) or the single leaf (one)."""
    if not removal:
        return np.array([0], np.int64)
    n_acts = 0
    for i in range(lo, hi):
        if kind[i] == ACTIVITY:
            n_acts += 1
    if n_acts >= 2:
        return np.array([0, 1, 2, 3], np.int64)
    if n_acts == 1:
        return np.array([0, 4], np.int64)
    return np.array([0], np.int64)


@njit(cache=True)
def enumerate_details(kind, parent, source, removal):
    """Every detail of moving / removing `source` (see the module text): arrays target, position, shape."""
    size, n_children, start, kids, rank, depth = _structure(kind, parent)
    n = kind.shape[0]
    lo, hi = source, source + size[source]
    P = parent[source]
    here = rank[source]
    shapes = _n_shapes(kind, lo, hi, removal)
    cap = 0
    for t in range(n):
        if kind[t] < ACTIVITY:
            cap += (n_children[t] + 2) * shapes.shape[0]
    target = np.empty(cap, np.int64)
    position = np.empty(cap, np.int64)
    shape = np.empty(cap, np.int64)
    m = 0
    pos = np.empty(2, np.int64)
    for t in range(n):
        if kind[t] >= ACTIVITY or (lo <= t < hi):
            continue
        k = n_children[t] - (1 if t == P else 0)
        kt = kind[t]
        if kt == SEQ:
            n_pos = k + 1
        elif kt == LOOP:
            n_pos = 2 if k >= 1 else 1
            pos[0] = 0
            pos[1] = k
        else:
            n_pos = 1
            pos[0] = k
        for j in range(n_pos):
            p = j if kt == SEQ else pos[j]
            same = False
            if t == P:
                if kt == SEQ:
                    same = p == here
                elif kt == LOOP:
                    same = (here == 0 and p == 0) or (here >= 1 and p == k and k >= 1)
                else:
                    same = True
            for si in range(shapes.shape[0]):
                sh = shapes[si]
                if sh == 0 and same:
                    continue
                target[m] = t
                position[m] = p
                shape[m] = sh
                m += 1
    return target[:m].copy(), position[:m].copy(), shape[:m].copy()


# ------------------------------------------------------------------------------------------------ the features
@njit(cache=True)
def detail_features(kind, parent, act, first_t, last_t, rep_t, source, removal, target, position, shape):
    """DETAIL_FEATURES of the candidates (target, position, shape) of moving / removing `source`, and each one's left
    and right neighbour at its position (pre-order indexes, -1 for none; none at an XOR or a parallel, whose
    children are unordered). act: the local activity of each activity leaf (-1 otherwise); first_t, last_t, rep_t:
    the log context's [activities, variants] rows (src/gnn/graph._context_rows)."""
    n = kind.shape[0]
    V = first_t.shape[1]
    size, n_children, start, kids, rank, depth = _structure(kind, parent)
    lo, hi = source, source + size[source]
    P = parent[source]
    INF = np.inf

    # per node and variant: first / last position and repeats of its activities, without the source's subtree
    fx = np.full((n, V), INF)
    lx = np.full((n, V), -INF)
    rx = np.zeros((n, V), np.uint8)
    for i in range(n - 1, -1, -1):
        if lo <= i < hi:
            continue
        a = act[i]
        if a >= 0:
            for v in range(V):
                fx[i, v] = first_t[a, v]
                lx[i, v] = last_t[a, v]
                rx[i, v] = rep_t[a, v]
        p = parent[i]
        if p >= 0:
            for v in range(V):
                if fx[i, v] < fx[p, v]:
                    fx[p, v] = fx[i, v]
                if lx[i, v] > lx[p, v]:
                    lx[p, v] = lx[i, v]
                if rx[i, v] > rx[p, v]:
                    rx[p, v] = rx[i, v]

    # the block S (the source's activities): per variant, and on its own
    fS = np.full(V, INF)
    lS = np.full(V, -INF)
    rS = np.zeros(V, np.uint8)
    cS = np.zeros(V, np.int64)
    nS = 0
    for i in range(lo, hi):
        a = act[i]
        if a < 0:
            continue
        nS += 1
        for v in range(V):
            if first_t[a, v] < INF:
                cS[v] += 1
                if first_t[a, v] < fS[v]:
                    fS[v] = first_t[a, v]
                if last_t[a, v] > lS[v]:
                    lS[v] = last_t[a, v]
                if rep_t[a, v] > rS[v]:
                    rS[v] = rep_t[a, v]
    n_any = 0.0
    n_rep = 0.0
    n_one = 0.0
    n_all = 0.0
    for v in range(V):
        if cS[v] > 0:
            n_any += 1.0
            if rS[v] > 0:
                n_rep += 1.0
            if cS[v] == 1:
                n_one += 1.0
            if cS[v] == nS:
                n_all += 1.0
    s_rep = n_rep / max(n_any, 1.0)
    s_one = n_one / max(n_any, 1.0)
    s_all = n_all / max(n_any, 1.0)
    # S in the order of its leaves: consecutive activity leaves strictly one after the other
    order_sum = 0.0
    order_cnt = 0.0
    prev = -1
    for i in range(lo, hi):
        a = act[i]
        if a < 0:
            continue
        if prev >= 0:
            nb = 0.0
            st = 0.0
            for v in range(V):
                if first_t[prev, v] < INF and first_t[a, v] < INF:
                    nb += 1.0
                    if last_t[prev, v] < first_t[a, v]:
                        st += 1.0
            if nb > 0:
                order_sum += st / nb
                order_cnt += 1.0
        prev = a
    s_order = order_sum / order_cnt if order_cnt > 0 else 0.5

    # S against every node X (without S): Jaccard, cover both ways, strictly before / after, X empty, X repeats
    jac = np.zeros(n)
    s_given_x = np.zeros(n)
    x_given_s = np.zeros(n)
    s_before_x = np.full(n, 0.5)
    x_before_s = np.full(n, 0.5)
    x_empty = np.zeros(n)
    x_rep = np.zeros(n)
    for x in range(n):
        if lo <= x < hi:
            continue
        nb = 0.0
        ne = 0.0
        na = 0.0
        nx = 0.0
        sb = 0.0
        xb = 0.0
        xr = 0.0
        for v in range(V):
            ha = fS[v] < INF
            hx = fx[x, v] < INF
            if ha:
                na += 1.0
            if hx:
                nx += 1.0
                if rx[x, v] > 0:
                    xr += 1.0
            if ha and hx:
                nb += 1.0
                if lS[v] < fx[x, v]:
                    sb += 1.0
                if lx[x, v] < fS[v]:
                    xb += 1.0
            if ha or hx:
                ne += 1.0
        jac[x] = nb / max(ne, 1.0)
        s_given_x[x] = nb / max(nx, 1.0)
        x_given_s[x] = nb / max(na, 1.0)
        if nb > 0:
            s_before_x[x] = sb / nb
            x_before_s[x] = xb / nb
        x_empty[x] = 1.0 if nx == 0 else 0.0
        x_rep[x] = xr / max(nx, 1.0)

    # distance from the source's parent to every node, and whether a node is above the source
    dist = np.zeros(n)
    above = np.zeros(n)
    for t in range(n):
        if t <= source < t + size[t]:
            above[t] = 1.0
        a, b = t, P
        steps = 0
        while depth[a] > depth[b]:
            a = parent[a]
            steps += 1
        while depth[b] > depth[a]:
            b = parent[b]
            steps += 1
        while a != b:
            a = parent[a]
            b = parent[b]
            steps += 2
        dist[t] = steps

    C = target.shape[0]
    F = 38
    out = np.zeros((C, F), np.float32)
    left = np.full(C, -1, np.int64)
    right = np.full(C, -1, np.int64)
    for c in range(C):
        t = target[c]
        p = position[c]
        kt = kind[t]
        k = n_children[t] - (1 if t == P else 0)
        f = out[c]
        f[0] = 1.0 if removal else 0.0
        f[1 + shape[c]] = 1.0
        f[6 + kt] = 1.0
        f[10] = 1.0 if t == P else 0.0
        f[11] = above[t]
        f[12] = np.log1p(depth[t]) / 4
        f[13] = np.log1p(dist[t]) / 3
        if kt == SEQ:
            f[14] = p / max(k, 1)
            f[15] = 1.0 if p == 0 else 0.0
            f[16] = 1.0 if p == k else 0.0
        elif kt == LOOP:
            f[14] = 0.0 if p == 0 else 1.0
            f[15] = 1.0 if p == 0 else 0.0
            f[16] = 0.0 if p == 0 else 1.0
        f[17] = np.log1p(k) / 2
        f[18] = jac[t]
        f[19] = s_given_x[t]
        f[20] = x_given_s[t]
        f[21] = s_before_x[t]
        f[22] = x_before_s[t]
        f[23] = x_empty[t]
        f[24] = x_rep[t]
        if kt == SEQ or kt == LOOP:
            # the target's children without the source, and the neighbours at position p
            li = -1
            ri = -1
            j = 0
            for q in range(start[t], start[t + 1]):
                ch = kids[q]
                if ch == source:
                    continue
                if j == p - 1:
                    li = ch
                if j == p:
                    ri = ch
                j += 1
            left[c] = li
            right[c] = ri
            if li >= 0:
                f[25] = 1.0
                f[26] = jac[li]
                f[27] = x_before_s[li]
                f[28] = s_before_x[li]
            if ri >= 0:
                f[29] = 1.0
                f[30] = jac[ri]
                f[31] = s_before_x[ri]
                f[32] = x_before_s[ri]
        f[33] = s_rep
        f[34] = s_one
        f[35] = s_all
        f[36] = s_order
        f[37] = np.log1p(nS) / 3
    return out, left, right


# ------------------------------------------------------------------------------------------------ in Python
def candidates(graph, source: int, removal: bool):
    """(target, position, shape) arrays of a tree's graph (src/gnn/graph.TreeGraph) for moving / removing source."""
    return enumerate_details(graph.kind, graph.parent, int(source), bool(removal))


def features(graph, ctx, source: int, removal: bool, target, position, shape):
    """(DETAIL_FEATURES [C, F] float32, left [C], right [C]) of the candidates; ctx: the run's LogContext."""
    from src.gnn.graph import _context_rows
    first_t, last_t, rep_t = _context_rows(ctx)
    return detail_features(graph.kind, graph.parent, graph.activity, first_t, last_t, rep_t, int(source),
                           bool(removal), np.asarray(target, np.int64), np.asarray(position, np.int64),
                           np.asarray(shape, np.int64))


_WARM = [False]


def warm_up():
    """Compile the kernels (or load them from Numba's disk cache) before a run's clock starts."""
    if not AVAILABLE or _WARM[0]:
        return
    kind = np.array([0, 1, 4, 4, 4], np.int64)
    parent = np.array([-1, 0, 1, 1, 0], np.int64)
    act = np.array([-1, -1, 0, 1, 2], np.int64)
    rows = np.zeros((3, 2))
    t, p, s = enumerate_details(kind, parent, 1, True)
    detail_features(kind, parent, act, rows, rows, np.zeros((3, 2), np.uint8), 1, True, t, p, s)
    _WARM[0] = True
