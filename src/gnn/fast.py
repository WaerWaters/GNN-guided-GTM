"""Compiled versions (Numba) of the GNN chooser's hot path: the tree features of the input graph, the allowed actions
and the forward pass of a tree-only model (its encoder alone, encode_tree, also serves GNN v2b's detail model). The trees are small (tens to a few hundred nodes) and the model is small
(hidden size 48), so the NumPy versions in graph.py and infer.py spend most of their time in the fixed cost of many
small array operations; here each is one compiled loop, and the matrix products go to BLAS.

The kernels compute the same numbers as the NumPy code (tests/test_gnn.py compares them: the same features and allowed
actions, scores within float32 rounding); the NumPy code stays the reference and runs when Numba is not installed or
GTM_GNN_NUMBA=0 is set. warm_up() compiles the kernels (about 4 s the first time on a machine, then about 0.2 s from
the disk cache, cache=True); the GNN chooser calls it when it is made, before a run's clock starts.
"""
import os

import numpy as np

try:
    if os.environ.get("GTM_GNN_NUMBA", "1").strip() in ("0", "false", "no"):
        raise ImportError("disabled with GTM_GNN_NUMBA=0")
    from numba import njit
    AVAILABLE = True
except ImportError:   # NumPy fallback (graph.py, infer.py)
    AVAILABLE = False

    def njit(*args, **kwargs):
        if len(args) == 1 and callable(args[0]):
            return args[0]
        return lambda f: f

ACTIVITY, TAU = 4, 5
N_TREE_FEATURES = 23


# ------------------------------------------------------------------------------------------------ the input graph
@njit(cache=True)
def tree_features(kind, parent, act, depth, first_t, last_t, rep_t, n_activities):
    """graph.build_graph's tree features of one tree (pre-order arrays; act = local activity index or -1; first_t,
    last_t, rep_t = [activities, variants] rows of the log context). Returns x [n, 23] float32, next_sibling,
    non_tau, n_children."""
    n = kind.shape[0]
    V = first_t.shape[1]
    size = np.ones(n, np.int64)
    for i in range(n - 1, 0, -1):
        size[parent[i]] += size[i]
    n_children = np.zeros(n, np.int64)
    non_tau = np.zeros(n, np.int64)
    for i in range(1, n):
        n_children[parent[i]] += 1
        if kind[i] != TAU:
            non_tau[parent[i]] += 1

    x = np.zeros((n, N_TREE_FEATURES), np.float32)
    next_sibling = np.full(n, -1, np.int64)
    rank = np.zeros(n, np.int64)
    last_seen = np.full(n, -1, np.int64)
    for i in range(1, n):
        p = parent[i]
        r = rank[p]
        k = n_children[p]
        if k > 1:
            x[i, 9] = r / max(k - 1, 1)
        x[i, 10] = 1.0 if r == 0 else 0.0
        x[i, 11] = 1.0 if r == k - 1 else 0.0
        if last_seen[p] >= 0:
            next_sibling[last_seen[p]] = i
        last_seen[p] = i
        rank[p] = r + 1

    # per node and variant: first and last position of the activities below it, and whether one repeats
    first = np.full((n, V), np.inf)
    last = np.full((n, V), -np.inf)
    rep = np.zeros((n, V), np.uint8)
    below = np.zeros(n)
    for i in range(n - 1, -1, -1):
        a = act[i]
        if a >= 0:
            below[i] += 1.0
            for v in range(V):
                first[i, v] = first_t[a, v]
                last[i, v] = last_t[a, v]
                rep[i, v] = rep_t[a, v]
        p = parent[i]
        if p >= 0:
            below[p] += below[i]
            for v in range(V):
                if first[i, v] < first[p, v]:
                    first[p, v] = first[i, v]
                if last[i, v] > last[p, v]:
                    last[p, v] = last[i, v]
                if rep[i, v] > rep[p, v]:
                    rep[p, v] = rep[i, v]

    # non-tau children with activities in each variant
    present = np.zeros((n, V), np.int64)
    for i in range(1, n):
        if kind[i] != TAU:
            p = parent[i]
            for v in range(V):
                if first[i, v] < np.inf:
                    present[p, v] += 1

    # neighbouring non-tau children of operator nodes
    cnt = np.zeros(n)
    s_j = np.zeros(n)
    s_b = np.zeros(n)
    s_s = np.zeros(n)
    prev_nt = np.full(n, -1, np.int64)
    for i in range(1, n):
        p = parent[i]
        if kind[i] == TAU or kind[p] >= ACTIVITY:
            continue
        a = prev_nt[p]
        prev_nt[p] = i
        if a < 0:
            continue
        n_both = 0.0
        either = 0.0
        bef = 0.0
        stri = 0.0
        for v in range(V):
            ha = first[a, v] < np.inf
            hb = first[i, v] < np.inf
            if ha and hb:
                n_both += 1.0
                if first[a, v] < first[i, v]:
                    bef += 1.0
                if last[a, v] < first[i, v]:
                    stri += 1.0
            if ha or hb:
                either += 1.0
        cnt[p] += 1.0
        s_j[p] += n_both / max(either, 1.0)
        if n_both > 0:
            s_b[p] += bef / n_both
            s_s[p] += stri / n_both
        else:
            s_b[p] += 0.5
            s_s[p] += 0.5

    for i in range(n):
        x[i, kind[i]] = 1.0
        x[i, 6] = np.log1p(depth[i]) / 4
        x[i, 7] = np.log1p(n_children[i]) / 2
        x[i, 8] = np.log1p(non_tau[i]) / 2
        x[i, 12] = np.log1p(size[i]) / 6
        x[i, 13] = below[i] / max(n_activities, 1)
        x[i, 15] = (n_children[i] - non_tau[i]) / max(n_children[i], 1)
        n_has = 0.0
        n_rep = 0.0
        n_one = 0.0
        n_all = 0.0
        nt = non_tau[i]
        for v in range(V):
            if first[i, v] < np.inf:
                n_has += 1.0
                if rep[i, v] > 0:
                    n_rep += 1.0
                if present[i, v] == 1:
                    n_one += 1.0
                if present[i, v] == nt and nt >= 1:
                    n_all += 1.0
        x[i, 16] = n_has / max(V, 1)
        x[i, 22] = n_rep / max(n_has, 1.0)
        if kind[i] < ACTIVITY:
            if cnt[i] > 0:
                x[i, 17] = s_j[i] / cnt[i]
                x[i, 18] = s_b[i] / cnt[i]
                x[i, 19] = s_s[i] / cnt[i]
            else:
                x[i, 18] = 0.5
                x[i, 19] = 0.5
            x[i, 20] = n_one / max(n_has, 1.0)
            x[i, 21] = n_all / max(n_has, 1.0)
    x[0, 14] = 1.0
    return x, next_sibling, non_tau, n_children


