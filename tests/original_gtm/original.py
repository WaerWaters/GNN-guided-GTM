"""The GTM paper's published code (package gtm_original, see README.md) run by the test scripts
(tests/validation/run_validation.py, tests/convergence/run_convergence.py), with GTM's random mutations or with the
GNN choosing them.

A version runs the original when its best_parameters_bo.csv has algorithm = original; its other columns are the
original's best_parameters.csv (random_creation_rate, elite_rate, population_size, generator, tournament_size,
tournament_rate, tournament_mutation_rate, log_filtering), plus our chooser columns for the GNN (chooser = gnn,
gnn_model, gnn_tau, gnn_eps, the gnn_detail_* columns; src/utils.chooser_from_row) and for GNN v3
mutation_count, gnn_step_model and gnn_step_detail_model (src/utils.step_chooser_from_row).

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

GNN v3's parts work the same way (columns as in our versions, src/utils):
    gnn_detail_model        a move or a removal comes with its chosen details (target, position, shape;
                            src/gnn/details.py), applied by apply_detail with the original's validity rule (the source's
                            parent must stay valid by the original's is_valid, otherwise the tree stays as it was)
    mutation_count          a mutated child gets k mutations in a row (src/MutationCount.py), each step one GNN call
                            for every child that needs another one
    gnn_step_model,         the chooser of the second and later mutations (GNN v3d)
    gnn_step_detail_model
The final choice on the full log (final_selection) is part of our GTM, not of the GNN, and is not used here: the
original returns its best tree on its filtered log, as published.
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
    from src.utils import chooser_from_row, step_chooser_from_row
    from src.MutationCount import MutationCount
    hp = {k: float(settings[k]) for k in ("random_creation_rate", "elite_rate", "tournament_size", "tournament_rate",
                                         "tournament_mutation_rate")}
    hp["population_size"] = int(float(settings["population_size"]))
    hp["generator"] = settings.get("generator") or "InductiveNoiseInjectionGenerator"
    if hp["generator"] == "InductiveNoiseInjectionGenerator":
        hp["log_filtering"] = float(settings["log_filtering"])
    hp["objective"] = Objective(dict(OBJECTIVE))
    hp = convert_json_to_hyperparamters(hp)   # the rates scaled to sum to 1, the generator and the mutator
    chooser = chooser_from_row(settings)
    count = MutationCount.from_setting(settings.get("mutation_count"))
    step = step_chooser_from_row(settings)
    if chooser is None and (count is not None or step is not None):
        raise ValueError("mutation_count and gnn_step_model need the GNN chooser in the original")
    if chooser is not None:
        m = hp["mutator"]
        hp["mutator"] = GNNTournamentMutator(m.random_creation_rate, m.elite_rate, m.tournament_rate,
                                             m.tournament_size, m.tournament_mutation_rate, chooser,
                                             mutation_count=count, step_chooser=step)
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
                 chooser, mutation_count=None, step_chooser=None):
        super().__init__(random_creation_rate=random_creation_rate, elite_rate=elite_rate,
                         tournament_rate=tournament_rate, tournament_size=tournament_size,
                         tournament_mutation_rate=tournament_mutation_rate)
        if step_chooser is not None and mutation_count is None:
            raise ValueError("a step chooser chooses a child's second and later mutations: it needs a mutation count")
        self.chooser = chooser
        self.mutation_count = mutation_count   # src/MutationCount.py (GNN v3c); None: one mutation per child
        self.step_chooser = step_chooser       # GNN v3d; None: the chooser chooses every step

    def set_event_log(self, event_log):
        super().set_event_log(event_log)
        self.chooser.set_log(event_log)   # the model and the log's context, inside the run's clock
        if self.step_chooser is not None:
            self.step_chooser.set_log(event_log)
        if self.mutation_count is not None:   # a new run
            self.mutation_count.reset()

    def gnn_summary(self) -> dict:
        """The GNN's statistics of the run, both choosers added up (our TournamentMutator.gnn_summary)."""
        from src.Mutator import TournamentMutator as Ours
        return Ours.gnn_summary(self)

    def generate_new_population(self, old_population):
        from gtm_original.Population import Population
        new_population = Population([])
        population_size = len(old_population.get_population())
        self.chooser.new_generation()
        if self.step_chooser is not None:
            self.step_chooser.new_generation()
        if self.mutation_count is not None:   # the last generation's children are evaluated by now
            self.mutation_count.new_generation()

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
            self._mutate_children(children, parent_objective, todo)
        for child in children:
            new_population.add_tree(child)

        # the original's code
        if len(new_population) < population_size:
            new_population.add_trees(self.random_creation(population_size - len(new_population)))
        return new_population

    def _mutate_children(self, children, parent_objective, todo):
        """The children at the positions `todo` get their mutations (in place in `children`): the first chosen by the
        chooser in one call; with a mutation count, step by step the next one for every child that needs more, chosen
        in one call per step by the step chooser (else the chooser) on the trees so far, as our
        TournamentMutator._more_mutations. Every tree is a crossover child (crossover = True)."""
        choices = self.chooser.choose_batch([children[i] for i in todo], [parent_objective[i] for i in todo],
                                            [True] * len(todo))
        for i, (kind, node, operator, *detail) in zip(todo, choices):
            children[i] = self.mutate_with(children[i], kind, node, operator, detail[0] if detail else None)
        if self.mutation_count is None:
            return
        ks = {i: self.mutation_count.draw() for i in todo}
        chooser = self.step_chooser if self.step_chooser is not None else self.chooser
        step = 1
        while True:
            more = [i for i in todo if ks[i] > step]
            if not more:
                break
            choices = chooser.choose_batch([children[i] for i in more], [parent_objective[i] for i in more],
                                           [True] * len(more))
            for i, (kind, node, operator, *detail) in zip(more, choices):
                children[i] = self.mutate_with(children[i], kind, node, operator, detail[0] if detail else None)
            step += 1
        for i in todo:   # every child joins the population in the original (duplicates allowed)
            self.mutation_count.track(children[i], ks[i], parent_objective[i])

    def mutate_with(self, process_tree, kind, index, operator, detail=None):
        """The chosen mutation on a copy of the tree, with the original's mutation code (Mutator.mutation) applied to
        the chosen node instead of a random one; a move or a removal with a detail (GNN v2b) goes where the detail
        says (apply_detail)."""
        from gtm_original.Mutator import deep_copy_tree
        from gtm_original.ProcessTree import Operator
        tree = deep_copy_tree(process_tree)
        node = tree.get_all_nodes()[index]
        if detail is not None and kind in ("subtree_removal", "leaf_addition"):
            return apply_detail(tree, kind, node, detail)
        op = Operator(operator.value) if operator is not None else None
        return apply(tree, kind, node, op, self.event_log.unique_activities())


