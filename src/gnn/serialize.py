"""Process trees as compact JSON-ready values, for recordings: an operator node is [operator, child, child, ...] with
the operator's code (SEQ, XOR, AND, O, OR, <>), an activity leaf is the index of its activity in a list kept beside
the recording, and a tau leaf is null. Activity names never appear inside a tree, so names with commas or brackets are
safe, and a run's activity list is stored once."""
from typing import Dict, List

from src.ProcessTree import ProcessTree, Operator


def tree_to_value(tree: ProcessTree, activity_index: Dict[str, int]):
    if tree.operator is None:
        return None if tree.label is None else activity_index[tree.label]
    return [tree.operator.value] + [tree_to_value(child, activity_index) for child in tree.children]


def value_to_tree(value, activities: List[str], parent: ProcessTree = None) -> ProcessTree:
    if value is None:
        return ProcessTree(parent=parent)
    if isinstance(value, int):
        return ProcessTree(label=activities[value], parent=parent)
    node = ProcessTree(operator=Operator(value[0]), parent=parent)
    for child in value[1:]:
        node.children.append(value_to_tree(child, activities, node))
    return node
