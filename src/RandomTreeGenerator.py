import random
from src.EventLog import EventLog
from typing import List, Dict, Tuple, Set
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
    """The first population: each tree is discovered by the inductive miner on a random sample of
    `log_filtering` of the traces (plus a trace for every activity the sample misses)."""
    def __init__(self, log_filtering: float):
        self.log_filtering = log_filtering

    def generate_injection_model(self, eventlog: EventLog) -> ProcessTree:
        filtered_log = Filtering.filter_eventlog_random(eventlog, self.log_filtering, include_all_activities=True)
        pm4py_log = filtered_log.to_pm4py()

        # use pm4py to generate the process tree by inductive miner on the pm4py log
        process_tree = pm4py.discover_process_tree_inductive(pm4py_log)
        # convert pm4py process tree to our ProcessTree object
        process_tree = ProcessTree.from_pm4py(process_tree)

        return process_tree

    def generate_population(self, event_log: EventLog, n: int) -> List[ProcessTree]:
        """
        Generates a population of process trees by injecting noise into the event log.
        """
        trees = []
        for _ in range(n):
            tree = self.generate_injection_model(event_log)
            trees.append(tree)
        
        if len(trees) < n:
            generator = BottomUpRandomBinaryGenerator()
            unique_activities = event_log.unique_activities()

        while(len(trees) < n):
            tree = generator._generate_naive_binary_tree(unique_activities)
            trees.append(tree)

        population = Population(trees)
        return population
