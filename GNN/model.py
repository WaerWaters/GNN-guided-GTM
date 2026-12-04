"""The GNN (PyTorch; GTM runs it in NumPy from exported weights, phase 4). Written with plain tensor operations
(index_add for message passing, no PyTorch Geometric), so the NumPy version can follow it line by line.

Input: a batch from GNN/dataset.batch(): tree nodes and activity nodes of every sample, edges of 4 kinds (parent to
child, next sibling, activity leaf to its activity, activity to activity with edge features), each used in both
directions as its own relation, and one virtual node per sample (the tree as a whole).

    h_tree = W_tree x_tree, h_act = W_act x_act, v = W_glob glob
    per layer, for every node:
        m = sum over relations r of mean over incoming r-edges of W_r h_source   (+ W_e e for activity edges)
        h = LayerNorm(h + relu(W_self h + m + W_v v[graph]))
        v = v + relu(W_g [v, mean of the tree nodes' h, mean of the activity nodes' h])
    per tree node: [h, v[graph], glob] -> MLP -> N_SLOTS improve logits and N_SLOTS expected gains (scaled by
    GAIN_SCALE); the slots are the node's actions (src/gnn/graph.SLOTS), masked by allowed_actions.
With use_activities=False the activity nodes are left out (the ablation "tree only").
"""
import torch
from torch import nn

from src.gnn.graph import GLOBAL_FEATURES, N_SLOTS, TREE_FEATURES
from src.gnn.log_context import ACT_EDGE_FEATURES, ACT_FEATURES

TREE_RELATIONS = ["p2c", "c2p", "next", "prev"]
ACT_RELATIONS = ["leaf2act", "act2leaf", "act2act"]
GAIN_SCALE = 5.0   # gains are predicted in units of 5 objective points (clipped to +-10 points)


def mean_aggregate(h_src, src, dst, n_dst, weight):
    """Mean over incoming edges of weight(h_src[src]), per destination node."""
    out = torch.zeros(n_dst, weight.out_features, dtype=h_src.dtype)
    if len(src):
        out.index_add_(0, dst, weight(h_src[src]))
        deg = torch.zeros(n_dst, dtype=h_src.dtype).index_add_(0, dst, torch.ones(len(dst), dtype=h_src.dtype))
        out = out / deg.clamp(min=1).unsqueeze(1)
    return out


def graph_mean(h, graph, n_graphs):
    out = torch.zeros(n_graphs, h.shape[1], dtype=h.dtype)
    if len(graph):
        out.index_add_(0, graph, h)
        cnt = torch.zeros(n_graphs, dtype=h.dtype).index_add_(0, graph, torch.ones(len(graph), dtype=h.dtype))
        out = out / cnt.clamp(min=1).unsqueeze(1)
    return out


class Layer(nn.Module):
    def __init__(self, d, use_activities):
        super().__init__()
        self.use_activities = use_activities
        self.rel = nn.ModuleDict({r: nn.Linear(d, d, bias=False) for r in TREE_RELATIONS})
        self.self_tree = nn.Linear(d, d)
        self.v_tree = nn.Linear(d, d, bias=False)
        self.norm_tree = nn.LayerNorm(d)
        if use_activities:
            self.rel_act = nn.ModuleDict({r: nn.Linear(d, d, bias=False) for r in ACT_RELATIONS})
            self.edge = nn.Linear(len(ACT_EDGE_FEATURES), d, bias=False)
            self.self_act = nn.Linear(d, d)
            self.v_act = nn.Linear(d, d, bias=False)
            self.norm_act = nn.LayerNorm(d)
        self.virtual = nn.Linear(3 * d, d)

    def forward(self, ht, ha, v, b):
        nt, na = len(ht), len(ha)
        m = (mean_aggregate(ht, b["p2c_src"], b["p2c_dst"], nt, self.rel["p2c"])
             + mean_aggregate(ht, b["p2c_dst"], b["p2c_src"], nt, self.rel["c2p"])
             + mean_aggregate(ht, b["next_src"], b["next_dst"], nt, self.rel["next"])
             + mean_aggregate(ht, b["next_dst"], b["next_src"], nt, self.rel["prev"]))
        if self.use_activities:
            m = m + mean_aggregate(ha, b["leaf_dst"], b["leaf_src"], nt, self.rel_act["act2leaf"])
            ma = (mean_aggregate(ht, b["leaf_src"], b["leaf_dst"], na, self.rel_act["leaf2act"])
                  + mean_aggregate(ha, b["act_src"], b["act_dst"], na, self.rel_act["act2act"]))
            if len(b["act_src"]):
                e = torch.zeros(na, ma.shape[1], dtype=ma.dtype)
                e.index_add_(0, b["act_dst"], self.edge(b["edge_x"]))
                deg = torch.zeros(na, dtype=ma.dtype).index_add_(0, b["act_dst"], torch.ones(len(b["act_dst"])))
                ma = ma + e / deg.clamp(min=1).unsqueeze(1)
            ha = self.norm_act(ha + torch.relu(self.self_act(ha) + ma + self.v_act(v)[b["a_graph"]]))
        ht = self.norm_tree(ht + torch.relu(self.self_tree(ht) + m + self.v_tree(v)[b["t_graph"]]))
        n_graphs = len(v)
        pooled_a = graph_mean(ha, b["a_graph"], n_graphs) if self.use_activities else torch.zeros_like(v)
        v = v + torch.relu(self.virtual(torch.cat([v, graph_mean(ht, b["t_graph"], n_graphs), pooled_a], 1)))
        return ht, ha, v


