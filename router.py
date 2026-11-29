"""
computer network: weighted, undirected graph
defining a Router class
"""


class Router:

    def __init__(self, router_id):
        
        self.router_id = router_id

        self.neighbors = {}

        self.routing_table = []

        pass

    def add_neighbor(self, neighbor_id, cost):
        """
        Add a neighboring router and its link cost.
        """
        self.neighbors[neighbor_id] = cost
        

    def remove_neighbor(self, neighbor_id):
        """
        Remove a neighboring router.
        """
        self.neighbors.pop(neighbor_id, None)

    def display_neighbors(self):
        """
        Display all directly connected neighbors.
        """
        for neighbour_id, cost in self.neighbors.items():
            print(neighbour_id, cost)
            