@njit(cache=True)
def allowed_actions(kind, parent, non_tau, n_children):
    """graph.allowed_from_graph followed by the chooser's filter (no swaps of single-child nodes), in the same order:
    the swaps (by node, then operator), the removals, the moves, the loops. Returns (nodes, slots)."""
    n = kind.shape[0]
    nodes = np.empty(7 * n, np.int64)
    slots = np.empty(7 * n, np.int64)
    m = 0
    for i in range(n):                                   # swaps (graph._SWAP), not of single-child nodes
        k = kind[i]
        if k >= ACTIVITY or n_children[i] == 1:
            continue
        nt = non_tau[i]
        for target in range(4):
            if target == k:
                continue
            if nt >= 2:
                ok = target != 3 or k != 3
            elif nt == 1:
                if k == 3:
                    ok = target <= 1
                elif k == 0:
                    ok = target == 1
                else:
                    ok = target == 0
            else:
                ok = False
            if ok:
                nodes[m] = i
                slots[m] = target
                m += 1
    stays = np.zeros(n, np.bool_)                        # the parent stays valid without the node
    for i in range(1, n):
        p = parent[i]
        nt_after = non_tau[p] - 1
        if kind[p] <= 1:
            stays[i] = nt_after >= 1
        else:
            stays[i] = nt_after >= 1 and nt_after + (n_children[p] - non_tau[p]) >= 2
    for i in range(n):                                   # removals
        if kind[i] < ACTIVITY and stays[i]:
            nodes[m] = i
            slots[m] = 4
            m += 1
    for i in range(n):                                   # moves
        if kind[i] == ACTIVITY and stays[i]:
            nodes[m] = i
            slots[m] = 5
            m += 1
    for i in range(n):                                   # loops
        if kind[i] == ACTIVITY:
            nodes[m] = i
            slots[m] = 6
            m += 1
    return nodes[:m].copy(), slots[:m].copy()


# ------------------------------------------------------------------------------------------------ the forward pass
@njit(cache=True)
def _layer_norm_rows(h, w, b, eps):
    n, d = h.shape
    out = np.empty_like(h)
    for i in range(n):
        mu = 0.0
        for j in range(d):
            mu += h[i, j]
        mu /= d
        var = 0.0
        for j in range(d):
            t = h[i, j] - mu
            var += t * t
        var /= d
        inv = 1.0 / np.sqrt(var + eps)
        for j in range(d):
            out[i, j] = (h[i, j] - mu) * inv * w[j] + b[j]
    return out