def apply_detail(tree, kind, node, detail):
    """A move or a removal with chosen details (src/gnn/actions.apply_detail) on an original tree, in place: detail =
    (target, position, shape), target = a pre-order index of the tree before the mutation, position = among the
    target's children once the node has left, shape = an index into src/gnn/details.SHAPES. As in the original's move
    and removal, the node leaves its parent only if the parent stays valid by the original's is_valid (otherwise it is
    put back at the end, as the original does, and nothing else changes)."""
    from gtm_original.ProcessTree import ProcessTree, Operator
    from src.gnn.details import SHAPES
    target_index, position, shape = detail
    target = tree.get_all_nodes()[target_index]
    parent = node.parent
    if parent is None:
        return tree
    parent.children.remove(node)
    if not parent.is_valid():
        parent.children.append(node)
        return tree
    name = SHAPES[shape]
    new = node
    if kind == "subtree_removal" and name != "subtree":
        labels = [leaf.label for leaf in node.get_all_nodes() if leaf.operator is None and leaf.label is not None]
        remaining = {leaf.label for leaf in tree.get_all_nodes() if leaf.operator is None and leaf.label is not None}
        missing = [a for a in labels if a not in remaining]
        if missing:
            if name == "leaf" or len(missing) == 1:
                new = ProcessTree(label=missing[0])
            else:
                new = ProcessTree(operator={"seq": Operator.SEQUENCE, "xor": Operator.XOR,
                                            "and": Operator.PARALLEL}[name])
                for a in missing:
                    new.add_child(ProcessTree(label=a))
    target.children.insert(position, new)
    new.parent = target
    return tree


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
