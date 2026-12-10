"""A process tree straight to the replay's Petri net and the two simplicity terms, without pm4py.

The objective's usual path (src/Objective.fitness) turns a tree into a pm4py process tree, pm4py's Petri net
(pm4py.objects.conversion.process_tree.variants.to_petri_net: the construction, pm4py's simple reduction of silent
transitions and the removal of dangling places), then our PetriNet (src/PetriNet.from_pm4py, a deep copy) and the
replay's net, and computes pm4py's arc-degree simplicity on pm4py's net. About a quarter to a half of an evaluation's
time is that Python conversion (the rest is the C++ replay).

net_parts(tree) builds the same Petri net with plain lists: the same construction step by step (the same places,
silent transitions and arcs, duplicate arcs included, and the same place names), the same reduction rules and the
same removal of dangling places; then the replay's net, the number of places (refined simplicity) and the arc-degree
simplicity. The only difference is the order of places, transitions and arcs: pm4py keeps them in sets hashed by
memory address, so its order (and the order in which its reduction meets the transitions) changes from one call to
the next anyway; the replay's scores do not depend on it (measured: 0 differences in 8,367 evaluations with shuffled
orders and tau numbers, 6 Dec 2026). The scores are the same as the usual path's to the last bit (tests/test_tree_net.py,
and GTM_EVAL_CHECK=1 compares both paths on every evaluation of a run).

Written against pm4py 2.7.23.10-12 (the conversion and reduction code of both are the same); PM4PY_SOURCES names the
functions it follows, so a different pm4py can be checked (tests/test_tree_net.py).
"""
import FastTokenBasedReplay

from src.ProcessTree import Operator

PM4PY_SOURCES = ("pm4py.objects.conversion.process_tree.variants.to_petri_net.apply",
                 "pm4py.objects.petri_net.utils.reduction.apply_simple_reduction")


class Unsupported(Exception):
    """A net this module does not reproduce (the caller uses the usual path)."""


class _Net:
    """A Petri net in lists: places and transitions by index, arcs by index with their two ends; removed items stay
    in the lists, marked dead (as pm4py's sets lose them)."""
    __slots__ = ("p_name", "p_alive", "p_in", "p_out", "t_label", "t_alive", "t_in", "t_out", "a_src", "a_dst",
                 "a_alive", "count")

    def __init__(self):
        self.p_name, self.p_alive, self.p_in, self.p_out = [], [], [], []
        self.t_label, self.t_alive, self.t_in, self.t_out = [], [], [], []
        self.a_src, self.a_dst, self.a_alive = [], [], []   # a_src / a_dst: ("p", i) or ("t", i) as ints: see below
        self.count = 0   # pm4py's place counter (names p_1, p_2, ...)

    # places are encoded as i >= 0, transitions as -(i + 1) in a_src / a_dst
    def new_place(self):
        self.count += 1
        self.p_name.append("p_" + str(self.count))
        self.p_alive.append(True)
        self.p_in.append([])
        self.p_out.append([])
        return len(self.p_name) - 1

    def new_trans(self, label=None):
        self.t_label.append(label)
        self.t_alive.append(True)
        self.t_in.append([])
        self.t_out.append([])
        return len(self.t_label) - 1

    def arc_pt(self, p, t):
        a = len(self.a_src)
        self.a_src.append(p)
        self.a_dst.append(-t - 1)
        self.a_alive.append(True)
        self.p_out[p].append(a)
        self.t_in[t].append(a)

    def arc_tp(self, t, p):
        a = len(self.a_src)
        self.a_src.append(-t - 1)
        self.a_dst.append(p)
        self.a_alive.append(True)
        self.t_out[t].append(a)
        self.p_in[p].append(a)

    def remove_trans(self, t):   # pm4py's remove_transition
        if not self.t_alive[t]:
            return
        for a in self.t_in[t]:
            self.p_out[self.a_src[a]].remove(a)
            self.a_alive[a] = False
        for a in self.t_out[t]:
            self.p_in[self.a_dst[a]].remove(a)
            self.a_alive[a] = False
        self.t_in[t] = []
        self.t_out[t] = []
        self.t_alive[t] = False

    def remove_place(self, p):   # pm4py's remove_place
        if not self.p_alive[p]:
            return
        for a in self.p_in[p]:
            self.t_out[-self.a_src[a] - 1].remove(a)
            self.a_alive[a] = False
        for a in self.p_out[p]:
            self.t_in[-self.a_dst[a] - 1].remove(a)
            self.a_alive[a] = False
        self.p_in[p] = []
        self.p_out[p] = []
        self.p_alive[p] = False


