import random
from src.EventLog import EventLog
from typing import List
from src.ProcessTree import ProcessTree, Operator
from src.Population import Population
from src.Filtering import Filtering
import pm4py


class BottomUpRandomBinaryGenerator:
    """Random trees (the random trees of each generation and the subtrees of the subtree-removal mutation)."""

    def __init__(self):
        pass
    
    def _generate_naive_binary_tree(self, unique_activities: List[str]) -> ProcessTree:
        """
        Generates a random binary process tree using the given unique activities.
        
        The function works bottom-up by randomly pairing activities and assigning
        an operator from {SEQUENCE, XOR, PARALLEL, LOOP, OR}. The process continues until a
        single root node remains.
        """
        if not unique_activities:
            raise ValueError("The list of unique activities cannot be empty.")
            
        # Convert activities into leaf nodes
        nodes = [ProcessTree(label=activity) for activity in unique_activities]
        
        while len(nodes) > 1:
            random.shuffle(nodes)  # Shuffle to ensure randomness
            new_nodes = []
            
            for i in range(0, len(nodes) - 1, 2):
                operator = random.choice([Operator.SEQUENCE, Operator.XOR, Operator.PARALLEL, Operator.LOOP])
                parent = ProcessTree(operator=operator)
                parent.add_child(nodes[i])
                parent.add_child(nodes[i + 1])
                new_nodes.append(parent)
            
            # If odd number of nodes, pass the last one to the next round
            if len(nodes) % 2 == 1:
                new_nodes.append(nodes[-1])
            
            nodes = new_nodes  # Move up a level
        
        return nodes[0]  # Root of the tree

    def generate_population(self, unique_activities: List[str], n: int) -> Population:
        """
        Generates n unique random binary process trees using the given unique activities.
        """
        trees = []
        for _ in range(n):
            tree = self._generate_naive_binary_tree(unique_activities)
            trees.append(tree)

        population = Population(trees)
        return population
        
class InductiveNoiseInjectionGenerator:
    """Trees for the first population: the inductive miner on a random sample of `log_filtering` of the traces (at
    least one; plus a trace for every activity the sample misses). TournamentMutator.first_population calls it
    PopulationSize times.

    Faster with the same trees (9 Dec 2026; the miner was 94-97 % of a run's start-up): with the tuned sampling rate
    a sample is one random trace plus, for each activity it misses, the first trace of the log that has it, so the 41
    samples of a run hold only about 20-30 different ones. The miner's tree is kept per sample (the same traces in the
    same order) for the event log it came from: a repeat gets a new tree object from it, without running the miner
    again. The miner uses no random numbers, so the run's random draws are the same. And pm4py's miner uses
    fast_transitive_relations (installed on first use)."""
    def __init__(self, log_filtering: float):
        self.log_filtering = log_filtering
        self._log = None     # the event log the cached trees came from (kept, so its traces stay the same objects)
        self._trees = {}     # the sample's traces (activity sequences, in order) -> pm4py's process tree

    def generate_tree(self, eventlog: EventLog) -> ProcessTree:
        filtered_log = Filtering.filter_eventlog_random(eventlog, self.log_filtering, include_all_activities=True)
        if eventlog is not self._log:
            self._log, self._trees = eventlog, {}
        key = tuple(tuple(event.activity for event in trace.events) for trace in filtered_log.traces)
        process_tree = self._trees.get(key)
        if process_tree is None:
            install_fast_transitive_relations()
            # use pm4py to generate the process tree by inductive miner on the pm4py log
            process_tree = pm4py.discover_process_tree_inductive(filtered_log.to_pm4py())
            self._trees[key] = process_tree
        # convert pm4py process tree to our ProcessTree object (a new one each time)
        return ProcessTree.from_pm4py(process_tree)


def fast_transitive_relations(dfg):
    """pm4py.objects.dfg.util.get_transitive_relations without networkx: per activity the activities that can reach it
    and those it can reach (the activity itself left out, as networkx's ancestors / descendants do, also on a cycle).
    The same sets (tests/test_first_population.py); the inductive miner's sequence cut only tests membership and size.
    A plain search per activity and direction, about 3x faster than networkx's (on the miner's own graphs)."""
    from pm4py.objects.dfg import util as dfu
    alphabet = dfu.get_vertices(dfg)
    succ = {a: [] for a in alphabet}
    pred = {a: [] for a in alphabet}
    for a, b in dfg.graph:
        succ[a].append(b)
        pred[b].append(a)

    def reach(start, edges):
        seen, stack = {start}, [start]
        while stack:
            for n in edges[stack.pop()]:
                if n not in seen:
                    seen.add(n)
                    stack.append(n)
        seen.discard(start)
        return seen
    return {a: reach(a, pred) for a in alphabet}, {a: reach(a, succ) for a in alphabet}


_INSTALLED = []   # pm4py's own function, once replaced


def install_fast_transitive_relations():
    """Makes pm4py's inductive miner use fast_transitive_relations (once per process)."""
    if not _INSTALLED:
        from pm4py.objects.dfg import util as dfu
        _INSTALLED.append(dfu.get_transitive_relations)
        dfu.get_transitive_relations = fast_transitive_relations