@njit(cache=True)
def encode_tree(x, glob, parent, nxt, tg, n_graphs, enc_w, enc_b, encg_w, encg_b, rel_w, self_b, vtree_w, norm_w,
                norm_b, virt_wv, virt_wt, virt_b, ln_eps):
    """The encoder of a tree-only model (infer.GNNModel.encode_batch): the tree nodes' embeddings ht [n, d] and the
    virtual nodes v [n_graphs, d]. Weights as forward_tree reads them."""
    nt = x.shape[0]
    d = enc_w.shape[1]
    n_layers = rel_w.shape[0]
    prv = np.full(nt, -1, np.int64)
    for i in range(nt):
        if nxt[i] >= 0:
            prv[nxt[i]] = i
    n_kids = np.zeros(nt, np.float32)
    for i in range(nt):
        if parent[i] >= 0:
            n_kids[parent[i]] += 1.0
    count_g = np.zeros(n_graphs, np.float32)
    for i in range(nt):
        count_g[tg[i]] += 1.0

    ht = np.dot(x, enc_w)
    for i in range(nt):
        for j in range(d):
            ht[i, j] += enc_b[j]
    v = np.dot(glob, encg_w)
    for g in range(n_graphs):
        for j in range(d):
            v[g, j] = max(v[g, j] + encg_b[j], 0.0)

    for layer in range(n_layers):
        mt = np.dot(ht, rel_w[layer])                   # [nt, 5d]
        vv = np.dot(v, vtree_w[layer])                  # [n_graphs, d]
        c2p = np.zeros((nt, d), np.float32)             # mean over the children (block 1)
        for i in range(nt):
            p = parent[i]
            if p >= 0:
                for j in range(d):
                    c2p[p, j] += mt[i, d + j]
        pre = np.empty((nt, d), np.float32)
        for i in range(nt):
            p, q, r = parent[i], prv[i], nxt[i]
            inv = 1.0 / n_kids[i] if n_kids[i] > 0 else 0.0
            g = tg[i]
            for j in range(d):
                m = c2p[i, j] * inv
                if p >= 0:
                    m += mt[p, j]
                if q >= 0:
                    m += mt[q, 2 * d + j]
                if r >= 0:
                    m += mt[r, 3 * d + j]
                s = mt[i, 4 * d + j] + self_b[layer, j] + m + vv[g, j]
                pre[i, j] = ht[i, j] + (s if s > 0.0 else 0.0)
        ht = _layer_norm_rows(pre, norm_w[layer], norm_b[layer], ln_eps)
        mean_t = np.zeros((n_graphs, d), np.float32)    # the virtual node: v and the mean of the tree nodes
        for i in range(nt):
            for j in range(d):
                mean_t[tg[i], j] += ht[i, j]
        for g in range(n_graphs):
            for j in range(d):
                mean_t[g, j] /= count_g[g]
        z = np.dot(v, virt_wv[layer]) + np.dot(mean_t, virt_wt[layer])
        for g in range(n_graphs):
            for j in range(d):
                t = z[g, j] + virt_b[layer, j]
                v[g, j] += t if t > 0.0 else 0.0
    return ht, v


@njit(cache=True)
def forward_tree(x, glob, parent, nxt, tg, n_graphs, enc_w, enc_b, encg_w, encg_b, rel_w, self_b, vtree_w,
                 norm_w, norm_b, virt_wv, virt_wt, virt_b, head0_t, head0_v, head0_g, head0_b, head2_w, head2_b,
                 ln_eps):
    """infer.GNNModel.forward_batch for a tree-only model, returning only the improve logits [n nodes, 7]. Weights are
    pre-transposed (x @ w) and split so every product reads whole contiguous arrays: enc_w [23, d], encg_w [g, d],
    rel_w [L, d, 5d] (p2c, c2p, next, prev, self), vtree_w [L, d, d], virt_wv / virt_wt [L, d, d] (the virtual
    node's rows for v and for the tree mean; the activity mean is 0), head0_t / head0_v / head0_g (the head's rows for
    the node, v and the global features), head2_w [d, 7]."""
    nt = x.shape[0]
    d = enc_w.shape[1]
    ht, v = encode_tree(x, glob, parent, nxt, tg, n_graphs, enc_w, enc_b, encg_w, encg_b, rel_w, self_b, vtree_w,
                        norm_w, norm_b, virt_wv, virt_wt, virt_b, ln_eps)
    zt = np.dot(ht, head0_t)                            # the head: [ht, v, glob] @ head0
    zg = np.dot(v, head0_v) + np.dot(glob, head0_g)
    h = np.empty((nt, d), np.float32)
    for i in range(nt):
        g = tg[i]
        for j in range(d):
            t = zt[i, j] + zg[g, j] + head0_b[j]
            h[i, j] = t if t > 0.0 else 0.0
    out = np.dot(h, head2_w)
    for i in range(nt):
        for j in range(out.shape[1]):
            out[i, j] += head2_b[j]
    return out


