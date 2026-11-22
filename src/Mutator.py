import random
from typing import List
from src.ProcessTree import ProcessTree, Operator
from src.RandomTreeGenerator import BottomUpRandomBinaryGenerator
from src.EventLog import EventLog
from src.Population import Population

# --------------------------------------------------------------------------- tree identity (canonical form)
# Two trees count as the same tree when they describe the same model, even if written differently:
#   - children of XOR, AND and OR are unordered:      AND(B,C)       == AND(C,B)
#   - the redo children of a loop are unordered:       O(A,B,C)       == O(A,C,B)   (the first child, "do", is fixed)
#   - nested SEQ / XOR / AND of the same kind merge:   SEQ(A,SEQ(B,C)) == SEQ(A,B,C)
#   - a SEQ / XOR / AND / OR with one child is that child: SEQ(B) == B
# The order of SEQ children and the do child of a loop do matter and are kept. The rules apply at every level of
# the tree (sub-operators included). Trees that are the same by these rules describe exactly the same behaviour
# (the same set of traces). Their objective is usually identical but not always: pm4py's tree-to-Petri-net
# conversion adds silent transitions depending on which child comes first or last, and the token replay picks
# between silent paths in an order-dependent way. On 500 random trees, a rewrite by one rule changed the
# objective in 1-5 % of cases, by 0.1-1.7 points. Here such trees count as the same model.
_UNORDERED = (Operator.XOR, Operator.PARALLEL, Operator.OR)
_MERGEABLE = (Operator.SEQUENCE, Operator.XOR, Operator.PARALLEL)


def _normal_form(node: ProcessTree):
    if node.operator is None:
        return ("leaf", node.label if node.label is not None else "tau")
    op = node.operator
    kids = [_normal_form(c) for c in node.children]
    if op in _MERGEABLE + (Operator.OR,) and len(kids) == 1:
        return kids[0]
    if op in _MERGEABLE:
        merged = []
        for k in kids:
            merged.extend(k[1] if k[0] == op else [k])
        kids = merged
    if op in _UNORDERED:
        kids = sorted(kids, key=_form_text)
    elif op == Operator.LOOP and len(kids) > 2:
        kids = kids[:1] + sorted(kids[1:], key=_form_text)
    return (op, kids)


def _form_text(form) -> str:
    if form[0] == "leaf":
        return form[1]
    return f"{form[0]}(" + ",".join(_form_text(k) for k in form[1]) + ")"


def canonical(tree: ProcessTree) -> str:
    """A string that is equal for two trees exactly when they are the same model by the rules above."""
    return _form_text(_normal_form(tree))


