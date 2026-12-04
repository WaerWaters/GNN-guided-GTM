"""The GTM paper's published code (package gtm_original, see README.md) run by the test scripts
(tests/validation/run_validation.py, tests/convergence/run_convergence.py), with GTM's random mutations or with the
GNN choosing them.

A version runs the original when its best_parameters_bo.csv has algorithm = original; its other columns are the
original's best_parameters.csv (random_creation_rate, elite_rate, population_size, generator, tournament_size,
tournament_rate, tournament_mutation_rate, log_filtering), plus our chooser columns for the GNN (chooser = gnn,
gnn_model, gnn_tau, gnn_eps, gnn_scope; src/utils.chooser_from_row).

    ga, hp = new_run(settings)                          # the original's GeneticAlgorithm and hyperparameters
    best = run_ga(ga, hp, our_event_log, time_limit=60, stagnation_limit=50)
    tree = to_our_tree(best)                            # scored with our Objective and pm4py, as every version

The run is the original's GeneticAlgorithm.run (its filter, first population, generations, stopping rule and
objective) on the same event log object (its traces are shared, not loaded twice). It runs in a thread with a big stack
(our call_with_big_stack): the original has no guard against deep trees; this changes nothing else.

With the GNN (GNNTournamentMutator) everything is the original's code except how a mutation is chosen: in each
generation the tournaments and their crossovers run first (as in the original), then one GNN call scores every child
that is to be mutated (each with probability tournament_mutation_rate, as in the original), and the chosen mutation
(type, node, operator for a swap) is applied with the original's mutation code to the chosen node; its secondary
choices stay random as in the original. The GNN sees the tournament's best parent's objective and crossover = True
(the original always does a crossover).
"""
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

ORIGINAL_KEYS = ["random_creation_rate", "elite_rate", "population_size", "generator", "tournament_size",
                 "tournament_rate", "tournament_mutation_rate", "log_filtering"]
# the original's objective (gtm_original/utils.load_hyperparameters_from_csv)
OBJECTIVE = {"simplicity": 10, "refined_simplicity": 10, "ftr_fitness": 50, "ftr_precision": 30}


def is_original(settings) -> bool:
    return str(settings.get("algorithm", "")).strip().lower() == "original"


# ------------------------------------------------------------------------------------------------ conversions
def to_original_log(el):
    """Our EventLog as the original's EventLog class (the same code in both; the traces are shared, not copied)."""
    from gtm_original.EventLog import EventLog
    log = EventLog.__new__(EventLog)
    log.__dict__.update(el.__dict__)
    return log


def to_our_tree(tree):
    """An original ProcessTree as ours (operators by their code), to score it like every other version."""
    from src.ProcessTree import ProcessTree, Operator

    def copy(node, parent):
        new = ProcessTree(operator=Operator(node.operator.value) if node.operator is not None else None,
                          label=node.label, parent=parent)
        new.children = [copy(child, new) for child in node.children]
        return new
    from src.GeneticAlgorithm import call_with_big_stack
    out = call_with_big_stack(copy, tree, None)
    out.set_fitness(tree.get_fitness())
    return out


# ------------------------------------------------------------------------------------------------ a run
def new_run(settings):
    """(the original's GeneticAlgorithm, its hyperparameters) for a version's settings."""
    from gtm_original.GeneticAlgorithm import GeneticAlgorithm
    from gtm_original.Objective import Objective
    from gtm_original.utils import convert_json_to_hyperparamters
    from src.utils import chooser_from_row
    hp = {k: float(settings[k]) for k in ("random_creation_rate", "elite_rate", "tournament_size", "tournament_rate",
                                         "tournament_mutation_rate")}
    hp["population_size"] = int(float(settings["population_size"]))
    hp["generator"] = settings.get("generator") or "InductiveNoiseInjectionGenerator"
    if hp["generator"] == "InductiveNoiseInjectionGenerator":
        hp["log_filtering"] = float(settings["log_filtering"])
    hp["objective"] = Objective(dict(OBJECTIVE))
    hp = convert_json_to_hyperparamters(hp)   # the rates scaled to sum to 1, the generator and the mutator
    chooser = chooser_from_row(settings)
    if chooser is not None:
        m = hp["mutator"]
        hp["mutator"] = GNNTournamentMutator(m.random_creation_rate, m.elite_rate, m.tournament_rate,
                                             m.tournament_size, m.tournament_mutation_rate, chooser)
    return GeneticAlgorithm("GTM"), hp


def run_ga(ga, hp, el, time_limit, stagnation_limit):
    """The original's GeneticAlgorithm.run on our event log `el` (its own filter, first population and loop); returns
    its best tree (an original ProcessTree)."""
    from src.GeneticAlgorithm import call_with_big_stack
    return call_with_big_stack(
        ga.run, eventlog=to_original_log(el), population_size=hp["population_size"], mutator=hp["mutator"],
        generator=hp["generator"], objective=hp["objective"], percentage_of_log=None, max_generations=None,
        min_fitness=None, stagnation_limit=stagnation_limit, time_limit=time_limit, export_monitor_path=None)


def variants_kept(hp):
    """The number of variants in the original's filtered log of the run."""
    log = getattr(hp["mutator"], "event_log", None)
    return len(log.traces) if log is not None else ""


# ------------------------------------------------------------------------------------------------ the GNN
def _mutator_base():
    from gtm_original.Mutator import TournamentMutator
    return TournamentMutator