class TreeForward:
    """The weights of a tree-only GNNModel in the layout forward_tree and encode_tree read (pre-transposed,
    contiguous, float32)."""

    def __init__(self, model):
        w, d, L = model.w, model.hidden, model.layers
        c = np.ascontiguousarray
        self.enc_w, self.enc_b = c(w["enc_tree.weight"].T), c(w["enc_tree.bias"])
        self.encg_w, self.encg_b = c(w["enc_glob.weight"].T), c(w["enc_glob.bias"])
        self.rel_w = c(np.stack([model.tree_w[i] for i in range(L)]))
        self.self_b = c(np.stack([w[f"layers.{i}.self_tree.bias"] for i in range(L)]))
        self.vtree_w = c(np.stack([w[f"layers.{i}.v_tree.weight"].T for i in range(L)]))
        self.norm_w = c(np.stack([w[f"layers.{i}.norm_tree.weight"] for i in range(L)]))
        self.norm_b = c(np.stack([w[f"layers.{i}.norm_tree.bias"] for i in range(L)]))
        self.virt_wv = c(np.stack([w[f"layers.{i}.virtual.weight"].T[:d] for i in range(L)]))
        self.virt_wt = c(np.stack([w[f"layers.{i}.virtual.weight"].T[d:2 * d] for i in range(L)]))
        self.virt_b = c(np.stack([w[f"layers.{i}.virtual.bias"] for i in range(L)]))
        self.enc_args = (self.enc_w, self.enc_b, self.encg_w, self.encg_b, self.rel_w, self.self_b, self.vtree_w,
                         self.norm_w, self.norm_b, self.virt_wv, self.virt_wt, self.virt_b)
        if "head.0.weight" not in w:   # a detail model (GNN v2b): only the encoder runs here
            self.args = None
            return
        h0 = w["head.0.weight"].T
        self.head0_t, self.head0_v, self.head0_g = c(h0[:d]), c(h0[d:2 * d]), c(h0[2 * d:])
        self.head0_b = c(w["head.0.bias"])
        from src.gnn.graph import N_SLOTS as n_slots
        self.head2_w, self.head2_b = c(w["head.2.weight"][:n_slots].T), c(w["head.2.bias"][:n_slots])
        self.args = self.enc_args + (self.head0_t, self.head0_v, self.head0_g, self.head0_b, self.head2_w,
                                     self.head2_b)

    def __call__(self, x, glob, parent, nxt, tg, n_graphs, ln_eps):
        return forward_tree(x, glob, parent, nxt, tg, n_graphs, *self.args, ln_eps)

    def encode(self, x, glob, parent, nxt, tg, n_graphs, ln_eps):
        """(ht [n, d], v [n_graphs, d]): the encoder alone."""
        return encode_tree(x, glob, parent, nxt, tg, n_graphs, *self.enc_args, ln_eps)


_WARM = [False]


def warm_up():
    """Compile every kernel (or load it from the disk cache) with the argument types GTM passes, so no run pays for
    it. Called by the GNN chooser's constructor, before a run starts; does nothing without Numba."""
    if not AVAILABLE or _WARM[0]:
        return
    i64 = lambda *v: np.array(v, dtype=np.int64)          # noqa: E731
    f32 = lambda *shape: np.zeros(shape, np.float32)      # noqa: E731
    kind, parent, act = i64(0, 4, 5), i64(-1, 0, 0), i64(-1, 0, -1)
    x, nxt, non_tau, n_children = tree_features(kind, parent, act, np.array([0.0, 1.0, 1.0]), np.zeros((1, 2)),
                                                np.zeros((1, 2)), np.zeros((1, 2), np.uint8), 1)
    allowed_actions(kind, parent, non_tau, n_children)
    d = 2
    forward_tree(f32(3, N_TREE_FEATURES), f32(1, 6), parent, nxt, i64(0, 0, 0), 1, f32(N_TREE_FEATURES, d), f32(d),
                 f32(6, d), f32(d), f32(1, d, 5 * d), f32(1, d), f32(1, d, d), f32(1, d), f32(1, d), f32(1, d, d),
                 f32(1, d, d), f32(1, d), f32(d, d), f32(d, d), f32(6, d), f32(d), f32(d, 7), f32(7), 1e-5)
    encode_tree(f32(3, N_TREE_FEATURES), f32(1, 6), parent, nxt, i64(0, 0, 0), 1, f32(N_TREE_FEATURES, d), f32(d),
                f32(6, d), f32(d), f32(1, d, 5 * d), f32(1, d), f32(1, d, d), f32(1, d), f32(1, d), f32(1, d, d),
                f32(1, d, d), f32(1, d), 1e-5)
    _WARM[0] = True
