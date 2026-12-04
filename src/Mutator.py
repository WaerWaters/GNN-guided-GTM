import random
import time
from typing import List
from src.ProcessTree import ProcessTree, Operator
from src.RandomTreeGenerator import BottomUpRandomBinaryGenerator
from src.EventLog import EventLog
from src.Population import Population
from src.gnn import actions as mutation_actions
from src.gnn.actions import Action
from src.gnn.chooser import RandomChooser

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
    return f"{form[0]}(" + ",".join([_form_text(k) for k in form[1]]) + ")"


def canonical(tree: ProcessTree) -> str:
    """A string that is equal for two trees exactly when they are the same model by the rules above."""
    return _form_text(_normal_form(tree))


class TournamentMutator:
    """Makes the populations of our version of GTM: the first one (first_population) and every next one
    (generate_new_population). Every population after the first is a set: no two trees have the same canonical
    form."""

    def __init__(self, elite_count: int, random_count: int, tournament_size: int, tournament_mutation_rate: float,
                 crossover_probability: float, chooser=None, recorder=None):
        """
        elite_count, random_count: the number of elite and of new random trees that start each new population
            (EliteCount and RandomCount; together at most the population size).
        tournament_size: the number of trees in a tournament (TournamentSize, 2 to the population size).
        tournament_mutation_rate: probability that a crossover child is mutated (MutationProbability); a child
            without crossover is always mutated.
        crossover_probability: probability that a child is the crossover of the two best trees of its tournament
            (CrossoverProbability); otherwise it is a mutation of the best of them.
        chooser: picks each mutation's type and node (src/gnn/chooser.py); default RandomChooser, GTM as before.
        recorder: an optional src.gnn.recorder.MutationRecorder that keeps every mutation (training data).
        """
        self.event_log = None
        self.elite_count = int(elite_count)
        self.random_count = int(random_count)
        self.tournament_size = int(tournament_size)
        self.tournament_mutation_rate = tournament_mutation_rate
        self.crossover_probability = crossover_probability
        self.chooser = chooser if chooser is not None else RandomChooser()
        self.recorder = recorder
        self.last_action = None  # the Action of the last mutate() call (node index only when recording)
        # counts over the whole run
        self.ours_stats = {"children": 0, "tournaments": 0, "rejected_same_as_parent": 0, "rejected_duplicate": 0,
                           "first_inductive": 0, "first_repeats": 0}

    def set_event_log(self, event_log: EventLog):
        self.event_log = event_log
        if hasattr(self.chooser, "set_log"):   # the GNN chooser: its model and the log's context, once per run
            self.chooser.set_log(event_log)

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
        Applies one mutation to a copy of the tree (the tree itself is not changed). The chooser picks the type and
        the node (and for an operator swap possibly the new operator); src/gnn/actions.py applies it:
        - operator swap: an operator node gets another operator type, its children shuffled;
        - subtree removal: a subtree is removed and its activities are put back as a new random subtree at a random
          place;
        - leaf addition: an activity leaf is moved to a random operator node;
        - loop addition: an activity leaf becomes a loop of the activity and tau.
        With the default random chooser this is GTM's random mutation, with the same random calls as before.
        """
        pt_copy = deep_copy_tree(process_tree)
        kind, node, operator, *detail = self.chooser.choose(pt_copy)
        index = pt_copy.get_all_nodes().index(node) if self.recorder is not None else None
        new_tree = mutation_actions.apply(pt_copy, kind, node, operator, self.event_log.unique_activities(),
                                          detail[0] if detail else None)
        self.last_action = Action(kind, index, node.operator if kind == 'operator_swap' else operator)
        return new_tree

    def mutate_with(self, process_tree: ProcessTree, kind: str, index: int, operator, detail=None) -> ProcessTree:
        """Applies a chosen mutation (type, node index in get_all_nodes(), new operator for a swap) to a copy of the
        tree; its secondary choices stay random (src/gnn/actions.py), unless a move or a removal comes with its
        detail (GNN v2b: target, position, shape; src/gnn/details.py)."""
        pt_copy = deep_copy_tree(process_tree)
        node = pt_copy.get_all_nodes()[index]
        new_tree = mutation_actions.apply(pt_copy, kind, node, operator, self.event_log.unique_activities(), detail)
        self.last_action = Action(kind, index, node.operator if kind == 'operator_swap' else operator)
        return new_tree

    def first_population(self, generator, event_log: EventLog, population_size: int) -> Population:
        """
        The first population: the inductive miner run population_size times, each time on a small random sample of
        `event_log` (generator.generate_tree; the filtered log L_f, see GeneticAlgorithm.run). The miner often gives
        the same model (canonical form) from different samples; such a repeat is kept as the same tree object as
        the first one, so each different tree is evaluated only once (Objective.evaluate_population skips trees
        whose objective is known). From the second generation on, every population is a set.
        ours_stats: first_inductive (different miner trees), first_repeats (repeats among its runs).
        """
        trees, first = [], {}
        for _ in range(population_size):
            tree = generator.generate_tree(event_log)
            text = canonical(tree)
            if text not in first:
                first[text] = tree
            trees.append(first[text])
        self.ours_stats["first_inductive"] += len(first)
        self.ours_stats["first_repeats"] += population_size - len(first)
        return Population(trees)

    def generate_new_population(self, old_population: Population, population_size: int,
                                deadline: float = None) -> Population:
        """
        One generation (the thesis' pseudo code):
          1. the new population starts with the elite_count best trees and random_count new random trees (together
             at most population_size); a tree that is the same model as one already added (same canonical form) is
             left out;
          2. the rest is filled by tournaments: tournament_size random trees of the old population give the two
             best as parents; with crossover_probability the child is their crossover, then mutated with
             tournament_mutation_rate; otherwise the child is a mutation of the best parent;
          3. a child that is the same model as the best parent or as a tree already in the new population is not
             added, and the next tournament is held.
        The generation ends when the population is full, or when time.time() reaches `deadline` (the run's time
        limit; on a log with very few activities the parents may not have enough different children to fill it).
        """
        old = old_population.get_population()
        if self.recorder is not None:
            self.recorder.on_generation()
        if hasattr(self.chooser, "new_generation"):
            self.chooser.new_generation()
        new_population = Population([])
        new_texts = set()

        def add(tree):
            text = canonical(tree)
            if text in new_texts:
                return False
            new_population.add_tree(tree)
            new_texts.add(text)
            return True

        n_elite = min(self.elite_count, population_size, len(old))
        n_random = min(self.random_count, population_size - n_elite)
        for tree in old_population.get_best_trees(n_elite):
            add(tree)
        for tree in self.random_creation(n_random):
            add(tree)

        k = min(max(self.tournament_size, 1), len(old))
        if getattr(self.chooser, "batched", False):
            self._fill_batched(old, new_population, new_texts, add, population_size, k, deadline)
            return new_population
        while len(new_population) < population_size and (deadline is None or time.time() < deadline):
            self.ours_stats["tournaments"] += 1
            sample = random.sample(old, k=k)
            best = sorted(sample, key=lambda tree: tree.get_fitness(), reverse=True)[:2]
            parent1, parent2 = best[0], best[-1]
            before = None  # the tree that was mutated, if any (for the recorder)
            if random.random() < self.crossover_probability:
                child = self.crossover(parent1, parent2)  # a new tree (copies of the parents)
                if random.random() < self.tournament_mutation_rate:
                    before = child
                    child = self.mutate(child)
            else:
                before = parent1
                child = self.mutate(parent1)  # a mutated copy
            text = canonical(child)
            if text == canonical(parent1):
                self.ours_stats["rejected_same_as_parent"] += 1
                outcome = "same_as_parent"
            elif text in new_texts:
                self.ours_stats["rejected_duplicate"] += 1
                outcome = "duplicate"
            else:
                add(child)
                self.ours_stats["children"] += 1
                outcome = "added"
            if self.recorder is not None and before is not None:
                self.recorder.record(before, self.last_action, child, before is not parent1, outcome, parent1)
        return new_population

    def _fill_batched(self, old, new_population, new_texts, add, population_size, k, deadline):
        """The tournament step of generate_new_population for a chooser that scores trees in batches (the GNN):
        in rounds, as many tournaments as there are free places, their crossovers, one call to the chooser for
        every tree to be mutated, then the mutations and the same checks as the one-at-a-time loop. Tournaments,
        crossovers and the checks are as before; only the order of the random draws differs."""
        while len(new_population) < population_size and (deadline is None or time.time() < deadline):
            plans = []   # (parent1, tree to mutate or None, crossover child or None)
            for _ in range(population_size - len(new_population)):
                self.ours_stats["tournaments"] += 1
                sample = random.sample(old, k=k)
                best = sorted(sample, key=lambda tree: tree.get_fitness(), reverse=True)[:2]
                parent1, parent2 = best[0], best[-1]
                if random.random() < self.crossover_probability:
                    child = self.crossover(parent1, parent2)
                    plans.append((parent1, child if random.random() < self.tournament_mutation_rate else None,
                                  child))
                else:
                    plans.append((parent1, parent1, None))
            to_mutate = [(i, plan) for i, plan in enumerate(plans) if plan[1] is not None]
            choices = self.chooser.choose_batch([p[1] for _, p in to_mutate],
                                                [p[0].get_fitness() for _, p in to_mutate],
                                                [p[1] is not p[0] for _, p in to_mutate]) if to_mutate else []
            chosen = {i: c for (i, _), c in zip(to_mutate, choices)}
            for i, (parent1, before, crossover_child) in enumerate(plans):
                if before is not None:
                    kind, index, operator, *detail = chosen[i]
                    child = self.mutate_with(before, kind, index, operator, detail[0] if detail else None)
                else:
                    child = crossover_child
                text = canonical(child)
                if text == canonical(parent1):
                    self.ours_stats["rejected_same_as_parent"] += 1
                    outcome = "same_as_parent"
                elif text in new_texts or len(new_population) >= population_size:
                    self.ours_stats["rejected_duplicate"] += 1
                    outcome = "duplicate"
                else:
                    add(child)
                    self.ours_stats["children"] += 1
                    outcome = "added"
                if self.recorder is not None and before is not None:
                    self.recorder.record(before, self.last_action, child, before is not parent1, outcome, parent1)


def deep_copy_tree(node: ProcessTree) -> 'ProcessTree':
    # Create root node
    new_node = ProcessTree(operator=node.operator, label=node.label)
    
    # Recursively copy each child and update the parent pointer.
    for child in node.children:
        new_child = deep_copy_tree(child)
        new_child.parent = new_node
        new_node.children.append(new_child)
    return new_node