# ---------------------------------------------------------------- pm4py's construction (to_petri_net.py)

def _first_terminal_count(tree):   # len(get_first_terminal_child_transitions(tree))
    while tree.children:
        c = tree.children[0]
        if c.operator is not None:
            tree = c
            continue
        return len(c.children) if c.children else 1
    return 0


def _last_terminal_count(tree):
    while tree.children:
        c = tree.children[-1]
        if c.operator is not None:
            tree = c
            continue
        return len(c.children) if c.children else 1
    return 0


def _loop_to_first_operator(tree):   # check_loop_to_first_operator
    if tree.operator == Operator.LOOP:
        return True
    if tree.children:
        if tree.children[0].operator == Operator.LOOP:
            return True
        return _loop_to_first_operator(tree.children[0])
    return tree.operator == Operator.LOOP


def _loop_to_last_operator(tree):
    if tree.operator == Operator.LOOP:
        return True
    if tree.children:
        if tree.children[-1].operator == Operator.LOOP:
            return True
        return _loop_to_last_operator(tree.children[-1])
    return tree.operator == Operator.LOOP


def _terminal_loop(tree):   # check_terminal_loop
    if tree.children:
        if tree.children[-1].operator:
            if tree.children[-1].operator == Operator.LOOP:
                return True
            return _terminal_loop(tree.children[-1])
    return False


def _initial_loop(tree):   # check_initial_loop (pm4py recurses into check_terminal_loop)
    if tree.children:
        if tree.children[0].operator:
            if tree.children[0].operator == Operator.LOOP:
                return True
            return _terminal_loop(tree.children[0])
    return False


def _tau_at_initial(tree):
    return (_initial_loop(tree) or _first_terminal_count(tree) > 1 or _loop_to_first_operator(tree)
            or tree.operator in (Operator.XOR, Operator.PARALLEL))


def _tau_at_final(tree):
    return (_terminal_loop(tree) or _last_terminal_count(tree) > 1 or _loop_to_last_operator(tree)
            or tree.operator in (Operator.XOR, Operator.PARALLEL))


_TAU_LEAF = object()   # the silent leaf pm4py adds as a loop's exit (ProcessTree())


