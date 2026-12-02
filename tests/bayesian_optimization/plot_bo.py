"""Figures of the old Bayesian optimization studies (Optuna; their run_bo.py was removed on 1 Dec 2026). Reads
results_bo/trials.csv and results_bo/study.db.

Writes in results_bo/:
    history.png/.pdf                 score of every trial (mean over the logs) and the best score so far
    parallel_coordinates.png/.pdf    the best --top-share of the trials (by mean score), one line per trial, each
                                     axis one hyperparameter from its lowest to its highest searched value, like
                                     Figure 4 of the GTM paper; darker = higher score
    parallel_coordinates_<log>.png   the same, with the trials ranked by that log's score only
    importance.png/.pdf/.csv         how much each hyperparameter matters for the score (Optuna's fANOVA)

Usage (from the repository root):
    python tests/bayesian_optimization/plot_bo.py
    python tests/bayesian_optimization/plot_bo.py --top-share 0.1
"""
import argparse
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import cm, colors  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bo_common as C  # noqa: E402

LABEL = {"population_size": "Population\nsize", "elite_rate": "Elite\nrate", "random_creation_rate": "Random\ncreation",
         "tournament_rate": "Tournament\nrate", "tournament_size": "Tournament\nsize",
         "log_filtering": "Initial\nsampling", "tournament_mutation_rate": "Mutation\nprobability",
         "crossover_probability": "Crossover\nprobability", "coverage": "Coverage",
         "min_support": "Min\nsupport", "floor": "Floor", "activity_floor": "Floor",
         "max_child_attempts": "Retry\nattempts"}


def load(out_dir):
    rows = {}
    for r in C.read_csv(os.path.join(out_dir, "trials.csv")):
        if r["status"] == "ok" and r["score"]:
            rows[int(r["trial"])] = r
    return [rows[k] for k in sorted(rows)]


def save(fig, out_dir, name):
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(out_dir, f"{name}.{ext}"), dpi=200)
    plt.close(fig)


def history(rows, out_dir):
    xs = [int(r["trial"]) for r in rows]
    ys = [float(r["score"]) for r in rows]
    best, b = [], float("-inf")
    for y in ys:
        b = max(b, y)
        best.append(b)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.scatter(xs, ys, s=10, color="#0072B2", alpha=0.6, label="Trial (mean over the logs)")
    ax.plot(xs, best, color="#D55E00", linewidth=1.8, label="Best so far")
    ax.set_xlabel("Trial", fontsize=12)
    ax.set_ylabel(f"Objective fitness (mean of {', '.join(C.LOGS)})", fontsize=11)
    lo = sorted(ys)[max(0, len(ys) // 20)]  # hide the worst 5 % so the interesting range is visible
    ax.set_ylim(lo - 1, max(ys) + 0.5)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, loc="lower right")
    save(fig, out_dir, "history")


def parallel(rows, out_dir, key, name, top_share, title):
    ranked = sorted(rows, key=lambda r: float(r[key]), reverse=True)
    top = ranked[:max(1, int(round(top_share * len(ranked))))]
    params = [p for p in C.PARAMS if C.SPACE[p][1] > C.SPACE[p][0]]  # leave out parameters that are not searched
    scores = [float(r[key]) for r in top]
    norm = colors.Normalize(min(scores), max(scores))
    fig, ax = plt.subplots(figsize=(11, 5))
    for r in reversed(top):  # best drawn last, on top
        ys = []
        for p in params:
            lo, hi, _ = C.SPACE[p]
            ys.append((float(r[p]) - lo) / (hi - lo))
        ax.plot(range(len(params)), ys, color=cm.viridis(norm(float(r[key]))), linewidth=1.2, alpha=0.8)
    best = top[0]
    ax.plot(range(len(params)), [(float(best[p]) - C.SPACE[p][0]) / (C.SPACE[p][1] - C.SPACE[p][0]) for p in params],
            color="#D55E00", linewidth=2.2, linestyle="--", label=f"Best trial ({best['trial']})")
    for i, p in enumerate(params):
        lo, hi, kind = C.SPACE[p]
        ax.axvline(i, color="#999999", linewidth=0.8)
        fmt = (lambda v: f"{v:.0f}") if kind.startswith("int") else (lambda v: f"{v:.3g}")
        ax.text(i, -0.06, fmt(lo), ha="center", va="top", fontsize=8, color="#555555")
        ax.text(i, 1.04, fmt(hi), ha="center", va="bottom", fontsize=8, color="#555555")
    ax.set_xticks(range(len(params)))
    ax.set_xticklabels([LABEL[p] for p in params], fontsize=9)
    ax.set_yticks([])
    ax.set_ylim(-0.12, 1.1)
    ax.spines[["top", "right", "left"]].set_visible(False)
    sm = cm.ScalarMappable(norm=norm, cmap=cm.viridis)
    fig.colorbar(sm, ax=ax, pad=0.01).set_label("Objective fitness", fontsize=10)
    ax.legend(frameon=False, loc="upper right", bbox_to_anchor=(1.0, 1.16), fontsize=9)
    ax.set_title(f"{title}: best {len(top)} of {len(rows)} trials", fontsize=11, loc="left")
    save(fig, out_dir, name)


def importance(out_dir):
    try:
        import optuna
        optuna.logging.set_verbosity(optuna.logging.WARNING)
        study = optuna.load_study(study_name="gtm_bo", storage=f"sqlite:///{os.path.join(out_dir, 'study.db')}")
        imp = optuna.importance.get_param_importances(study, evaluator=optuna.importance.FanovaImportanceEvaluator(seed=0))
    except Exception as e:
        print(f"importance skipped: {e}")
        return
    names = list(imp)
    with open(os.path.join(out_dir, "importance.csv"), "w", encoding="utf-8") as fh:
        fh.write("parameter,importance\n" + "".join(f"{n},{imp[n]:.4f}\n" for n in names))
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.barh([LABEL[n].replace("\n", " ") for n in reversed(names)], [imp[n] for n in reversed(names)], color="#0072B2")
    ax.set_xlabel("Importance (fANOVA, share of the score's variance)", fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, out_dir, "importance")
    print("importance: " + ", ".join(f"{n} {imp[n]:.2f}" for n in names))


def main():
    ap = argparse.ArgumentParser(description="Figures of the Bayesian optimization.")
    ap.add_argument("--out-dir", default=os.path.join(HERE, "results_bo"))
    ap.add_argument("--top-share", type=float, default=0.1, help="share of the trials in the parallel coordinates")
    args = ap.parse_args()
    C.set_logs(C.logs_of(args.out_dir))
    C.use_space_of(args.out_dir)
    rows = load(args.out_dir)
    if not rows:
        sys.exit("no finished trials yet")
    history(rows, args.out_dir)
    parallel(rows, args.out_dir, "score", "parallel_coordinates", args.top_share, "Mean over the logs")
    for log in C.LOGS:
        if all(r.get(f"{log}_score") for r in rows):
            parallel(rows, args.out_dir, f"{log}_score", f"parallel_coordinates_{log}", args.top_share, log)
    importance(args.out_dir)
    print(f"Figures written to {args.out_dir}")


if __name__ == "__main__":
    main()
