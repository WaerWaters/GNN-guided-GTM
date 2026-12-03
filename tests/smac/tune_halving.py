"""Tuning with successive halving over seeds and a model-based shortlist (3 Dec 2026).

Why not tune.py (SMAC): one seed per trial is too noisy (a setting's cost varies by 0.6-1.0 between seeds, as much as
between settings), and SMAC's racing compares every new setting with the incumbent on the incumbent's seeds and drops
it for good as soon as it looks worse. An incumbent with one lucky seed then cannot be replaced: in the first GNN
tuning (results_tune_gnn) the incumbent was settled by trial 173, after trial ~250 no setting got a second seed, and
the chosen setting's 6-seed mean was the median of all trials. Here settings are compared with each other by rank,
on the same seeds, and only the best ones get more seeds.

1. Rounds of successive halving (eta 3). A round takes n settings and runs each with one seed on the 5 tuning logs;
   the best third (by mean cost over the same seeds) gets 2 more seeds (3 in all), the best third of those 6 more
   (9 in all). Every round uses the same seeds (--seed-start, 7000 ... 7008), so all settings are compared on the
   same seeds.
       round 1      --first settings (100) spread over the space (Sobol); its first-seed runs set each log's zero
                    point and unit (the better half of the runs: median and standard deviation, as in tune.py)
       later rounds --per-round settings (81): two thirds proposed by a random forest fitted on every (setting, seed)
                    so far (the lowest predicted cost minus one standard deviation of the trees' predictions, among
                    20,000 random settings and small steps around the 10 best settings, kept apart from each other
                    and from tried settings), one third at random
   Cost of a run = (zero point - objective on the full log) / unit, between -3 and +3 (a failed run +3); cost of a
   setting on a seed = the mean over the 5 logs.
2. Shortlist: the --top-seeds (7) settings with the lowest mean cost over 9 seeds, plus the --top-model (3) best
   other settings by the random forest's prediction (fitted on everything; it averages over similar settings).
3. Check: every shortlisted setting with 11 new seeds (5000-5010) on the 5 tuning logs, with the pm4py metrics;
   ranked by mean cost.
4. Candidates: the --candidates (3) best of the check, written as version folders candidates/c1, c2, c3
   (best_parameters_bo.csv, settings.json) for the choice on the validation logs (tests/final/run_final_halving.py).
   The study folder's own best_parameters_bo.csv is written by that choice (until then: the check's best).
Budget with the defaults and 5 rounds: 100 + 33x2 + 11x6 = 232 (setting, seed) pairs in round 1, 81 + 27x2 + 9x6 =
189 in each later round: 988 pairs = 4,940 GTM runs (tune.py's 1000 trials = 5,000 runs).

Outputs (--out-dir, default tests/smac/results_halving_<space>):
    settings.csv           every setting: id, round, how it was proposed, values
    runs.csv               every tuning run (the cache: running the command again continues)
    normalization.json     each log's zero point and unit
    rounds.csv             per setting: seeds run, mean cost, the random forest's prediction
    check_runs.csv         the check's runs; check_summary.csv the shortlist's results
    candidates/c1..c3      the three best of the check as versions
    summary.md             rounds, zero points, shortlist, check, candidates, values at a range's edge

Usage (from the repository root):
    python tests/smac/tune_halving.py --space gnn_fixed
"""
import argparse
import json
import math
import os
import statistics
import sys
import time
import warnings

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import smac_common as S  # noqa: E402
import tune as T  # noqa: E402  (space files, keys, tasks, normalization, costs, check fields, edges)
C = S.C

ETA = 3
SETTING_FIELDS = ["id", "round", "source", "key"]


# ------------------------------------------------------------------------------------------------ the space
def decode(u, space):
    """A point of the unit cube -> a setting (values rounded to 6 significant digits, so keys are stable)."""
    out = {}
    for x, (n, (lo, hi, log)) in zip(u, space.items()):
        x = min(max(float(x), 0.0), 1.0)
        v = math.exp(math.log(lo) + x * (math.log(hi) - math.log(lo))) if log else lo + x * (hi - lo)
        out[n] = int(min(max(round(v), lo), hi)) if n in T.INT_NAMES else float(f"{v:.6g}")
    return out


