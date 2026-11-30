"""
defining a network

conceptually:
routers = {
    "R1": Router("R1"),
    "R2": Router("R2"),
    "R3": Router("R3")
}
"""
from router import Router


class Network:

    def __init__(self):
        self.routers = {}
        

    def add_router(self, router_id):
        """
        Create and store a new Router object.
        """
        # TODO: Check for duplicate router IDs
        if router_id in self.routers:
            raise ValueError("Router already exists")

        self.routers[router_id] = Router(router_id)


    def add_link(self, router1_id, router2_id, cost):
        """
        Create a bidirectional link between two routers.
        """
        # TODO: Check that both routers exist
        if router1_id not in self.routers or router2_id not in self.routers:
            raise ValueError("Router does not exists")

        if router1_id == router2_id:
            raise ValueError("Self links are not allowed")

        if cost <= 0:
            raise ValueError("Cost must be postive")
        # TODO: Add router2 as a neighbor of router1
        
        self.routers[router1_id].add_neighbor(router2_id,cost)
        self.routers[router2_id].add_neighbor(router1_id,cost)
        

    def remove_link(self, router1_id, router2_id):
        """
        Remove a bidirectional link.
        """
        # TODO: Remove the connection from both routers
        self.routers[router1_id].remove_neighbor(router2_id)
        self.routers[router2_id].remove_neighbor(router1_id)

    def display_topology(self):
        """
        Display every router and its neighbors.
        """
        for router in self.routers.values():
           router.display_neighbors()