def _add(net, tree, initial, final):
    """recursively_add_tree: initial is ("p", i) or ("t", i); final is ("p", i), ("t", i) or None. Returns the
    subtree's final place."""
    if initial[0] == "t":
        initial_place = net.new_place()
        net.arc_tp(initial[1], initial_place)
    else:
        initial_place = initial[1]
    if final is not None and final[0] == "p":
        final_place = final[1]
    else:
        final_place = net.new_place()
        if final is not None:
            net.arc_pt(final_place, final[1])
    if tree is _TAU_LEAF or tree.operator is None:
        label = None if tree is _TAU_LEAF else tree.label
        t = net.new_trans(label)
        net.arc_pt(initial_place, t)
        net.arc_tp(t, final_place)
        return final_place
    op = tree.operator
    children = tree.children
    if op == Operator.XOR:
        for c in children:
            _add(net, c, ("p", initial_place), ("p", final_place))
    elif op == Operator.OR:
        split = net.new_trans()
        net.arc_pt(initial_place, split)
        join = net.new_trans()
        net.arc_tp(join, final_place)
        terminal = net.new_place()
        net.arc_pt(terminal, join)
        first = net.new_place()
        net.arc_tp(split, first)
        for c in children:
            init_p = net.new_place()
            net.arc_tp(split, init_p)
            start_p = net.new_place()
            end_p = net.new_place()
            t_start = net.new_trans()
            t_later = net.new_trans()
            t_skip = net.new_trans()
            net.arc_pt(first, t_start)
            net.arc_pt(init_p, t_start)
            net.arc_tp(t_start, start_p)
            net.arc_tp(t_start, terminal)
            net.arc_pt(terminal, t_later)
            net.arc_pt(init_p, t_later)
            net.arc_tp(t_later, start_p)
            net.arc_tp(t_later, terminal)
            net.arc_pt(terminal, t_skip)
            net.arc_pt(init_p, t_skip)
            net.arc_tp(t_skip, terminal)
            net.arc_tp(t_skip, end_p)
            net.arc_pt(end_p, join)
            _add(net, c, ("p", start_p), ("p", end_p))
    elif op == Operator.PARALLEL:
        split = net.new_trans()
        net.arc_pt(initial_place, split)
        join = net.new_trans()
        net.arc_tp(join, final_place)
        for c in children:
            _add(net, c, ("t", split), ("t", join))
    elif op == Operator.INTERLEAVING:
        split = net.new_trans()
        net.arc_pt(initial_place, split)
        join = net.new_trans()
        net.arc_tp(join, final_place)
        control = net.new_place()
        net.arc_tp(split, control)
        net.arc_pt(control, join)
        for c in children:
            place_i = net.new_place()
            t_i = net.new_trans()
            place_f = net.new_place()
            t_f = net.new_trans()
            net.arc_tp(split, place_i)
            net.arc_pt(place_i, t_i)
            net.arc_tp(t_f, place_f)
            net.arc_pt(place_f, join)
            net.arc_pt(control, t_i)
            net.arc_tp(t_f, control)
            _add(net, c, ("t", t_i), ("t", t_f))
    elif op == Operator.SEQUENCE:
        inter = initial_place
        for i, c in enumerate(children):
            inter = _add(net, c, ("p", inter), ("p", final_place) if i == len(children) - 1 else None)
    elif op == Operator.LOOP:
        new_initial = net.new_place()
        init_loop = net.new_trans()
        net.arc_pt(initial_place, init_loop)
        net.arc_tp(init_loop, new_initial)
        initial_place = new_initial
        loop = net.new_trans()
        if len(children) == 1:
            _add(net, children[0], ("p", initial_place), ("p", final_place))
            net.arc_pt(final_place, loop)
            net.arc_tp(loop, initial_place)
        else:
            int1 = _add(net, children[0], ("p", initial_place), None)
            int2 = None
            for c in children[1:]:
                int2 = _add(net, c, ("p", int1), ("p", int2) if int2 is not None else None)
            _add(net, _TAU_LEAF, ("p", int1), ("p", final_place))
            net.arc_pt(int2, loop)
            net.arc_tp(loop, initial_place)
    else:
        raise Unsupported(f"operator {op}")
    return final_place


# ---------------------------------------------------------------- pm4py's simple reduction (reduction.py)

def _reduce_single_entry(net):
    """reduce_single_entry_transitions: a silent transition with one input place that has one input arc and feeds
    only this transition is merged into the transition before the place."""
    changed = False
    again = True
    while again:
        again = False
        for t in range(len(net.t_label)):
            if not net.t_alive[t] or net.t_label[t] is not None or len(net.t_in[t]) != 1:
                continue
            p = net.a_src[net.t_in[t][0]]
            if len(net.p_in[p]) != 1:
                continue
            if any(net.a_dst[a] != -t - 1 for a in net.p_out[p]):   # outgoing transitions == {t}
                continue
            source = -net.a_src[net.p_in[p][0]] - 1
            if source == t:
                raise Unsupported("a silent transition feeding itself")
            targets = [net.a_dst[a] for a in net.t_out[t]]
            net.remove_trans(t)
            net.remove_place(p)
            for q in targets:
                net.arc_tp(source, q)
            changed = again = True
    return changed