def encode(params, space):
    """A setting -> its point of the unit cube (the random forest's features)."""
    u = []
    for n, (lo, hi, log) in space.items():
        v = float(params[n])
        u.append((math.log(v) - math.log(lo)) / (math.log(hi) - math.log(lo)) if log else (v - lo) / (hi - lo))
    return u


# ------------------------------------------------------------------------------------------------ runs
class Study:
    def __init__(self, args, space):
        self.args, self.space = args, space
        self.dir = args.out_dir
        self.runs_path = os.path.join(self.dir, "runs.csv")
        self.settings_path = os.path.join(self.dir, "settings.csv")
        self.norm_path = os.path.join(self.dir, "normalization.json")
        self.cache = {(r["key"], int(r["seed"]), r["log"]): r for r in C.read_csv(self.runs_path)}
        self.settings = []   # dicts: id, round, source, key, params
        for r in C.read_csv(self.settings_path):
            self.settings.append({"id": int(r["id"]), "round": int(r["round"]), "source": r["source"],
                                  "key": r["key"], "params": {n: (int(r[n]) if n in T.INT_NAMES else float(r[n]))
                                                             for n in space}})
        self.norm = json.load(open(self.norm_path)) if os.path.exists(self.norm_path) else None
        self.seeds = [args.seed_start + i for i in range(ETA ** (args.rungs - 1))]
        self.pool = None

    # ---- settings
    def add_round(self, rnd, proposals):
        rows = []
        for source, params in proposals:
            s = {"id": len(self.settings), "round": rnd, "source": source, "key": T.key_of(params), "params": params}
            self.settings.append(s)
            rows.append(dict(id=s["id"], round=rnd, source=source, key=s["key"], **params))
        C.append_rows(self.settings_path, SETTING_FIELDS + list(self.space), rows)

    def of_round(self, rnd):
        return [s for s in self.settings if s["round"] == rnd]

    # ---- running
    def run(self, todo, label):
        """Runs (setting, seed, log) triples that are not in runs.csv yet."""
        todo = [(s, seed, lg) for s, seed, lg in todo if (s["key"], seed, lg) not in self.cache]
        if not todo:
            return
        print(f"[{time.strftime('%H:%M:%S')}] {label}: {len(todo)} runs", flush=True)
        if self.pool is None:
            self.pool = S.Pool(self.args)
        tasks = []
        for s, seed, lg in todo:
            t = T.make_task(self.args, lg, s["params"], seed)
            t["setting"] = s
            tasks.append(t)
        n = 0
        while tasks or self.pool.running:
            while tasks and self.pool.has_room(tasks[0]):
                self.pool.submit(tasks.pop(0))
            for task, res in self.pool.wait_one():
                s = task["setting"]
                row = dict(res, key=s["key"], config_id=s["id"], seed=task["seed"], log=task["log"],
                           finished=time.strftime("%Y-%m-%d %H:%M:%S"), **s["params"],
                           **{k: task["params"][k] for k in ("elite_count", "random_count", "tournament_size")})
                C.append_rows(self.runs_path, T.run_fields(), [row])
                self.cache[(s["key"], task["seed"], task["log"])] = row
                n += 1
                if res.get("status") != "ok":
                    print(f"  run of setting {s['id']} on {task['log']} seed {task['seed']}: {res.get('status')} "
                          f"{res.get('error', '')}", flush=True)
        print(f"[{time.strftime('%H:%M:%S')}] {label}: done ({n} runs)", flush=True)

    def close(self):
        if self.pool is not None:
            self.pool.close()
            self.pool = None

    # ---- costs
    def seed_cost(self, s, seed):
        """Mean cost over the logs of one setting on one seed (None if a run is missing)."""
        rows = [self.cache.get((s["key"], seed, lg)) for lg in self.args.logs]
        if any(r is None for r in rows):
            return None
        return statistics.mean(T.run_cost(self.norm, lg, r) for lg, r in zip(self.args.logs, rows))

    def seeds_run(self, s):
        return [seed for seed in self.seeds if self.seed_cost(s, seed) is not None]

    def mean_cost(self, s, seeds=None):
        costs = [self.seed_cost(s, seed) for seed in (seeds if seeds is not None else self.seeds_run(s))]
        costs = [c for c in costs if c is not None]
        return statistics.mean(costs) if costs else None

    def observations(self, settings=None):
        """(unit-cube point, cost) of every finished (setting, seed)."""
        X, y = [], []
        for s in (settings if settings is not None else self.settings):
            for seed in self.seeds:
                c = self.seed_cost(s, seed)
                if c is not None:
                    X.append(encode(s["params"], self.space))
                    y.append(c)
        return X, y


