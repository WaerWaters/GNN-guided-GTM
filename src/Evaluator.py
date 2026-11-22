from src.EventLog import EventLog
from src.PetriNet import PetriNet
from src.Objective import Objective
from src.ProcessTree import ProcessTree

from pm4py.algo.evaluation.replay_fitness.variants.token_replay import apply as replay_fitness
from pm4py.algo.evaluation.precision.variants.etconformance_token import apply as precision
from pm4py.algo.evaluation.generalization.variants.token_based import apply as generalization
from pm4py.algo.evaluation.simplicity.variants.arc_degree import apply as simplicity
from pm4py.convert import convert_to_process_tree as convert_to_pt


# This class can evaluate a discovered process model against an event log (only one!)
class SingleEvaluator:
    def __init__(self, pn: PetriNet, eventlog: EventLog, pt: ProcessTree):
        self.eventlog = eventlog
        self.pn = pn
        self.pt = pt

        # convert the eventlog to pm4py format
        self.pm4py_pn, self.init_marking, self.final_marking = self.pn.to_pm4py()
        self.event_log_pm4py = self.eventlog.to_pm4py()
    
    def get_evaluation_metrics(self, objective_metric_weights: dict[str, float]):
        data = {
            "simplicity": self.get_simplicity(),
            "generalization": self.get_generalization(),
            **self.get_replay_fitness(),
            "precision": self.get_precision(),
            "objective_fitness": self.get_objective_fitness(objective_metric_weights),
        }
        data["f1_score"] = self.get_f1_score(data["precision"], data["log_fitness"])
        return data    
    
    def get_simplicity(self):
        simplicity_value = simplicity(self.pm4py_pn)
        return simplicity_value
    
    def get_refined_simplicity(self):
        max_places = 100
        simplicity = len(self.pm4py_pn.places) / max_places
        simplicity = 1 - simplicity
        simplicity = max(0, simplicity)
        return simplicity 
    
    def get_generalization(self):
        generalization_value = generalization(self.event_log_pm4py, self.pm4py_pn, self.init_marking, self.final_marking)
        return generalization_value
    
    def get_replay_fitness(self):
        fitness = replay_fitness(self.event_log_pm4py, self.pm4py_pn, self.init_marking, self.final_marking)
        return fitness
    
    def get_precision(self):
        precision_value = precision(self.event_log_pm4py, self.pm4py_pn, self.init_marking, self.final_marking)
        return precision_value
    
    def get_objective_fitness(self, objective_metric_weights: dict):
        pm4py_pt = convert_to_pt(self.pm4py_pn, self.init_marking, self.final_marking)
        our_pt = ProcessTree.from_pm4py(pm4py_pt)
        objective = Objective(objective_metric_weights)
        objective.set_event_log(self.eventlog)
        return objective.fitness(our_pt)
    
    def get_f1_score(self, precision=None, fitness=None):
        if precision is None:
            precision = self.get_precision()
        if fitness is None:
            fitness = self.get_replay_fitness()
        try:
            f1_score = 2 * (precision * fitness) / (precision + fitness)
        except ZeroDivisionError:
            f1_score = 0.0
        return f1_score

    def get_ftr_fitness(self, objective_metric_weights: dict[str, float]={"simplicity": 10, "refined_simplicity": 10, "ftr_fitness": 50, "ftr_precision": 30}):
        objective = Objective(objective_metric_weights)
        objective.set_event_log(self.eventlog)
        return objective.ftr_fitness(self.pn.to_fast_token_based_replay())
    
    def get_ftr_precision(self, objective_metric_weights: dict[str, float]={"simplicity": 10, "refined_simplicity": 10, "ftr_fitness": 50, "ftr_precision": 30}):
        objective = Objective(objective_metric_weights)
        objective.set_event_log(self.eventlog)
        return objective.ftr_precision(self.pn.to_fast_token_based_replay())