def _reduce_single_exit(net):
    """reduce_single_exit_transitions: a silent transition with one output place that has one output arc and is fed
    only by this transition is merged into the transition after the place."""
    changed = False
    again = True
    while again:
        again = False
        for t in range(len(net.t_label)):
            if not net.t_alive[t] or net.t_label[t] is not None or len(net.t_out[t]) != 1:
                continue
            p = net.a_dst[net.t_out[t][0]]
            if len(net.p_out[p]) != 1:
                continue
            if any(net.a_src[a] != -t - 1 for a in net.p_in[p]):   # incoming transitions == {t}
                continue
            target = -net.a_dst[net.p_out[p][0]] - 1
            if target == t:
                raise Unsupported("a silent transition feeding itself")
            sources = [net.a_src[a] for a in net.t_in[t]]
            net.remove_trans(t)
            net.remove_place(p)
            for q in sources:
                net.arc_pt(q, target)
            changed = again = True
    return changed


def build(tree):
    """pm4py's to_petri_net.apply for our tree, as a _Net; returns (net, source, sink)."""
    net = _Net()
    source = net.new_place()
    net.p_name[source] = "source"
    sink = net.new_place()
    net.p_name[sink] = "sink"
    if _tau_at_initial(tree):
        initial = net.new_place()
        tau = net.new_trans()
        net.arc_pt(source, tau)
        net.arc_tp(tau, initial)
    else:
        initial = source
    if _tau_at_final(tree):
        final = net.new_place()
        tau = net.new_trans()
        net.arc_pt(final, tau)
        net.arc_tp(tau, sink)
    else:
        final = sink
    _add(net, tree, ("p", initial), ("p", final))
    while True:   # apply_simple_reduction: until neither rule removes anything
        a = _reduce_single_entry(net)
        b = _reduce_single_exit(net)
        if not (a or b):
            break
    for p in range(len(net.p_name)):   # places without output (other than the sink) or input (other than the source)
        if net.p_alive[p] and not net.p_out[p] and p != sink:
            net.remove_place(p)
        if net.p_alive[p] and not net.p_in[p] and p != source:
            net.remove_place(p)
    return net, source, sink


def net_lists(tree):
    """The replay's net of a tree as lists, in the order the replay's net gets them: (place names, transition names
    (silent ones tau_0, tau_1, ...), arc sources, arc targets (each a place index p >= 0 or a transition -(t + 1),
    indexes into those two lists), number of places, pm4py's arc-degree simplicity)."""
    net, source, sink = build(tree)
    places, transitions, index = [], [], {}
    degrees = 0
    for p in range(len(net.p_name)):
        if net.p_alive[p]:
            index[p] = len(places)
            places.append(net.p_name[p])
            degrees += len(net.p_in[p]) + len(net.p_out[p])
    silent = 0
    for t in range(len(net.t_label)):
        if net.t_alive[t]:
            label = net.t_label[t]
            if label is None:
                name = "tau_" + str(silent)
                silent += 1
            else:
                name = label
            index[-t - 1] = -len(transitions) - 1
            transitions.append(name)
            degrees += len(net.t_in[t]) + len(net.t_out[t])
    src, dst = [], []
    for a in range(len(net.a_src)):
        if net.a_alive[a]:
            src.append(index[net.a_src[a]])
            dst.append(index[net.a_dst[a]])
    nodes = len(places) + len(transitions)
    # pm4py's arc_degree simplicity: 1 / (1 + max(mean degree - 2, 0)); statistics.mean of ints is the correctly
    # rounded quotient, as degrees / nodes is
    mean = degrees / nodes if nodes else 0.0
    simplicity = 1.0 / (1.0 + max(mean - 2, 0))
    return places, transitions, src, dst, len(places), simplicity