# ------------------------------------------------------------------------------------------------ the model
def forest(X, y, seed):
    import numpy as np
    from sklearn.ensemble import RandomForestRegressor
    rf = RandomForestRegressor(n_estimators=300, min_samples_leaf=3, max_features=0.6, random_state=seed, n_jobs=1)
    rf.fit(np.array(X), np.array(y))
    return rf


def tree_predictions(rf, X):
    import numpy as np
    P = np.stack([t.predict(np.asarray(X)) for t in rf.estimators_])
    return P.mean(0), P.std(0)


def propose(study, rnd, n):
    """Two thirds by the random forest (lower confidence bound), one third at random."""
    import numpy as np
    args, space = study.args, study.space
    d = len(space)
    rng = np.random.default_rng(args.seed * 1000 + rnd)
    X, y = study.observations()
    rf = forest(X, y, seed=args.seed * 1000 + rnd)
    tried = np.array([encode(s["params"], space) for s in study.settings])
    mean_tried, _ = tree_predictions(rf, tried)
    best = tried[np.argsort(mean_tried)[:10]]
    cand = np.vstack([rng.random((20000, d))] +
                     [np.clip(b + rng.normal(0, 0.05, (200, d)), 0, 1) for b in best])
    mu, sd = tree_predictions(rf, cand)
    order = np.argsort(mu - args.kappa * sd, kind="stable")
    n_model = n - n // 3
    picked = []
    min_dist = args.min_distance * math.sqrt(d)
    for i in order:
        u = cand[i]
        if np.min(np.linalg.norm(tried - u, axis=1)) < min_dist:
            continue
        if picked and np.min(np.linalg.norm(np.array(picked) - u, axis=1)) < min_dist:
            continue
        picked.append(u)
        if len(picked) == n_model:
            break
    out = [("model", decode(u, space)) for u in picked]
    out += [("random", decode(u, space)) for u in rng.random((n - len(out), d))]
    return out


