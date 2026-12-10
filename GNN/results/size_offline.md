# Model size: the retrained models offline

Training data made in this job: v1d (relabelled and graphs), v1d_val (relabelled and graphs), v2b (recorded again), v2b (samples), v2b_val (recorded again), v2b_val (samples), v2b2 (recorded again), v2b2 (samples).

Action model, validation v1d_val (dense labels; best = the populations' best trees; early stopping on NDCG@5 of all dense trees):

| Models | Parameters | Best epoch | Minutes | NDCG@5 | Top-1 improves | Top-1 improves (best) | Sampled improves (best) | Random (best) | AUC trajectory |
|---|---|---|---|---|---|---|---|---|---|
| gnn_v3 (original models) | 90830 | 7 | 3 | 0.414 | 0.561 | 0.375 | 0.153 | 0.071 | 0.823 |
| h48l4 (control) | 90830 | 7 | 4 | 0.401 | 0.535 | 0.326 | 0.133 | 0.067 | 0.835 |
| h16l2 | 6094 | 10 | 2 | 0.330 | 0.494 | 0.300 | 0.117 | 0.067 | 0.810 |
| h32l3 | 31758 | 23 | 6 | 0.399 | 0.538 | 0.325 | 0.135 | 0.067 | 0.846 |
| h96l4 | 356750 | 7 | 7 | 0.410 | 0.532 | 0.324 | 0.137 | 0.067 | 0.834 |
| h64l6 | 234254 | 11 | 8 | 0.394 | 0.538 | 0.322 | 0.134 | 0.067 | 0.868 |

Detail model, validation v2b_val (share of moves and removals whose detail improves the tree; early stopping on the sampled share):

| Models | Parameters | Best epoch | Minutes | Sampled improves | Top-1 improves | Uniform improves | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|
| gnn_v3 (original models) | 100993 | 27 | 6 | 0.0567 | 0.0625 | 0.0183 | 0.455 | 0.437 |
| h48l4 (control) | 100993 | 9 | 5 | 0.0530 | 0.0569 | 0.0185 | 0.385 | 0.380 |
| h16l2 | 7425 | 51 | 5 | 0.0519 | 0.0566 | 0.0185 | 0.383 | 0.354 |
| h32l3 | 36481 | 11 | 4 | 0.0522 | 0.0579 | 0.0185 | 0.392 | 0.372 |
| h96l4 | 395521 | 25 | 9 | 0.0582 | 0.0636 | 0.0185 | 0.430 | 0.434 |
| h64l6 | 251905 | 34 | 11 | 0.0617 | 0.0677 | 0.0185 | 0.458 | 0.448 |

Second-step detail model, validation v3d_val (share of moves and removals whose detail improves the tree; early stopping on the sampled share):

| Models | Parameters | Best epoch | Minutes | Sampled improves | Top-1 improves | Uniform improves | Found | NDCG@5 |
|---|---|---|---|---|---|---|---|---|
| gnn_v3 (original models) | 100993 | 14 | 4 | 0.0290 | 0.0320 | 0.0095 | 0.608 | 0.606 |
| h48l4 (control) | 100993 | 11 | 4 | 0.0282 | 0.0309 | 0.0095 | 0.587 | 0.606 |
| h16l2 | 7425 | 2 | 1 | 0.0279 | 0.0303 | 0.0095 | 0.576 | 0.595 |
| h32l3 | 36481 | 1 | 2 | 0.0276 | 0.0298 | 0.0095 | 0.567 | 0.586 |
| h96l4 | 395521 | 12 | 5 | 0.0305 | 0.0335 | 0.0095 | 0.637 | 0.653 |
| h64l6 | 251905 | 6 | 4 | 0.0300 | 0.0335 | 0.0095 | 0.636 | 0.651 |

Online results: GNN/results/size_convergence and GNN/results/size_validation (gnn_summary.md: the GNN's ms per call and share of the run per version).