class GNN(nn.Module):
    def __init__(self, hidden=48, layers=4, use_activities=True):
        super().__init__()
        self.config = {"hidden": hidden, "layers": layers, "use_activities": use_activities}
        d = hidden
        self.enc_tree = nn.Linear(len(TREE_FEATURES), d)
        self.enc_act = nn.Linear(len(ACT_FEATURES), d) if use_activities else None
        self.enc_glob = nn.Linear(len(GLOBAL_FEATURES), d)
        self.layers = nn.ModuleList([Layer(d, use_activities) for _ in range(layers)])
        self.head = nn.Sequential(nn.Linear(2 * d + len(GLOBAL_FEATURES), d), nn.ReLU(), nn.Linear(d, 2 * N_SLOTS))
        self.use_activities = use_activities

    def encode(self, b):
        """The tree nodes' embeddings [n, d] and the virtual nodes [graphs, d] after the layers."""
        ht = self.enc_tree(b["x"])
        ha = (self.enc_act(b["ax"]) if self.use_activities
              else torch.zeros(0, ht.shape[1], dtype=ht.dtype))
        v = torch.relu(self.enc_glob(b["glob"]))
        for layer in self.layers:
            ht, ha, v = layer(ht, ha, v, b)
        return ht, v

    def forward(self, b):
        """Per tree node: (improve logits [n, N_SLOTS], expected gains [n, N_SLOTS] in objective points)."""
        ht, v = self.encode(b)
        out = self.head(torch.cat([ht, v[b["t_graph"]], b["glob"][b["t_graph"]]], 1))
        return out[:, :N_SLOTS], out[:, N_SLOTS:] * GAIN_SCALE


def _gather_rows(h, idx):
    """h[idx] with zero rows where idx < 0 (no such neighbour)."""
    out = h[idx.clamp(min=0)]
    return out * (idx >= 0).to(h.dtype).unsqueeze(1)


class DetailGNN(nn.Module):
    """GNN v2b's detail model: where a move or a removal puts its block and in which shape (src/gnn/details.py).
    The encoder is GNN's (tree only, the same weight names, so src/gnn/infer.py runs it as it runs GNN v1); the head
    scores every candidate (target, position, shape) of the chosen source:
        z = W_s h[source] + W_t h[target] + W_l h[left] + W_r h[right] + W_v v + W_f f + b   (a missing neighbour: 0)
        score = w_out relu(W_mid relu(z) + b_mid) + b_out
    with f = the candidate's DETAIL_FEATURES and left / right = the block's neighbours at its position."""

    def __init__(self, hidden=48, layers=4, n_features=None, use_activities=False, detail=True):
        super().__init__()
        from src.gnn.details import N_DETAIL_FEATURES
        n_features = n_features or N_DETAIL_FEATURES
        self.config = {"hidden": hidden, "layers": layers, "use_activities": False, "detail": True,
                       "n_features": n_features}
        d = hidden
        self.use_activities = False
        self.enc_tree = nn.Linear(len(TREE_FEATURES), d)
        self.enc_glob = nn.Linear(len(GLOBAL_FEATURES), d)
        self.layers = nn.ModuleList([Layer(d, False) for _ in range(layers)])
        self.pair_s = nn.Linear(d, d, bias=False)
        self.pair_t = nn.Linear(d, d, bias=False)
        self.pair_l = nn.Linear(d, d, bias=False)
        self.pair_r = nn.Linear(d, d, bias=False)
        self.pair_v = nn.Linear(d, d, bias=False)
        self.pair_f = nn.Linear(n_features, d)
        self.pair_mid = nn.Linear(d, d)
        self.pair_out = nn.Linear(d, 1)

    encode = GNN.encode

    def forward(self, b):
        """The score of every candidate of the batch (b["c_*"], GNN/dataset_details.batch): [candidates]."""
        ht, v = self.encode(b)
        z = (self.pair_s(ht)[b["c_src"]] + self.pair_t(ht)[b["c_tgt"]] + _gather_rows(self.pair_l(ht), b["c_left"])
             + _gather_rows(self.pair_r(ht), b["c_right"]) + self.pair_v(v)[b["c_graph"]] + self.pair_f(b["c_x"]))
        h = torch.relu(self.pair_mid(torch.relu(z)))
        return self.pair_out(h).squeeze(1)


def to_torch(b):
    """A NumPy batch (GNN/dataset.batch) as tensors."""
    return {k: (torch.from_numpy(v) if hasattr(v, "dtype") else v) for k, v in b.items()}


def n_parameters(model):
    return sum(p.numel() for p in model.parameters())
