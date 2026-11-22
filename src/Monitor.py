from src.Population import Population


class Monitor:
    """Keeps every generation of a run: its population, best tree and best objective."""

    def __init__(self):
        self.generations = []
        self.populations = []
        
        self.best_trees = []
        self.best_fitnesses = []
        
    def observe(self, generation: int, population: Population):
        """
        Observe the population and the generation
        """
        self.generations.append(generation)
        self.populations.append(population)
        
        best_tree = population.get_best_tree()
        self.best_trees.append(best_tree)
        self.best_fitnesses.append(best_tree.get_fitness())