def ftr_net(places, transitions, src, dst):
    """The library's net (FastTokenBasedReplay.PetriNet) from net_lists' lists."""
    ftr = FastTokenBasedReplay.PetriNet()
    for name in places:
        ftr.add_place(FastTokenBasedReplay.Place(name, 0))
    for name in transitions:
        ftr.add_transition(FastTokenBasedReplay.Transition(name))

    def name(i):
        return places[i] if i >= 0 else transitions[-i - 1]
    for a, b in zip(src, dst):
        ftr.add_arc(FastTokenBasedReplay.Arc(name(a), name(b), 1))
    m = FastTokenBasedReplay.Marking()
    m.add_place("source", 1)
    ftr.set_initial_marking(m)
    m = FastTokenBasedReplay.Marking()
    m.add_place("sink", 1)
    ftr.set_final_marking(m)
    return ftr


def net_parts(tree):
    """(the replay's net, number of places, pm4py's arc-degree simplicity) of a tree, as the usual path gives them."""
    places, transitions, src, dst, n_places, simplicity = net_lists(tree)
    return ftr_net(places, transitions, src, dst), n_places, simplicity


def counts(tree):
    """(places, transitions, arcs, silent transitions) of the net, for tests."""
    net, _, _ = build(tree)
    return (sum(net.p_alive), sum(net.t_alive), sum(net.a_alive),
            sum(1 for t in range(len(net.t_label)) if net.t_alive[t] and net.t_label[t] is None))


# ---------------------------------------------------------------- checks: is it the same net?

def _wl(labels, ins, outs, rounds=6):
    """Weisfeiler-Lehman fingerprint of a directed graph with node labels (arcs with multiplicity): equal for
    isomorphic graphs; different fingerprints mean different nets."""
    cur = list(labels)
    for _ in range(rounds):
        cur = [hash((cur[i], tuple(sorted(cur[j] for j in ins[i])), tuple(sorted(cur[j] for j in outs[i]))))
               for i in range(len(cur))]
    return tuple(sorted(cur))


def signature(tree):
    """Fingerprint of the net net_parts builds (places by role, transitions by label or tau)."""
    net, source, sink = build(tree)
    idx, labels = {}, []
    for p in range(len(net.p_name)):
        if net.p_alive[p]:
            idx[p] = len(labels)
            labels.append("P:source" if p == source else "P:sink" if p == sink else "P")
    for t in range(len(net.t_label)):
        if net.t_alive[t]:
            idx[-t - 1] = len(labels)
            labels.append("T:" + (net.t_label[t] if net.t_label[t] is not None else "tau"))
    ins = [[] for _ in labels]
    outs = [[] for _ in labels]
    for a in range(len(net.a_src)):
        if net.a_alive[a]:
            s, d = idx[net.a_src[a]], idx[net.a_dst[a]]
            outs[s].append(d)
            ins[d].append(s)
    return _wl(labels, ins, outs)


def signature_pm4py(pm4py_net, initial_marking, final_marking):
    """The same fingerprint of a pm4py Petri net."""
    idx, labels = {}, []
    for p in pm4py_net.places:
        idx[id(p)] = len(labels)
        labels.append("P:source" if p in initial_marking else "P:sink" if p in final_marking else "P")
    for t in pm4py_net.transitions:
        idx[id(t)] = len(labels)
        labels.append("T:" + (t.label if t.label is not None else "tau"))
    ins = [[] for _ in labels]
    outs = [[] for _ in labels]
    for arc in pm4py_net.arcs:
        s, d = idx[id(arc.source)], idx[id(arc.target)]
        outs[s].append(d)
        ins[d].append(s)
    return _wl(labels, ins, outs)
