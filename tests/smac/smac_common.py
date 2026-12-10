"""What the tuning (tune_budget.py) needs from the earlier SMAC tunings: the tuning logs and how the search space's
shares become the code's counts. (The folder keeps its name from those tunings; tests/smac/results_lv_restricted is
the SMAC study that gave our GTM's setting, and the SMAC tuner itself, tests/smac/tune.py, is in the git history
before the cleanup of 10 Dec 2026.)"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
BO = os.path.join(ROOT, "tests", "bayesian_optimization")
sys.path.insert(0, BO)
sys.path.insert(0, ROOT)
import bo_common as C  # noqa: E402

# tuning logs: name -> (folder under the event-logs folder, file)
TUNING_LOGS = {
    "2013-cp": ("test", "BPI_Challenge_2013_closed_problems.xes"),
    "2012": ("test", "BPI_Challenge_2012.xes"),
    "Sepsis": ("test", "Sepsis Cases - Event Log.xes"),
    "BPIC14_f": ("bo_candidates", "BPIC14_f.xes"),
    "BPIC15_3f": ("bo_candidates", "BPIC15_3f.xes"),
}


def counts(p):
    """The hyperparameters of the code (counts) from search-space parameters. The three shares give the counts so
    that EliteCount + RandomCount <= PopulationSize and 2 <= TournamentSize <= PopulationSize always hold:
        EliteCount = round(elite_share * PopulationSize)
        RandomCount = round(random_share * (PopulationSize - EliteCount))
        TournamentSize = 2 + round(tournament_share * (PopulationSize - 2))"""
    ps = int(p["population_size"])
    elite = round(p["elite_share"] * ps)
    rand = round(p["random_share"] * (ps - elite))
    return dict(population_size=ps, elite_count=elite, random_count=rand,
                tournament_size=2 + round(p["tournament_share"] * (ps - 2)),
                tournament_mutation_rate=p["tournament_mutation_rate"],
                crossover_probability=p["crossover_probability"], log_filtering=p["log_filtering"],
                coverage=p["coverage"], min_support=p["min_support"], activity_floor=p["activity_floor"])
