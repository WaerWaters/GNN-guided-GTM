"""GTM's four mutation types, split into a choice (which type, which node, for an operator swap which operator) and
its application. The choice is made by a chooser (src/gnn/chooser.py): the random chooser makes today's random
choices in today's order, so GTM's results do not change; the GNN chooser (later) picks from allowed_actions.

The four types (as in the GTM paper's code):
    operator_swap     an operator node gets another operator type; its children are shuffled
    subtree_removal   a non-root operator subtree is removed; its activities come back as a new random subtree at a
                      random operator node
    leaf_addition     an activity leaf moves to a random operator node
    loop_addition     an activity leaf becomes a loop of the activity and tau (in random order)

A node is addressed by its index in tree.get_all_nodes() (pre-order), which is the same in a tree and its copy.
"""
import random
from dataclasses import dataclass
from typing import List, Optional

from src.ProcessTree import ProcessTree, Operator
from src.RandomTreeGenerator import BottomUpRandomBinaryGenerator

# the order of today's random.choice over the types (Mutator.mutate); kept so the random chooser draws the same
MUTATION_TYPES = ('loop_addition', 'operator_swap', 'subtree_removal', 'leaf_addition')


@dataclass(frozen=True)
class Action:
    """One mutation: its type, the index of its node in get_all_nodes(), and for an operator swap the new operator
    (None: chosen at random, as GTM does)."""
    kind: str
    node: int
    operator: Optional[Operator] = None


def is_tau(node: ProcessTree) -> bool:
    """A silent leaf (GTM's test: no label and no operator)."""
    return not node.label and not node.operator


def activity_leaves(tree: ProcessTree) -> List[ProcessTree]:
    """The activity leaves in today's order (Mutator's random choices draw from this list)."""
    return [node for node in tree.get_all_leaf_nodes() if node.label is not None]


def candidates(tree: ProcessTree, kind: str) -> List[ProcessTree]:
    """The nodes today's random choice draws from for a mutation type (the same lists, in the same order)."""
    if kind in ('operator_swap', 'subtree_removal'):
        return tree.get_all_operator_nodes()
    if kind in ('leaf_addition', 'loop_addition'):
        return activity_leaves(tree)
    raise ValueError(f"unknown mutation type {kind!r}")


def swap_targets(node: ProcessTree) -> List[Operator]:
    """The operators an operator swap can give this node (today's rules; the node's own operator left out)."""
    non_tau = sum(1 for child in node.children if not is_tau(child))
    current = node.operator
    if non_tau >= 2:
        options = ([Operator.SEQUENCE, Operator.XOR, Operator.PARALLEL] if current == Operator.LOOP
                   else [Operator.SEQUENCE, Operator.XOR, Operator.PARALLEL, Operator.LOOP])
    elif non_tau == 1:
        if current == Operator.LOOP:
            options = [Operator.SEQUENCE, Operator.XOR]
        else:
            options = [Operator.XOR] if current == Operator.SEQUENCE else [Operator.SEQUENCE]
    else:
        options = []
    return [op for op in options if op != current]


def _removable(node: ProcessTree) -> bool:
    """Whether removing the node leaves its parent valid (the node is put back)."""
    parent = node.parent
    if parent is None:
        return False
    index = parent.children.index(node)
    parent.children.remove(node)
    ok = parent.is_valid()
    parent.children.insert(index, node)
    return ok


def allowed_actions(tree: ProcessTree) -> List[Action]:
    """Every action that changes the tree (for the GNN chooser): a swap to each other allowed operator of every
    operator node, the removal of every non-root operator subtree whose parent stays valid, and a move and a loop for
    every activity leaf (a move only when its parent stays valid)."""
    nodes = tree.get_all_nodes()
    index = {id(node): i for i, node in enumerate(nodes)}
    actions = []
    for node in tree.get_all_operator_nodes():
        i = index[id(node)]
        actions.extend(Action('operator_swap', i, op) for op in swap_targets(node))
        if _removable(node):
            actions.append(Action('subtree_removal', i))
    for leaf in activity_leaves(tree):
        i = index[id(leaf)]
        if _removable(leaf):
            actions.append(Action('leaf_addition', i))
        actions.append(Action('loop_addition', i))
    return actions


# --------------------------------------------------------------------------- applying a mutation (in place)
def operator_swap(tree: ProcessTree, swap_node: ProcessTree, operator: Optional[Operator] = None) -> ProcessTree:
    non_tau_children, taus = [], []
    for child in swap_node.children:
        (taus if is_tau(child) else non_tau_children).append(child)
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
            swap_node.operator = operator or (Operator.XOR if curr_operator == Operator.SEQUENCE else Operator.SEQUENCE)
    random.shuffle(swap_node.children)
    return tree


def subtree_removal(tree: ProcessTree, node: ProcessTree, activities: List[str]) -> ProcessTree:
    if not node.parent:  # the root
        return tree
    node.parent.children.remove(node)
    if not node.parent.is_valid():
        node.parent.children.append(node)
        return tree
    missing = tree.get_missing_activities(activities)
    new_sub_tree = BottomUpRandomBinaryGenerator().generate_population(missing, n=1)[0]
    random.choice(tree.get_all_operator_nodes()).add_child(new_sub_tree)
    return tree


def leaf_addition(tree: ProcessTree, leaf: ProcessTree) -> ProcessTree:
    leaf.parent.children.remove(leaf)
    if not leaf.parent.is_valid():
        leaf.parent.children.append(leaf)
        return tree
    random.choice(tree.get_all_operator_nodes()).add_child(leaf)
    return tree


def loop_addition(tree: ProcessTree, leaf: ProcessTree) -> ProcessTree:
    activity = leaf.label
    leaf.label = None
    leaf.operator = Operator.LOOP
    tau = ProcessTree(parent=leaf, operator=None, label=None)
    leaf.add_child(tau)
    leaf.add_child(ProcessTree(parent=leaf, label=activity))
    random.shuffle(leaf.children)
    return tree


def apply(tree: ProcessTree, kind: str, node: ProcessTree, operator: Optional[Operator], activities: List[str]):
    """Applies one mutation to `tree` in place (the node belongs to it) and returns the tree; the secondary choices
    (child order, move target, the new random subtree and where it goes) stay random."""
    if kind == 'operator_swap':
        return operator_swap(tree, node, operator)
    if kind == 'subtree_removal':
        return subtree_removal(tree, node, activities)
    if kind == 'leaf_addition':
        return leaf_addition(tree, node)
    if kind == 'loop_addition':
        return loop_addition(tree, node)
    raise ValueError(f"unknown mutation type {kind!r}")