# ------------------------------------------------------------------------------------------------ the tuning
def tune(study, run=True):
    args = study.args
    sizes = [args.first] + [args.per_round] * (args.rounds - 1)
    for rnd, n in enumerate(sizes, start=1):
        settings = study.of_round(rnd)
        if not settings:
            if not run:
                break
            if rnd == 1:
                from scipy.stats import qmc
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    pts = qmc.Sobol(len(study.space), scramble=True, seed=args.seed).random(n)
                proposals = [("sobol", decode(u, study.space)) for u in pts]
            else:
                proposals = propose(study, rnd, n)
            study.add_round(rnd, proposals)
            settings = study.of_round(rnd)
        alive = settings
        for rung in range(args.rungs):
            seeds = study.seeds[:ETA ** rung]
            if run:
                study.run([(s, seed, lg) for s in alive for seed in seeds for lg in args.logs],
                          f"round {rnd}/{args.rounds}, {len(alive)} settings x {len(seeds)} seed(s)")
            if rnd == 1 and rung == 0 and study.norm is None:
                rows = [study.cache[(s["key"], seeds[0], lg)] for s in alive for lg in args.logs
                        if (s["key"], seeds[0], lg) in study.cache]
                if len(rows) < len(alive) * len(args.logs):
                    return False
                args.n_start = len(alive)
                study.norm = T.normalization(args, rows)
                with open(study.norm_path, "w") as fh:
                    json.dump(study.norm, fh, indent=1)
                print("zero points (unit): " + ", ".join(f"{lg} {v['zero']:.2f} ({v['unit']:.2f})"
                                                         for lg, v in study.norm["logs"].items()), flush=True)
            if any(study.mean_cost(s, seeds) is None for s in alive):
                return False   # not finished (only with run=False)
            if rung + 1 < args.rungs:
                ranked = sorted(alive, key=lambda s: (study.mean_cost(s, seeds), s["id"]))
                alive = ranked[:max(1, len(ranked) // ETA)]
        best = min(alive, key=lambda s: (study.mean_cost(s), s["id"]))
        print(f"round {rnd}: best setting {best['id']} ({best['source']}), mean cost {study.mean_cost(best):+.3f} over "
              f"{len(study.seeds_run(best))} seeds", flush=True)
    return len(study.settings) == sum(sizes) and all(
        study.mean_cost(s, study.seeds[:1]) is not None for s in study.settings)


def ranking(study):
    """Per setting: seeds, mean cost and the random forest's prediction (fitted on everything)."""
    X, y = study.observations()
    rf = forest(X, y, seed=study.args.seed)
    pred, sd = tree_predictions(rf, [encode(s["params"], study.space) for s in study.settings])
    rows = []
    for s, p, q in zip(study.settings, pred, sd):
        rows.append(dict(id=s["id"], round=s["round"], source=s["source"], seeds=len(study.seeds_run(s)),
                         mean_cost=round(study.mean_cost(s), 4) if study.mean_cost(s) is not None else "",
                         predicted=round(float(p), 4), predicted_sd=round(float(q), 4), key=s["key"], **s["params"]))
    return rows


def shortlist(study, rows):
    full = max(r["seeds"] for r in rows)
    by_seeds = sorted((r for r in rows if r["seeds"] == full), key=lambda r: (r["mean_cost"], r["id"]))
    short = [dict(r, why=f"mean over {full} seeds") for r in by_seeds[:study.args.top_seeds]]
    ids = {r["id"] for r in short}
    for r in sorted(rows, key=lambda r: (r["predicted"], r["id"])):
        if len(short) >= study.args.top_seeds + study.args.top_model:
            break
        if r["id"] not in ids:
            short.append(dict(r, why="random forest"))
            ids.add(r["id"])
    return short


def check(study, short, run=True):
    args = study.args
    path = os.path.join(study.dir, "check_runs.csv")
    seeds = list(range(T.CHECK_SEED_START, T.CHECK_SEED_START + args.check_seeds))
    done = {(r["key"], int(r["seed"]), r["log"]) for r in C.read_csv(path) if r["status"] in ("ok", "eval_timeout")}
    by_id = {s["id"]: s for s in study.settings}
    todo = []
    for r in short:
        s = by_id[r["id"]]
        for seed in seeds:
            for lg in args.logs:
                if (s["key"], seed, lg) not in done:
                    t = T.make_task(args, lg, s["params"], seed, metrics=not args.no_metrics)
                    t.update(key=s["key"], config_id=s["id"])
                    todo.append(t)
    if todo and run:
        print(f"[{time.strftime('%H:%M:%S')}] check: {len(todo)} runs ({len(short)} settings x {len(seeds)} new "
              f"seeds x {len(args.logs)} logs)", flush=True)
        if study.pool is None:
            study.pool = S.Pool(args)
        n = 0
        while todo or study.pool.running:
            while todo and study.pool.has_room(todo[0]):
                study.pool.submit(todo.pop(0))
            for task, res in study.pool.wait_one():
                n += 1
                C.append_rows(path, T.CHECK_FIELDS, [dict(res, key=task["key"], config_id=task["config_id"],
                                                          seed=task["seed"], log=task["log"],
                                                          finished=time.strftime("%Y-%m-%d %H:%M:%S"))])
                if n % 50 == 0:
                    print(f"  check: {n} runs done", flush=True)
    rows = C.read_csv(path)
    out = []
    for r in short:
        s = by_id[r["id"]]
        mine = {}
        for x in rows:   # the last row of a run counts
            if x["key"] == s["key"] and int(x["seed"]) in seeds:
                mine[(int(x["seed"]), x["log"])] = x
        costs = [T.run_cost(study.norm, lg, mine.get((seed, lg))) for seed in seeds for lg in args.logs]
        f1s = [float(x["f1"]) for x in mine.values() if x.get("f1") not in (None, "")]
        res = dict(id=s["id"], why=r["why"], seeds_tuning=r["seeds"], cost_tuning=r["mean_cost"],
                   predicted=r["predicted"], runs=len(mine), cost_check=round(statistics.mean(costs), 4),
                   mean_f1=round(statistics.mean(f1s), 4) if f1s else "",
                   consistency=round(sum(1 for f in f1s if f >= args.threshold) / (len(seeds) * len(args.logs)), 4)
                   if f1s else "")
        for lg in args.logs:
            sc = [float(x["score"]) for (sd_, l), x in mine.items() if l == lg and x.get("score") not in (None, "")]
            res[f"objective_{lg}"] = round(statistics.mean(sc), 3) if sc else ""
        res.update(S.as_best_parameters(s["params"], args.fixed))
        out.append(res)
    out.sort(key=lambda r: (r["cost_check"], r["id"]))
    T._write(os.path.join(study.dir, "check_summary.csv"), out)
    return out


def write_version(folder, study, row, note):
    """A version folder for run_validation.py / run_convergence.py."""
    os.makedirs(folder, exist_ok=True)
    cols = S.param_cols(study.args.fixed, list(study.space))
    T._write(os.path.join(folder, "best_parameters_bo.csv"), [{k: row[k] for k in cols}])
    with open(os.path.join(folder, "settings.json"), "w") as fh:
        json.dump({"tuner": "successive halving over seeds (tests/smac/tune_halving.py)", "logs": study.args.logs,
                   "n_trials": len(study.cache), "unit": "runs", "setting_id": row["id"], "note": note,
                   "space": study.args.space_name, "fixed": study.args.fixed}, fh, indent=1)


# ------------------------------------------------------------------------------------------------ outputs
def outputs(study, description, rows, checked):
    args = study.args
    T._write(os.path.join(study.dir, "rounds.csv"), rows)
    lines = [f"# Tuning by successive halving over seeds: space `{args.space_name}`", "", description, "",
             f"{len(study.settings)} settings in {args.rounds} rounds ({args.first} in round 1, {args.per_round} in "
             f"each later round: two thirds proposed by a random forest, one third at random); in each round the best "
             f"third of a step gets the next step's seeds ({', '.join(str(ETA ** k) for k in range(args.rungs))} seeds; "
             f"seeds {study.seeds[0]}-{study.seeds[-1]}, the same for every setting); {len(study.cache)} GTM runs. Cost of a run = (zero point - objective on "
             f"the full log) / unit, between -{args.cost_cap:g} and +{args.cost_cap:g}; a setting's cost on a seed = "
             f"the mean over the logs.", "",
             "| Hyperparameter | Range | Scale |", "|---|---|---|"]
    for n, (lo, hi, log) in study.space.items():
        lines.append(f"| {n} | {lo:g} - {hi:g} | {'log' if log else 'linear'} |")
    if args.fixed:
        lines += ["", "Fixed: " + ", ".join(f"{k} = {v}" for k, v in args.fixed.items())]
    if study.norm:
        lines += ["", "Zero points and units (round 1, first seed):", "",
                  "| Log | Runs | Best | Median (all) | Zero point | Unit |", "|---|---|---|---|---|---|"]
        for lg, v in study.norm["logs"].items():
            lines.append(f"| {lg} | {v['runs']} | {v['best']:.2f} | {v['median_all']:.2f} | {v['zero']:.2f} | "
                         f"{v['unit']:.2f} |")
    if rows:
        lines += ["", "## Rounds", "", f"| Round | Settings | Mean cost (first seed) | Best mean cost over {len(study.seeds)} "
                  f"seeds (setting) |", "|---|---|---|---|"]
        for rnd in sorted({r["round"] for r in rows}):
            rr = [r for r in rows if r["round"] == rnd]
            first = [study.seed_cost(s, study.seeds[0]) for s in study.of_round(rnd)]
            first = [c for c in first if c is not None]
            full = [r for r in rr if r["seeds"] == len(study.seeds)]
            b = min(full, key=lambda r: r["mean_cost"]) if full else None
            lines.append(f"| {rnd} | {len(rr)} | {statistics.mean(first):+.3f} | "
                         + (f"{b['mean_cost']:+.3f} ({b['id']}, {b['source']}) |" if b else "- |"))
    if checked:
        lines += ["", f"## Check: the shortlist with {args.check_seeds} new seeds "
                      f"({T.CHECK_SEED_START}-{T.CHECK_SEED_START + args.check_seeds - 1})", "",
                  "| Setting | Why on the list | Seeds (tuning) | Cost (tuning) | Predicted | Cost (check) | Mean F1 | "
                  "Consistency | " + " | ".join(args.logs) + " | |", "|" + "---|" * (9 + len(args.logs))]
        for i, r in enumerate(checked):
            mark = f"**c{i + 1}**" if i < args.candidates else ""
            lines.append(f"| {r['id']} | {r['why']} | {r['seeds_tuning']} | {r['cost_tuning']} | {r['predicted']:+.3f} "
                         f"| {r['cost_check']:+.3f} | {r['mean_f1']} | {r['consistency']} | "
                         + " | ".join(str(r[f'objective_{lg}']) for lg in args.logs) + f" | {mark} |")
        cols = S.param_cols(args.fixed, list(study.space))
        lines += ["", f"## Candidates for the choice on the validation logs (candidates/c1 ... c{args.candidates})", "",
                  "| Hyperparameter | " + " | ".join(f"c{i + 1} ({r['id']})" for i, r in
                                                      enumerate(checked[:args.candidates])) + " |",
                  "|---|" + "---|" * min(args.candidates, len(checked))]
        for k in cols:
            lines.append(f"| {k} | " + " | ".join(str(r[k]) for r in checked[:args.candidates]) + " |")
        by_id = {s["id"]: s for s in study.settings}
        for i, r in enumerate(checked[:args.candidates]):
            warn = T.edges(study.space, by_id[r["id"]]["params"])
            if warn:
                lines += ["", f"c{i + 1} at the edge of the space (within 5 % of the range): " + "; ".join(
                    f"{n} at the {side} edge ({edge:g})" + (" - narrower than what the code allows" if narrower else "")
                    for n, side, edge, narrower in warn)]
        chosen = os.path.join(study.dir, "choice.md")
        if os.path.exists(chosen):
            lines += ["", "## Choice on the validation logs", "", open(chosen, encoding="utf-8").read()]
    with open(os.path.join(study.dir, "summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


# ------------------------------------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description="Tuning by successive halving over seeds, with a model-based shortlist.")
    ap.add_argument("--space", default="gnn_fixed", help="a space file name (tests/smac/spaces/<name>.json) or path")
    ap.add_argument("--out-dir", default=None, help="default tests/smac/results_halving_<space>")
    ap.add_argument("--event-logs-dir", default=os.path.join(S.ROOT, "GNN", "GNN_training", "event_logs"))
    ap.add_argument("--logs", nargs="+", default=list(S.TUNING_LOGS))
    ap.add_argument("--rounds", type=int, default=5, help="rounds of successive halving (default 5)")
    ap.add_argument("--first", type=int, default=100, help="settings in round 1 (Sobol; default 100)")
    ap.add_argument("--per-round", type=int, default=81, help="settings in each later round (default 81)")
    ap.add_argument("--rungs", type=int, default=3, help="steps of a round: 1, 3, 9 seeds (default 3)")
    ap.add_argument("--seed-start", type=int, default=7000, help="the tuning's seeds (default 7000-7008)")
    ap.add_argument("--kappa", type=float, default=1.0, help="weight of the forest's spread in the proposals (1)")
    ap.add_argument("--min-distance", type=float, default=0.02,
                    help="smallest distance between proposals, per dimension of the unit cube (0.02)")
    ap.add_argument("--top-seeds", type=int, default=7, help="shortlist: best by mean over 9 seeds (default 7)")
    ap.add_argument("--top-model", type=int, default=3, help="shortlist: best others by the forest (default 3)")
    ap.add_argument("--candidates", type=int, default=3, help="best of the check written as versions (default 3)")
    ap.add_argument("--check-seeds", type=int, default=11, help="new seeds of the check (default 11: 5000-5010)")
    ap.add_argument("--threshold", type=float, default=0.85, help="F1 of a consistent run (default 0.85)")
    ap.add_argument("--cost-cap", type=float, default=3.0)
    ap.add_argument("--sd-floor", type=float, default=0.25)
    ap.add_argument("--eval-timeout", type=float, default=900, help="seconds per pm4py metric in the check (900)")
    ap.add_argument("--no-metrics", action="store_true", help="check without the pm4py metrics")
    ap.add_argument("--time-limit", type=float, default=60)
    ap.add_argument("--stagnation-limit", type=int, default=50)
    ap.add_argument("--seed", type=int, default=0, help="seed of the Sobol points, the forest and the proposals")
    ap.add_argument("--workers", type=int, default=0)
    ap.add_argument("--memory-gb", type=float, default=0)
    ap.add_argument("--memory-share", type=float, default=0.8)
    ap.add_argument("--mem-factor", type=float, default=35)
    ap.add_argument("--summary-only", action="store_true", help="only rebuild the outputs")
    args = ap.parse_args()
    try:
        import sklearn  # noqa: F401
        import scipy  # noqa: F401
    except ImportError:
        sys.exit("needs scikit-learn and scipy (pip install scikit-learn scipy)")
    path = args.space if args.space.endswith(".json") else os.path.join(HERE, "spaces", f"{args.space}.json")
    args.space_name = os.path.splitext(os.path.basename(path))[0]
    description, space, args.fixed = T.load_space(path)
    T.NAMES[:] = list(space)
    for lg in args.logs:
        folder, file = S.TUNING_LOGS[lg]
        if not os.path.exists(os.path.join(args.event_logs_dir, folder, file)):
            sys.exit(f"missing log {lg}: {os.path.join(args.event_logs_dir, folder, file)}")
    args.out_dir = os.path.abspath(args.out_dir or os.path.join(HERE, f"results_halving_{args.space_name}"))
    os.makedirs(args.out_dir, exist_ok=True)
    saved = os.path.join(args.out_dir, "space.json")
    this = {n: list(v) for n, v in space.items()}
    this.update(fixed=args.fixed, rounds=args.rounds, first=args.first, per_round=args.per_round, rungs=args.rungs,
                seed_start=args.seed_start, seed=args.seed)
    if os.path.exists(saved):
        if json.load(open(saved)) != this:
            sys.exit(f"the space or the rounds differ from this study's start ({saved}); use a new --out-dir")
    else:
        json.dump(this, open(saved, "w"), indent=1)
    args.n_start = args.first
    study = Study(args, space)
    t0 = time.time()
    try:
        finished = tune(study, run=not args.summary_only)
        rows = ranking(study) if study.norm else []
        checked = None
        if finished and rows:
            short = shortlist(study, rows)
            checked = check(study, short, run=not args.summary_only)
            for i, r in enumerate(checked[:args.candidates]):
                write_version(os.path.join(args.out_dir, "candidates", f"c{i + 1}"), study, r,
                              f"rank {i + 1} of the check (cost {r['cost_check']:+.3f})")
            if not os.path.exists(os.path.join(args.out_dir, "choice.md")):   # until the choice on validation
                write_version(args.out_dir, study, checked[0], "the check's best (not yet chosen on validation)")
        outputs(study, description, rows, checked)
    finally:
        study.close()
    print(f"\nDone in {(time.time() - t0) / 3600:.2f} hours: {args.out_dir}/summary.md", flush=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nStopped: run the same command again to continue (finished runs are kept).")