class GNNTournamentMutator(_mutator_base()):
    """The original's TournamentMutator with the GNN choosing each mutation (see the module text)."""

    def __init__(self, random_creation_rate, elite_rate, tournament_rate, tournament_size, tournament_mutation_rate,
                 chooser):
        super().__init__(random_creation_rate=random_creation_rate, elite_rate=elite_rate,
                         tournament_rate=tournament_rate, tournament_size=tournament_size,
                         tournament_mutation_rate=tournament_mutation_rate)
        self.chooser = chooser

    def set_event_log(self, event_log):
        super().set_event_log(event_log)
        self.chooser.set_log(event_log)   # the model and the log's context, inside the run's clock

    def generate_new_population(self, old_population):
        from gtm_original.Population import Population
        new_population = Population([])
        population_size = len(old_population.get_population())

        # elite and random trees: the original's code
        elite_count = int(self.elite_rate * population_size)
        new_population.add_trees(old_population.get_best_trees(elite_count))
        random_count = int(self.random_creation_rate * population_size)
        new_population.add_trees(self.random_creation(random_count))

        # the tournaments and their crossovers (the original's code), then one GNN call for the children to mutate
        children, parent_objective, mutate = [], [], []
        for _ in range(int(self.tournament_rate * population_size)):
            random_sample = random.sample(old_population.get_population(),
                                          k=int(self.tournament_size * population_size))
            tree1, tree2 = sorted(random_sample, key=lambda tree: tree.get_fitness(), reverse=True)[:2]
            children.append(self.crossover(tree1, tree2))
            parent_objective.append(tree1.get_fitness())
            mutate.append(random.random() < self.tournament_mutation_rate)
        todo = [i for i, m in enumerate(mutate) if m]
        if todo:
            choices = self.chooser.choose_batch([children[i] for i in todo], [parent_objective[i] for i in todo],
                                                [True] * len(todo))
            for i, (kind, node, operator, *_) in zip(todo, choices):   # a GNN v2b detail is not used here
                children[i] = self.mutate_with(children[i], kind, node, operator)
        for child in children:
            new_population.add_tree(child)

        # the original's code
        if len(new_population) < population_size:
            new_population.add_trees(self.random_creation(population_size - len(new_population)))
        return new_population

    def mutate_with(self, process_tree, kind, index, operator):
        """The chosen mutation on a copy of the tree, with the original's mutation code (Mutator.mutation) applied to
        the chosen node instead of a random one."""
        from gtm_original.Mutator import deep_copy_tree
        from gtm_original.ProcessTree import Operator
        tree = deep_copy_tree(process_tree)
        node = tree.get_all_nodes()[index]
        op = Operator(operator.value) if operator is not None else None
        return apply(tree, kind, node, op, self.event_log.unique_activities())


def apply(tree, kind, node, operator, activities):
    """The original's four mutations (gtm_original/Mutator.Mutator.mutation's inner functions) on a given node; the
    operator of a swap is given (None: random, as the original)."""
    from gtm_original.ProcessTree import ProcessTree, Operator
    from gtm_original.RandomTreeGenerator import BottomUpRandomBinaryGenerator
    if kind == "operator_swap":
        swap_node = node
        non_tau_children, taus = [], []
        for child in swap_node.children:
            (taus if not child.label and not child.operator else non_tau_children).append(child)
        curr_operator = swap_node.operator
        if len(non_tau_children) >= 2:
            if curr_operator == Operator.LOOP:
                swap_node.operator = operator or random.choice([Operator.SEQUENCE, Operator.XOR, Operator.PARALLEL])
                for tau in taus:
                    swap_node.children.remove(tau)
            else:
                swap_node.operator = operator or random.choice(
                    [Operator.SEQUENCE, Operator.XOR, Operator.PARALLEL, Operator.LOOP])
        elif len(non_tau_children) == 1:
            if curr_operator == Operator.LOOP:
                swap_node.operator = operator or random.choice([Operator.SEQUENCE, Operator.XOR])
                for tau in taus:
                    swap_node.children.remove(tau)
            else:
                swap_node.operator = operator or (Operator.XOR if curr_operator == Operator.SEQUENCE
                                                  else Operator.SEQUENCE)
        random.shuffle(swap_node.children)
        return tree
    if kind == "subtree_removal":
        if not node.parent:
            return tree
        node.parent.children.remove(node)
        if not node.parent.is_valid():
            node.parent.children.append(node)
            return tree
        missing_activities = tree.get_missing_activities(activities)
        new_sub_tree = BottomUpRandomBinaryGenerator().generate_population(missing_activities, n=1)[0]
        random.choice(tree.get_all_operator_nodes()).add_child(new_sub_tree)
        return tree
    if kind == "leaf_addition":
        leaf = node
        leaf.parent.children.remove(leaf)
        if not leaf.parent.is_valid():
            leaf.parent.children.append(leaf)
            return tree
        random.choice(tree.get_all_operator_nodes()).add_child(leaf)
        return tree
    if kind == "loop_addition":
        new_loop = node
        activity = new_loop.label
        new_loop.label = None
        new_loop.operator = Operator.LOOP
        tau = ProcessTree(parent=new_loop, operator=None, label=None)
        new_loop.add_child(tau)
        new_loop.add_child(ProcessTree(parent=new_loop, label=activity))
        random.shuffle(new_loop.children)
        return tree
    raise ValueError(f"unknown mutation type {kind!r}")
