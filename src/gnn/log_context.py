"""What the GNN knows about the event log: statistics of the filtered log L_f (the log GTM's objective is computed on),
built once per run and shared by every tree of the run. NumPy only (it runs inside GTM).

L_f holds each kept variant once, and the objective replays each of them once, so every statistic here counts
variants, not cases. Activity names are never features (they differ from log to log); only statistics are.

Activity node features (ACT_FEATURES):
    share of variants with the activity; its mean number of occurrences in them (log); share of variants it starts /
    ends; share of its variants where it repeats; share where it directly follows itself; distinct predecessors and
    successors (as a share of the other activities); its mean relative position (first occurrence)
Activity-to-activity edges, a -> b, for the k strongest partners of a (ACT_EDGE_FEATURES):
    share of a's variants where b directly follows a; where a directly follows b; where b occurs at all; where a's
    first occurrence comes before b's (of the variants with both); co-occurrence over variants with a or b (Jaccard)
Global features (LOG_FEATURES): number of activities, of variants, mean variant length (logs).

The per-variant arrays (first and last position and number of occurrences of each activity) are kept for the tree
features of src/gnn/graph.py, which compare an operator's children with the log.
"""
from typing import Dict, Iterable, Sequence

import numpy as np

ACT_FEATURES = ["variants_with", "occurrences_log", "starts", "ends", "repeats", "self_loop", "predecessors",
                "successors", "position"]
ACT_EDGE_FEATURES = ["df_ab", "df_ba", "cooccur", "a_first", "jaccard"]
LOG_FEATURES = ["activities_log", "variants_log", "length_log"]
EDGES_PER_ACTIVITY = 12
ABSENT = np.inf


class LogContext:
    def __init__(self, variants: Sequence[Sequence[int]], edges_per_activity: int = EDGES_PER_ACTIVITY):
        """variants: L_f's variants as sequences of activity ids (any integers, e.g. indexes into a recording's
        activity list); each variant once."""
        self.activity_ids = sorted({a for v in variants for a in v})
        self.local: Dict[int, int] = {a: i for i, a in enumerate(self.activity_ids)}
        A, V = len(self.activity_ids), len(variants)
        self.n_activities, self.n_variants = A, V
        counts = np.zeros((V, A), dtype=np.float32)
        first = np.full((V, A), ABSENT, dtype=np.float64)
        last = np.full((V, A), -ABSENT, dtype=np.float64)
        rel_first = np.zeros((V, A), dtype=np.float64)
        df = np.zeros((A, A), dtype=np.float64)        # variants with a directly followed by b
        starts = np.zeros(A)
        ends = np.zeros(A)
        lengths = np.zeros(V)
        for r, variant in enumerate(variants):
            seq = [self.local[a] for a in variant]
            lengths[r] = len(seq)
            if not seq:
                continue
            starts[seq[0]] += 1
            ends[seq[-1]] += 1
            pairs = set()
            for p, a in enumerate(seq):
                counts[r, a] += 1
                if first[r, a] == ABSENT:
                    first[r, a] = p
                    rel_first[r, a] = p / max(len(seq) - 1, 1)
                last[r, a] = p
                if p:
                    pairs.add((seq[p - 1], a))
            for a, b in pairs:
                df[a, b] += 1
        present = counts > 0
        n_with = present.sum(0).astype(np.float64)
        safe = np.maximum(n_with, 1)
        both = present.T.astype(np.float64) @ present.astype(np.float64)    # variants with a and b
        a_first = (present[:, :, None] & present[:, None, :] & (first[:, :, None] < first[:, None, :])).sum(0)
        others = max(A - 1, 1)
        diag = np.diag(df)
        off = df.copy()
        np.fill_diagonal(off, 0)
        self.act_features = np.stack([
            n_with / max(V, 1),
            np.log1p(counts.sum(0) / safe),
            starts / max(V, 1),
            ends / max(V, 1),
            (counts >= 2).sum(0) / safe,
            diag / safe,
            (off > 0).sum(0) / others,
            (off > 0).sum(1) / others,
            (rel_first * present).sum(0) / safe,
        ], axis=1).astype(np.float32)

        # the strongest partners of each activity (directly-follows either way, co-occurrence)
        either = n_with[:, None] + n_with[None, :] - both
        strength = (off + off.T) / safe[:, None] + both / safe[:, None]
        np.fill_diagonal(strength, -1.0)
        k = min(edges_per_activity, A - 1)
        src, dst = [], []
        if k > 0:
            top = np.argsort(-strength, axis=1, kind="stable")[:, :k]
            for a in range(A):
                for b in top[a]:
                    src.append(a)
                    dst.append(int(b))
        self.edge_src = np.asarray(src, dtype=np.int64)
        self.edge_dst = np.asarray(dst, dtype=np.int64)
        s, d = self.edge_src, self.edge_dst
        both_sd = both[s, d] if len(s) else np.zeros(0)
        self.edge_features = np.stack([
            off[s, d] / safe[s],
            off[d, s] / safe[s],
            both_sd / safe[s],
            np.where(both_sd > 0, a_first[s, d] / np.maximum(both_sd, 1), 0.5),
            both_sd / np.maximum(either[s, d], 1),
        ], axis=1).astype(np.float32) if len(s) else np.zeros((0, len(ACT_EDGE_FEATURES)), np.float32)

        self.log_features = np.array([np.log1p(A) / 5, np.log1p(V) / 7,
                                      np.log1p(lengths.mean() if V else 0) / 5], dtype=np.float32)
        # per-variant arrays for the tree features (columns in local activity order)
        self.counts = counts
        self.first = first
        self.last = last

    @classmethod
    def from_eventlog(cls, filtered_log, activity_index: Dict[str, int], **kwargs) -> "LogContext":
        """From GTM's filtered event log (each variant once), activities numbered by activity_index."""
        return cls([[activity_index[e.activity] for e in trace.events] for trace in filtered_log.traces], **kwargs)

    @classmethod
    def from_variants(cls, variants: Iterable[Iterable[int]], **kwargs) -> "LogContext":
        return cls([list(v) for v in variants], **kwargs)
