"""The GNN's forward pass in NumPy, from the weights GNN/export.py writes (GNN/models/<name>/weights.npz), so GTM runs
the GNN without PyTorch. It follows GNN/model.py step by step (tests/test_gnn.py and GNN/export.py check that both
give the same scores).

    model = GNNModel.load("GNN/models/v1_tree/weights.npz")
    logits = model.score([build_graph(value, ctx, objective, crossover), ...], ctx)   # per tree: [n nodes, N_SLOTS]

Mean aggregation over incoming edges uses sorted segments (np.add.reduceat), prepared once per batch and reused by
every layer; the activity edges' features enter linearly, so their mean is taken once per batch.
"""
import json
from typing import Dict, List, Sequence

import numpy as np

from src.gnn.graph import N_SLOTS, TreeGraph

GAIN_SCALE = 5.0
LN_EPS = 1e-5


class _Mean:
    """Mean over incoming edges (src -> dst) of per-source messages, for n_dst destinations."""

    def __init__(self, src: np.ndarray, dst: np.ndarray, n_dst: int):
        self.n_dst = n_dst
        self.empty = len(src) == 0
        if self.empty:
            return
        order = np.argsort(dst, kind="stable")
        self.src = src[order]
        d = dst[order]
        self.starts = np.flatnonzero(np.r_[True, d[1:] != d[:-1]])
        self.targets = d[self.starts]
        counts = np.diff(np.r_[self.starts, len(d)])
        self.inv = (1.0 / counts).astype(np.float32)[:, None]

    def __call__(self, messages: np.ndarray) -> np.ndarray:
        """messages: [n_src, d] (already multiplied by the relation's weight)."""
        out = np.zeros((self.n_dst, messages.shape[1]), dtype=np.float32)
        if not self.empty:
            out[self.targets] = np.add.reduceat(messages[self.src], self.starts, axis=0) * self.inv
        return out


def _segment_mean(h: np.ndarray, graph: np.ndarray, n_graphs: int) -> np.ndarray:
    """Mean of h per graph (graph ids are non-decreasing, as batches are built)."""
    out = np.zeros((n_graphs, h.shape[1]), dtype=np.float32)
    if len(graph):
        starts = np.flatnonzero(np.r_[True, graph[1:] != graph[:-1]])
        ids = graph[starts]
        counts = np.diff(np.r_[starts, len(graph)])
        out[ids] = np.add.reduceat(h, starts, axis=0) / counts[:, None]
    return out


def _layer_norm(h, w, b):
    mu = h.mean(1, keepdims=True)
    var = h.var(1, keepdims=True)
    return (h - mu) / np.sqrt(var + LN_EPS) * w + b


def _relu(x):
    return np.maximum(x, 0.0)


def _gather(m: np.ndarray, idx: np.ndarray) -> np.ndarray:
    """m[idx] with zero rows where idx < 0 (a node without that neighbour)."""
    out = m[np.maximum(idx, 0)]
    out[idx < 0] = 0.0
    return out