class TournamentMutator:
    """Makes the next population of our version of GTM (see generate_new_population)."""

    def __init__(self, random_creation_rate: float, elite_rate: float, tournament_size: float,
                 tournament_mutation_rate: float, crossover_probability: float, max_child_attempts: int = 100):
        """
        random_creation_rate, elite_rate: shares of the population size; int(rate * population size) random and
            elite trees start each new population.
        tournament_size: share of the population size; a tournament has int(tournament_size * population size) trees.
        tournament_mutation_rate: probability that an attempt at a child mutates it.
        crossover_probability: probability that a child is the crossover of the two best trees of its tournament;
            otherwise it is a copy of the best of them.
        max_child_attempts: the most attempts at a new child (default 100). If none of them gives a tree that is
            new, the last attempt is added anyway (a duplicate), so a generation always ends: without a limit the
            loop never ends when every mutation of the child already exists (small logs, few activities).
        """
        self.event_log = None
        self.random_creation_rate = random_creation_rate
        self.elite_rate = elite_rate
        self.tournament_size = tournament_size
        self.tournament_mutation_rate = tournament_mutation_rate
        self.crossover_probability = crossover_probability
        self.max_child_attempts = max(1, int(max_child_attempts))
        # number of children and of mutation attempts (all attempts, also rejected ones)
        self.ours_stats = {"children": 0, "attempts": 0, "max_attempts": 0, "rejected_same_as_parent": 0,
                           "rejected_duplicate": 0, "gave_up": 0}

    def set_event_log(self, event_log: EventLog):
        self.event_log = event_log

    def random_creation(self, num_new_trees: int) -> List[ProcessTree]:
        generator = BottomUpRandomBinaryGenerator()
        new_trees = generator.generate_population(self.event_log.unique_activities(), num_new_trees)
        return new_trees.get_population()

    def crossover(self, parent1: ProcessTree, parent2: ProcessTree) -> ProcessTree:
        """
        Performs subtree crossover between two process trees.
        
        Parameters:
            parent1 (ProcessTree): The first parent process tree.
            parent2 (ProcessTree): The second parent process tree.

        Returns:
            ProcessTree: A new process tree produced by the crossover operation, or a randomly
                     selected parent if no valid crossover was achieved.
        """
        # Create of copy of the parent trees
        parent1_copy = deep_copy_tree(parent1)
        parent2_copy = deep_copy_tree(parent2)
        
        # Randomly select crossover points
        subtree1 = random.choice(parent1_copy.get_all_operator_nodes())
        subtree2 = random.choice(parent2_copy.get_all_operator_nodes())
        
        # Try both orders of crossover replacements
        for candidate, swap_from, swap_to in [(parent1_copy, subtree1, subtree2), (parent2_copy, subtree2, subtree1)]:
            # Swap the subtree at the crossover point
            for node in candidate.get_all_operator_nodes():
                if swap_from in node.children:
                    idx = node.children.index(swap_from)
                    node.children[idx] = swap_to
                    node.children[idx].parent = node
            try:
                # Ensure that the tree is strictly valid
                candidate.remove_duplicate_activities()
                candidate.if_missing_insert_activities(self.event_log.unique_activities())
            except ValueError:
                continue   # remove_duplicate_activities raise an error, i.e. not possible to remove duplicate activities without breaking the tree
            
            if candidate.is_valid():
                return candidate
        
        # If no valid crossover point was found, return a random parent
        return deep_copy_tree(random.choice([parent1, parent2]))

    def mutate(self, process_tree: ProcessTree) -> ProcessTree:
        """
        Applies one random mutation to a copy of the tree (the tree itself is not changed):
        - operator swap: a random operator node gets another operator type;
        - subtree removal: a random subtree is removed and its activities are put back as a new random subtree
          at a random place;
        - leaf addition: a random activity leaf is moved to a random operator node;
        - loop addition: a random activity leaf becomes a loop of the activity and tau.
        """
        
        def operator_swap(tree: ProcessTree) -> ProcessTree:
            # Select a random node to perform swap
            nodes = tree.get_all_operator_nodes()
            swap_node = random.choice(nodes)
            
            non_tau_children, taus = [], []
            for child in swap_node.children:
                (taus if not child.label and not child.operator else non_tau_children).append(child)
            
            # Do operator swap according to the operator type
            curr_operator = swap_node.operator
 
            if len(non_tau_children) >= 2:
                if curr_operator == Operator.LOOP:
                    swap_node.operator = random.choice([Operator.SEQUENCE, Operator.XOR, Operator.PARALLEL])
                    for tau in taus:
                        swap_node.children.remove(tau)
                else:
                    swap_node.operator = random.choice([Operator.SEQUENCE, Operator.XOR, Operator.PARALLEL, Operator.LOOP])
                    
            elif len(non_tau_children) == 1:
                if curr_operator == Operator.LOOP:
                    swap_node.operator = random.choice([Operator.SEQUENCE, Operator.XOR])
                    for tau in taus:
                        swap_node.children.remove(tau)
                else:
                    if curr_operator == Operator.SEQUENCE:
                        swap_node.operator = Operator.XOR
                    else:
                        swap_node.operator = Operator.SEQUENCE
                                                        
            random.shuffle(swap_node.children)        
            
            return tree
                  
        def subtree_removal(tree: ProcessTree) -> ProcessTree:
            # Select a random operator node to remove
            node = random.choice(tree.get_all_operator_nodes())
            
            # Ensure that is not the root node
            if not node.parent:
                return tree
            
            # Attempt to remove subtree and obtain valid tree
            node.parent.children.remove(node)
            if not node.parent.is_valid():
                node.parent.children.append(node)
                return tree
            
            # After succesfully removing subtree, generate random tree containing all missing activities
            generator = BottomUpRandomBinaryGenerator()
            missing_activities = tree.get_missing_activities(self.event_log.unique_activities())
            new_sub_tree = generator.generate_population(missing_activities, n=1)[0]
            
            # Insert the new subtree into the tree
            insertion_node = random.choice(tree.get_all_operator_nodes())            
            insertion_node.add_child(new_sub_tree)
            
            return tree
        
        def leaf_addition(tree: ProcessTree) -> ProcessTree:
            activities = [node for node in tree.get_all_leaf_nodes() if node.label is not None]
            leaf = random.choice(activities)
            
            # Attempt to remove leaf without breaking structure
            leaf.parent.children.remove(leaf)
            if not leaf.parent.is_valid():
                leaf.parent.children.append(leaf)
                return tree
                
            # Find a random operator node to add the leaf to
            operator = random.choice(tree.get_all_operator_nodes())
            operator.add_child(leaf)

            return tree

        def loop_addition(tree: ProcessTree) -> ProcessTree:
            # Select a random leaf node
            leaves = [node for node in tree.get_all_leaf_nodes() if node.label is not None]
            new_loop = random.choice(leaves)
            
            # Replace the leaf node with a loop node
            activity = new_loop.label
            new_loop.label = None
            new_loop.operator = Operator.LOOP
            
            # Add tau node to new_loop
            tau = ProcessTree(parent=new_loop, operator=None, label=None)
            new_loop.add_child(tau)
            new_loop.add_child(ProcessTree(parent=new_loop, label=activity))
            random.shuffle(new_loop.children)
            
            return tree
        
        pt_copy = deep_copy_tree(process_tree)
        mutation_type = random.choice(['loop_addition', 'operator_swap', 'subtree_removal', 'leaf_addition'])

        if mutation_type == 'operator_swap':
            new_tree = operator_swap(pt_copy)
        elif mutation_type == 'subtree_removal':
            new_tree = subtree_removal(pt_copy)
        elif mutation_type == 'leaf_addition':
            new_tree = leaf_addition(pt_copy)
        elif mutation_type == 'loop_addition':
            new_tree = loop_addition(pt_copy)
            
        return new_tree

    def generate_new_population(self, old_population: Population) -> Population:
        """
        One generation (the thesis' pseudo code):
          1. the new population starts with the int(elite_rate * population size) best trees and
             int(random_creation_rate * population size) new random trees; a tree that is the same model as one
             already added (same canonical form) is left out;
          2. until the population is full: a tournament of int(tournament_size * population size) trees from the
             old population gives the two best as parents; with crossover_probability the child is their
             crossover, otherwise a copy of the best parent;
          3. repeat: with tournament_mutation_rate, one random mutation is applied to a copy of that child
             (every attempt starts again from the same child; without mutation the child itself is taken), until
             the result is not the same model as the best parent and not the same model as a tree already in the
             new population, or max_child_attempts attempts (default 100) were made; then the last attempt is added
             even though it is not new (counted in ours_stats["gave_up"]).
        """
        old = old_population.get_population()
        population_size = len(old)
        new_population = Population([])
        new_texts = set()

        def add(tree, force=False):
            text = canonical(tree)
            if text in new_texts and not force:
                return False
            new_population.add_tree(tree)
            new_texts.add(text)
            return True

        for tree in old_population.get_best_trees(int(self.elite_rate * population_size)):
            add(tree)
        for tree in self.random_creation(int(self.random_creation_rate * population_size)):
            add(tree)

        k = int(self.tournament_size * population_size)
        while len(new_population) < population_size:
            sample = random.sample(old, k=k)
            parent1, parent2 = sorted(sample, key=lambda tree: tree.get_fitness(), reverse=True)[:2]
            if random.random() < self.crossover_probability:
                child_crossover = self.crossover(parent1, parent2)
            else:
                child_crossover = deep_copy_tree(parent1)
            parent_text = canonical(parent1)
            attempts = 0
            while True:
                attempts += 1
                child = child_crossover
                if random.random() < self.tournament_mutation_rate:
                    child = self.mutate(child_crossover)  # a mutated copy; child_crossover stays as it is
                text = canonical(child)
                if text == parent_text:
                    self.ours_stats["rejected_same_as_parent"] += 1
                elif text in new_texts:
                    self.ours_stats["rejected_duplicate"] += 1
                else:
                    break
                if attempts >= self.max_child_attempts:  # no new tree found: add the last attempt anyway
                    self.ours_stats["gave_up"] += 1
                    break
            if child is parent1 or child is parent2:  # crossover can hand back a parent itself: add a copy
                child = deep_copy_tree(child)
            add(child, force=True)
            self.ours_stats["children"] += 1
            self.ours_stats["attempts"] += attempts
            self.ours_stats["max_attempts"] = max(self.ours_stats["max_attempts"], attempts)
        return new_population


def deep_copy_tree(node: ProcessTree) -> 'ProcessTree':
    # Create root node
    new_node = ProcessTree(operator=node.operator, label=node.label)
    
    # Recursively copy each child and update the parent pointer.
    for child in node.children:
        new_child = deep_copy_tree(child)
        new_child.parent = new_node
        new_node.children.append(new_child)
    return new_node