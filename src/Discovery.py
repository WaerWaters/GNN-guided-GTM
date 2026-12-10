from src.EventLog import EventLog
from src.GeneticAlgorithm import GeneticAlgorithm, call_with_big_stack
from src.PetriNet import PetriNet
from src.ProcessTree import ProcessTree


class Discovery:
    @staticmethod
    def genetic_algorithm(event_log: EventLog, **kwargs) -> tuple[PetriNet, ProcessTree]:
        """
        Runs our version of GTM on `event_log` and returns the best tree as a Petri net and as a process tree.

        kwargs: the hyperparameters (see utils.build_hyperparameters / utils.load_hyperparameters_from_csv), plus
            stagnation_limit   stop after this many generations without improvement (default 50)
            time_limit         stop after this many seconds (default 60)
            final_selection    "full": return the champion that is best on the full log (GeneticAlgorithm)
        """
        ga = GeneticAlgorithm()
        our_pt = ga.run(
            eventlog=event_log,
            population_size=kwargs["population_size"],
            mutator=kwargs["mutator"],
            generator=kwargs["generator"],
            objective=kwargs["objective"],
            coverage=kwargs["coverage"],
            min_support=kwargs["min_support"],
            activity_floor=kwargs["activity_floor"],
            stagnation_limit=kwargs.get("stagnation_limit", 50),
            time_limit=kwargs.get("time_limit", 60),
            final_selection=kwargs.get("final_selection"),
        )
        # the conversion follows the tree's depth, so it gets the run's big stack too (no RecursionError on deep trees)
        pm4py_net, init, end = call_with_big_stack(our_pt.to_pm4py_pn)
        return PetriNet.from_pm4py(pm4py_net, init, end), our_pt