class GNNModel:
    def __init__(self, weights: Dict[str, np.ndarray], config: dict):
        self.w = {k: v.astype(np.float32) for k, v in weights.items()}
        self.config = config
        model = config["model"]
        self.hidden = model["hidden"]
        self.layers = model["layers"]
        self.use_activities = model["use_activities"]
        self.name = config.get("name", "")
        # the weights of a layer that read the same input, stacked so one matrix product serves them all
        w = self.w
        self.tree_w, self.act_w = [], []
        for i in range(self.layers):
            p = f"layers.{i}."
            names = ["rel.p2c", "rel.c2p", "rel.next", "rel.prev", "self_tree"]
            if self.use_activities:
                names.append("rel_act.leaf2act")
            self.tree_w.append(np.concatenate([w[p + n + ".weight"] for n in names]).T.copy())
            if self.use_activities:
                self.act_w.append(np.concatenate([w[p + n + ".weight"] for n in
                                                  ("rel_act.act2leaf", "rel_act.act2act", "self_act")]).T.copy())

    @classmethod
    def load(cls, path: str) -> "GNNModel":
        z = np.load(path)
        config = json.loads(str(z["__config__"]))
        return cls({k: z[k] for k in z.files if k != "__config__"}, config)

    def _lin(self, x, name, bias=True):
        y = x @ self.w[name + ".weight"].T
        if bias and name + ".bias" in self.w:
            y = y + self.w[name + ".bias"]
        return y

    # ------------------------------------------------------------------ the forward pass on a batch
    def forward_batch(self, b: dict):
        """b: a batch as GNN/dataset.batch or batch_graphs build it -> (improve logits, gains), [n tree nodes,
        N_SLOTS] each. Every tree node has at most one parent and one next sibling, so those relations are
        gathers; a parent's mean over its children and the activity edges are segment means."""
        d = self.hidden
        x = b["x"].astype(np.float32)
        glob = b["glob"].astype(np.float32)
        tg, n_graphs = b["t_graph"], b["n_graphs"]
        nt = len(x)
        parent = np.full(nt, -1, dtype=np.int64)
        parent[b["p2c_dst"]] = b["p2c_src"]
        nxt = np.full(nt, -1, dtype=np.int64)
        nxt[b["next_src"]] = b["next_dst"]
        prv = np.full(nt, -1, dtype=np.int64)
        prv[b["next_dst"]] = b["next_src"]
        c2p = _Mean(b["p2c_dst"], b["p2c_src"], nt)
        ht = self._lin(x, "enc_tree")
        v = _relu(self._lin(glob, "enc_glob"))
        if self.use_activities:
            ag = b["a_graph"]
            na = len(b["ax"])
            ha = self._lin(b["ax"].astype(np.float32), "enc_act")
            act_of = np.full(nt, -1, dtype=np.int64)
            act_of[b["leaf_src"]] = b["leaf_dst"]
            leaf2act = _Mean(b["leaf_src"], b["leaf_dst"], na)
            act2act = _Mean(b["act_src"], b["act_dst"], na)
            e_mean = None
            if len(b["act_src"]):
                e_mean = _Mean(np.arange(len(b["act_dst"])), b["act_dst"], na)(b["edge_x"].astype(np.float32))
        for i in range(self.layers):
            p = f"layers.{i}."
            mt = ht @ self.tree_w[i]                     # [nt, 5 or 6 blocks of d]
            m = (_gather(mt[:, 0:d], parent) + c2p(mt[:, d:2 * d]) + _gather(mt[:, 2 * d:3 * d], prv)
                 + _gather(mt[:, 3 * d:4 * d], nxt))
            self_t = mt[:, 4 * d:5 * d] + self.w[p + "self_tree.bias"]
            vv = v @ self.w[p + "v_tree.weight"].T
            if self.use_activities:
                ma_in = ha @ self.act_w[i]               # [na, 3 blocks of d]
                m = m + _gather(ma_in[:, 0:d], act_of)
                ma = leaf2act(mt[:, 5 * d:6 * d]) + act2act(ma_in[:, d:2 * d])
                if e_mean is not None:
                    ma = ma + e_mean @ self.w[p + "edge.weight"].T
                self_a = ma_in[:, 2 * d:3 * d] + self.w[p + "self_act.bias"]
                ha = _layer_norm(ha + _relu(self_a + ma + (v @ self.w[p + "v_act.weight"].T)[ag]),
                                 self.w[p + "norm_act.weight"], self.w[p + "norm_act.bias"])
            ht = _layer_norm(ht + _relu(self_t + m + vv[tg]), self.w[p + "norm_tree.weight"],
                             self.w[p + "norm_tree.bias"])
            pooled_a = _segment_mean(ha, ag, n_graphs) if self.use_activities else np.zeros_like(v)
            v = v + _relu(self._lin(np.concatenate([v, _segment_mean(ht, tg, n_graphs), pooled_a], 1),
                                    p + "virtual"))
        h = _relu(self._lin(np.concatenate([ht, v[tg], glob[tg]], 1), "head.0"))
        out = self._lin(h, "head.2")
        return out[:, :N_SLOTS], out[:, N_SLOTS:] * GAIN_SCALE

    # ------------------------------------------------------------------ trees of one run
    def score(self, graphs: Sequence[TreeGraph], ctx) -> List[np.ndarray]:
        """Improve logits [n nodes, N_SLOTS] of every tree (all of one log, ctx = its LogContext)."""
        if not graphs:
            return []
        b = batch_graphs(graphs, ctx, self.use_activities)
        logits, _ = self.forward_batch(b)
        offsets = np.cumsum([0] + [g.n for g in graphs])
        return [logits[offsets[i]:offsets[i + 1]] for i in range(len(graphs))]


def batch_graphs(graphs: Sequence[TreeGraph], ctx, use_activities: bool = True) -> dict:
    """The batch GNNModel.forward_batch reads, from the graphs of trees of one log (the same layout as
    GNN/dataset.batch builds from recorded samples). ctx: anything with act_features, edge_src, edge_dst and
    edge_features (a LogContext)."""
    B = len(graphs)
    sizes = np.fromiter((g.n for g in graphs), dtype=np.int64, count=B)
    t_off = np.r_[0, np.cumsum(sizes)[:-1]]
    x = np.concatenate([g.x for g in graphs])
    parent = np.concatenate([g.parent + np.where(g.parent >= 0, o, 0) for g, o in zip(graphs, t_off)])
    nxt = np.concatenate([g.next_sibling + np.where(g.next_sibling >= 0, o, 0) for g, o in zip(graphs, t_off)])
    t_graph = np.repeat(np.arange(B), sizes)
    child = np.flatnonzero(parent >= 0)
    has_next = np.flatnonzero(nxt >= 0)
    b = {"x": x, "kind": np.concatenate([g.kind for g in graphs]), "t_graph": t_graph,
         "glob": np.stack([g.glob for g in graphs]), "n_graphs": B,
         "p2c_src": parent[child], "p2c_dst": child, "next_src": has_next, "next_dst": nxt[has_next]}
    if use_activities:
        A = len(ctx.act_features)
        a_off = np.arange(B) * A
        act = np.concatenate([g.activity for g in graphs])
        leaf = np.flatnonzero(act >= 0)
        E = len(ctx.edge_src)
        b.update({"ax": np.tile(ctx.act_features, (B, 1)), "a_graph": np.repeat(np.arange(B), A),
                  "leaf_src": leaf, "leaf_dst": act[leaf] + a_off[t_graph[leaf]],
                  "act_src": (ctx.edge_src[None, :] + a_off[:, None]).ravel(),
                  "act_dst": (ctx.edge_dst[None, :] + a_off[:, None]).ravel(),
                  "edge_x": np.tile(ctx.edge_features, (B, 1)) if E else np.zeros((0, 5), np.float32)})
    else:
        empty = np.zeros(0, np.int64)
        b.update({"ax": np.zeros((0, 1), np.float32), "a_graph": empty, "leaf_src": empty, "leaf_dst": empty,
                  "act_src": empty, "act_dst": empty, "edge_x": np.zeros((0, 5), np.float32)})
    return b
