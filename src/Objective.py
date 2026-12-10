from src.ProcessTree import ProcessTree
from src.EventLog import EventLog
from src.SupressPrints import SuppressPrints
from src.Population import Population
from src.PetriNet import PetriNet
import FastTokenBasedReplay
import os
import time
from pm4py.algo.evaluation.replay_fitness.variants.token_replay import apply as replay_fitness
from pm4py.algo.evaluation.precision.variants.etconformance_token import apply as precision
from pm4py.algo.evaluation.generalization.variants.token_based import apply as generalization
from pm4py.algo.evaluation.simplicity.variants.arc_degree import apply as simplicity


class Objective:
    """
    metric_weights: A dictionary with metric names as keys and float weights as values.
        Valid keys include:
        - 'simplicity'
        - 'refined_simplicity'
        - 'generalization'
        - 'average_trace_fitness'
        - 'log_fitness'
        - 'perc_fit_traces'
        - 'precision'
        - 'ftr_fitness'
        - 'ftr_precision'
        - 'ftr_f1_score'
    """
    # the metrics the direct evaluation computes (src/TreeNet.py); any other weight uses the usual path
    DIRECT_METRICS = ("ftr_fitness", "ftr_precision", "ftr_f1_score", "simplicity", "refined_simplicity")

    def __init__(self, metric_weights: dict, direct: bool = False, fast: bool = False):
        """direct: build the replay's Petri net and the simplicity terms straight from the tree (src/TreeNet.py)
        instead of through pm4py; the same scores, faster. GTM_EVAL_CHECK=1 in the environment evaluates every tree
        both ways and stops at the first difference.
        fast (with direct): replay that net with our own replay (src/FastReplay, installed as the package FastReplay)
        instead of FastTokenBasedReplay: the same algorithm on numbered places and transitions, the same scores to
        the last bit, about 10-30x faster; fitness and precision in one call. A net it does not take (two
        transitions with one label, ...) and the precision of a log with an empty trace go to FastTokenBasedReplay.
        GTM_REPLAY_CHECK=1 in the environment replays every tree with both and stops at the first difference."""
        self.eventlog = None
        self.event_log_pm4py = None
        self.ftr_eventlog = None
        self.fast_log = None        # fast: the replay's log (FastReplay.Log)
        self._ftr_source = None     # fast: (event log, lean) to build ftr_eventlog from when first needed
        self.metric_weights = metric_weights
        self.direct = bool(direct or fast) and all(m in self.DIRECT_METRICS for m in metric_weights)
        self.fast = self.direct and bool(fast)
        self.check_direct = self.direct and os.environ.get("GTM_EVAL_CHECK", "") not in ("", "0")
        self.check_fast = self.fast and os.environ.get("GTM_REPLAY_CHECK", "") not in ("", "0")
        self.direct_fallbacks = 0   # trees the direct path did not handle (evaluated the usual way)
        self.fast_fallbacks = 0     # fast: trees replayed with FastTokenBasedReplay instead
        self.check_counts = {}      # GTM_EVAL_CHECK: equal / differ_unstable / differ_stable evaluations
        if self.fast:
            import FastReplay  # noqa: F401  (fails here, not in the middle of a run, if it is not installed)

        # Dictionary mapping metric names to the actual evaluation functions
        self.metric_functions = {
            "simplicity": self.simplicity,
            "refined_simplicity": self.refined_simplicity,
            "generalization": self.generalization,
            "average_trace_fitness": self.average_trace_fitness,
            "log_fitness": self.log_fitness,
            "perc_fit_traces": self.percentage_of_fitting,
            "precision": self.precision,
            "ftr_fitness": self.ftr_fitness,
            "ftr_precision": self.ftr_precision,
            "ftr_f1_score": self.ftr_f1_score
        }
        
    def set_event_log(self, event_log: EventLog, pm4py: bool = True, lean: bool = False):
        """The log the trees are judged on. pm4py False: no pm4py copy of the log (only the ftr_ and simplicity
        metrics can then be used; the final choice on the full log needs no more). lean: the replay's log built from
        the traces' activity sequences only (FastTokenBasedReplay.from_traces: no ids, timestamps or attributes, which
        the replay does not use; the same scores, about twice as fast to build; the final choice on the full log)."""
        self.eventlog = event_log
        self.event_log_pm4py = event_log.to_pm4py() if pm4py else None
        if self.fast:   # FastTokenBasedReplay's log only if a tree needs it (library_log)
            import FastReplay
            self.fast_log = FastReplay.Log([[event.activity for event in trace.events] for trace in event_log.traces])
            self.ftr_eventlog = None
            self._ftr_source = (event_log, lean)
        elif lean and hasattr(FastTokenBasedReplay, "from_traces"):
            self.ftr_eventlog = FastTokenBasedReplay.from_traces(
                [[event.activity for event in trace.events] for trace in event_log.traces])
        else:
            self.ftr_eventlog = self.eventlog.to_fast_token_based_replay()
        
    def library_log(self):
        """FastTokenBasedReplay's log (with fast it is built when first needed)."""
        if self.ftr_eventlog is None and self._ftr_source is not None:
            event_log, lean = self._ftr_source
            if lean and hasattr(FastTokenBasedReplay, "from_traces"):
                self.ftr_eventlog = FastTokenBasedReplay.from_traces(
                    [[event.activity for event in trace.events] for trace in event_log.traces])
            else:
                self.ftr_eventlog = event_log.to_fast_token_based_replay()
        return self.ftr_eventlog

    def simplicity(self, pm4py_pn):
        with SuppressPrints():
            simplicity_value = simplicity(pm4py_pn)
        return simplicity_value
    
    def refined_simplicity(self, pm4py_pn):
        max_places = 100
        simplicity = len(pm4py_pn.places) / max_places
        simplicity = 1 - simplicity
        simplicity = max(0, simplicity)
        return simplicity 
    
    def generalization(self, pm4py_pn, initial_marking, final_marking):
        with SuppressPrints():
            generalization_value = generalization(self.event_log_pm4py, pm4py_pn, initial_marking, final_marking)
        return generalization_value
    
    def average_trace_fitness(self, pm4py_pn, inital_marking, final_marking):
        with SuppressPrints():
            fitness = replay_fitness(self.event_log_pm4py, pm4py_pn, inital_marking, final_marking)
        return fitness['average_trace_fitness']

    def perc_fit_traces(self, pm4py_pn, inital_marking, final_marking):
        with SuppressPrints():
            fitness = replay_fitness(self.event_log_pm4py, pm4py_pn, inital_marking, final_marking)
        return fitness['perc_fit_traces']
        
    def log_fitness(self, pm4py_pn, inital_marking, final_marking):
        with SuppressPrints():
            fitness = replay_fitness(self.event_log_pm4py, pm4py_pn, inital_marking, final_marking)
        return fitness['log_fitness']
          
    def percentage_of_fitting(self, pm4py_pn, inital_marking, final_marking):
        with SuppressPrints():
            fitness = replay_fitness(self.event_log_pm4py, pm4py_pn, inital_marking, final_marking)
        return fitness['perc_fit_traces']

    def precision(self, pm4py_pn, inital_marking, final_marking):
        with SuppressPrints():
            precision_value = precision(self.event_log_pm4py, pm4py_pn, inital_marking, final_marking)
        return precision_value
    
    def ftr_fitness(self, ftr_petri_net):
        try:
            fitness = FastTokenBasedReplay.calculate_fitness(self.ftr_eventlog, ftr_petri_net, False, False)
        except Exception as e:
            raise e
        return fitness
    
    def ftr_precision(self, ftr_petri_net):
        precision = FastTokenBasedReplay.calculate_precision(self.ftr_eventlog, ftr_petri_net)        
        return precision
    
    def ftr_f1_score(self, ftr_petri_net):
        fitness = FastTokenBasedReplay.calculate_fitness(self.ftr_eventlog, ftr_petri_net, False, False)
        precision = FastTokenBasedReplay.calculate_precision(self.ftr_eventlog, ftr_petri_net)
        try:
            f1_score = 2 * (precision * fitness) / (precision + fitness)
        except ZeroDivisionError:
            f1_score = 0.0
        return f1_score
    
    def fitness(self, process_tree: ProcessTree) -> float:
        if self.direct:
            from src import TreeNet
            try:
                value = self._fitness_direct(process_tree)
            except TreeNet.Unsupported:
                self.direct_fallbacks += 1
                return self._fitness_pm4py(process_tree)
            if self.check_direct:
                self._check(process_tree, value)
            return value
        return self._fitness_pm4py(process_tree)

    def _check(self, process_tree, value):
        """GTM_EVAL_CHECK: the direct net must be pm4py's net (same fingerprint; an AssertionError otherwise); the
        scores are compared: equal, or different on a net whose replay score depends on the order of its places and
        transitions (the usual path gives different scores for it from one call to the next: differ_unstable), or
        different although 8 calls of the usual path agreed (differ_stable)."""
        from src import TreeNet
        pm4py_pn, im, fm = process_tree.to_pm4py_pn()
        if TreeNet.signature(process_tree) != TreeNet.signature_pm4py(pm4py_pn, im, fm):
            raise AssertionError(f"the direct evaluation built a different net for {process_tree}")
        usual = [self._fitness_pm4py(process_tree)]
        if usual[0] == value:
            key = "equal"
        else:
            usual += [self._fitness_pm4py(process_tree) for _ in range(7)]
            key = "differ_unstable" if len(set(usual)) > 1 or value in usual else "differ_stable"
            examples = self.check_counts.setdefault("examples", [])
            if len(examples) < 5:
                examples.append((str(process_tree), value, usual[0]))
        self.check_counts[key] = self.check_counts.get(key, 0) + 1

    @staticmethod
    def refined_simplicity_of(places: int) -> float:
        """refined_simplicity from the number of places (the same arithmetic)."""
        max_places = 100
        simplicity = places / max_places
        simplicity = 1 - simplicity
        simplicity = max(0, simplicity)
        return simplicity

    REPLAY_METRICS = ("ftr_fitness", "ftr_precision", "ftr_f1_score")

    def _fitness_fast(self, process_tree: ProcessTree) -> float:
        """fast: the net from src/TreeNet.py replayed by FastReplay (fitness and precision in one call, the silent
        paths computed once); the metrics in the same order, added the same way. The library's order is kept where it
        matters (which metric raises first when an activity has no transition): precision alone first if the first
        replay metric is ftr_precision."""
        import FastReplay
        from src import TreeNet
        places, transitions, src, dst, n_places, arc_degree = TreeNet.net_lists(process_tree)
        used = [m for m in self.metric_weights if m in self.REPLAY_METRICS]
        need_fit = any(m in ("ftr_fitness", "ftr_f1_score") for m in used)
        need_prec = any(m in ("ftr_precision", "ftr_f1_score") for m in used)
        fit = prec = None
        if used:
            net = FastReplay.Net(places, transitions, src, dst)
            if net.supported and not (need_prec and self.fast_log.empty_trace):
                if used[0] == "ftr_precision":
                    prec = FastReplay.evaluate(self.fast_log, net, False, True)[1]
                    if need_fit:
                        fit = FastReplay.evaluate(self.fast_log, net, True, False)[0]
                else:
                    fit, prec = FastReplay.evaluate(self.fast_log, net, need_fit, need_prec)
            else:   # FastTokenBasedReplay, as the direct path
                self.fast_fallbacks += 1
                ftr_pn = TreeNet.ftr_net(places, transitions, src, dst)
                log = self.library_log()
                if used[0] == "ftr_precision":
                    prec = FastTokenBasedReplay.calculate_precision(log, ftr_pn)
                if need_fit:
                    fit = FastTokenBasedReplay.calculate_fitness(log, ftr_pn, False, False)
                if need_prec and prec is None:
                    prec = FastTokenBasedReplay.calculate_precision(log, ftr_pn)
            if self.check_fast:
                self._check_fast(places, transitions, src, dst, fit, prec, process_tree)
        total_fitness = 0.0
        for metric_name, weight in self.metric_weights.items():
            if metric_name == "simplicity":
                score = arc_degree
            elif metric_name == "refined_simplicity":
                score = self.refined_simplicity_of(n_places)
            elif metric_name == "ftr_fitness":
                score = fit
            elif metric_name == "ftr_precision":
                score = prec
            else:   # ftr_f1_score, as ftr_f1_score computes it
                try:
                    score = 2 * (prec * fit) / (prec + fit)
                except ZeroDivisionError:
                    score = 0.0
            total_fitness += weight * score
        return total_fitness

    def _check_fast(self, places, transitions, src, dst, fit, prec, process_tree):
        """GTM_REPLAY_CHECK: FastTokenBasedReplay on the same net must give the same fitness and precision, to the
        last bit (an AssertionError otherwise)."""
        from src import TreeNet
        ftr_pn = TreeNet.ftr_net(places, transitions, src, dst)
        log = self.library_log()
        if fit is not None:
            lib = FastTokenBasedReplay.calculate_fitness(log, ftr_pn, False, False)
            if lib != fit:
                raise AssertionError(f"FastReplay fitness {fit!r} != FastTokenBasedReplay {lib!r} for {process_tree}")
        if prec is not None:
            lib = FastTokenBasedReplay.calculate_precision(log, ftr_pn)
            if lib != prec:
                raise AssertionError(f"FastReplay precision {prec!r} != FastTokenBasedReplay {lib!r} for "
                                     f"{process_tree}")
        self.check_counts["replay_equal"] = self.check_counts.get("replay_equal", 0) + 1

    def _fitness_direct(self, process_tree: ProcessTree) -> float:
        """The objective with the net from src/TreeNet.py; the metrics in the same order, added the same way."""
        if self.fast:
            return self._fitness_fast(process_tree)
        from src import TreeNet
        ftr_pn, places, arc_degree = TreeNet.net_parts(process_tree)
        total_fitness = 0.0
        for metric_name, weight in self.metric_weights.items():
            if metric_name == "simplicity":
                score = arc_degree
            elif metric_name == "refined_simplicity":
                score = self.refined_simplicity_of(places)
            else:
                score = self.metric_functions[metric_name](ftr_pn)
            total_fitness += weight * score
        return total_fitness

    def _fitness_pm4py(self, process_tree: ProcessTree) -> float:
        pm4py_pn, initial_marking, final_marking = process_tree.to_pm4py_pn()
        ftr_pn = PetriNet.from_pm4py(pm4py_pn, initial_marking, final_marking).to_fast_token_based_replay()

        total_fitness = 0.0

        for metric_name, weight in self.metric_weights.items():
            metric_func = self.metric_functions.get(metric_name)
            if not metric_func:
                raise ValueError(f"Unknown metric: {metric_name}")

            # Dynamically decide what to pass based on the metric
            if metric_name.startswith("ftr_"):
                score = metric_func(ftr_pn)
            elif metric_name in ["simplicity", "refined_simplicity"]:
                score = metric_func(pm4py_pn)
            else:
                score = metric_func(pm4py_pn, initial_marking, final_marking)

            total_fitness += weight * score

        return total_fitness
    
    def fitness_from_pn(self, pm4py_pn, init, final):
        total_fitness = 0.0
        ftr_pn = PetriNet.from_pm4py(pm4py_pn, init, final).to_fast_token_based_replay()
        for metric_name, weight in self.metric_weights.items():
            metric_func = self.metric_functions.get(metric_name)
            if not metric_func:
                raise ValueError(f"Unknown metric: {metric_name}")

            # Dynamically decide what to pass based on the metric
            if metric_name.startswith("ftr_"):
                score = metric_func(ftr_pn)
            elif metric_name in ["simplicity", "refined_simplicity"]:
                score = metric_func(pm4py_pn)
            else:
                score = metric_func(pm4py_pn, init, final)

            total_fitness += weight * score

        return total_fitness
        
        
        
    
    def evaluate_population(self, population: Population, start_time=None, time_limit=None):
        for tree in population.trees:
            
            if time_limit is not None:
                if start_time is not None and time.time() - start_time >= time_limit:
                    break
            
            if tree.fitness is None:
                tree.fitness = self.fitness(tree)
            else:
                continue
