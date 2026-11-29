"""
defining a network
"""
from router import Router


class Network:

    def __init__(self):
        # TODO: Create a dictionary to store router objects
        pass

    def add_router(self, router_id):
        """
        Create and store a new Router object.
        """
        # TODO: Check for duplicate router IDs

        # TODO: Create a Router object

        # TODO: Store the object in the dictionary
        pass

    def add_link(self, router1_id, router2_id, cost):
        """
        Create a bidirectional link between two routers.
        """
        # TODO: Check that both routers exist

        # TODO: Validate the cost

        # TODO: Add router2 as a neighbor of router1

        # TODO: Add router1 as a neighbor of router2
        pass

    def remove_link(self, router1_id, router2_id):
        """
        Remove a bidirectional link.
        """
        # TODO: Remove the connection from both routers
        pass

    def display_topology(self):
        """
        Display every router and its neighbors.
        """
        # TODO: Iterate through all router objects

        # TODO: Call each router's display method
        pass
