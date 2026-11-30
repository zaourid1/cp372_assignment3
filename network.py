"""
defining a network

conceptually:
routers = {
    "R1": Router("R1"),
    "R2": Router("R2"),
    "R3": Router("R3")
}
"""
from collections import deque
from router import Router
import random
from itertools import combinations
from packet import Packet

class Network:

    def __init__(self):
        self.routers = {}
        

    def add_router(self, router_id):
        """
        Create and store a new Router object.
        """ 
        if router_id in self.routers:
            raise ValueError("Router already exists")

        self.routers[router_id] = Router(router_id)


    def add_link(self, router1_id, router2_id, cost):
        """
        Create a bidirectional link between two routers.
        """
        if router1_id not in self.routers or router2_id not in self.routers:
            raise ValueError('Unknown router')
        if router1_id == router2_id or not isinstance(cost, int) or cost <= 0:
            raise ValueError('Distinct routers and positive integer cost required')
        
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
        print(f'Routers: {len(self.routers)} | Links: {len(self.edges())} | Connected: {self.is_connected()}')
    
    def edges(self):
        return [(r1,r2,w) for r1, r in self.routers.items()
                for r2, w in r.neighbors.items() if r1 < r2]
    
    def reachable(self, start):
        visited = {start}
        queue = deque([start])
        while queue:
            current = queue.popleft()
            for neighbor in self.routers[current].neighbors:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return visited

    def is_connected(self):
        return bool(self.routers) and len(self.reachable(next(iter(self.routers)))) == len(self.routers)

    
    @classmethod
    def generate_random(cls, num_routers=10, seed=None):

        if num_routers < 4:
            raise ValueError("At least 4 routers required")

        rng = random.Random(seed)
        network = cls()

        # Step 1: Create routers
        for i in range(1, num_routers + 1):
            network.add_router(f"R{i}")

        router_ids = list(network.routers.keys())

        # Step 2: Randomize router order
        rng.shuffle(router_ids)

        # Step 3: Build a connected cycle
        for i in range(num_routers):

            router1 = router_ids[i]
            router2 = router_ids[(i + 1) % num_routers]

            cost = rng.randint(1, 10)

            network.add_link(router1, router2, cost)

        # Step 4: Find possible additional links
        candidates = [
            (r1, r2)
            for r1, r2 in combinations(router_ids, 2)
            if r2 not in network.routers[r1].neighbors
        ]

        # Step 5: Add random extra links
        num_extra = min(num_routers // 2, len(candidates) - 1)

        for r1, r2 in rng.sample(candidates, num_extra):
            cost = rng.randint(1, 10)
            network.add_link(r1, r2, cost)

        return network

    def distribute_link_state(self):
        """Simulate flooding each router's advertisement to reachable routers."""
        for router in self.routers.values():
            router.link_state_db.clear()
        for origin, router in self.routers.items():
            seen = {origin}
            queue = deque([origin])
            while queue:
                current = queue.popleft()
                receiver = self.routers[current]
                receiver.receive_advertisement(origin, router.neighbors)
                for neighbor in receiver.neighbors:
                    if neighbor not in seen:
                        seen.add(neighbor)
                        queue.append(neighbor)

    def recompute(self):
        self.distribute_link_state()
        for router in self.routers.values():
            router.compute_table(self.routers)

    def forward(self, source, destination, packet_id=1, verbose=True):
        if source not in self.routers or destination not in self.routers:
            raise ValueError('Unknown source or destination')
        packet = Packet(packet_id, source, destination)
        current = source
        while current is not None:
            current = self.routers[current].receive_packet(packet, verbose)
        return packet

    def random_failure(self, rng=None):
        rng = rng or random.Random()
        if not self.edges():
            raise ValueError('No links remain')
        router1_id, router2_id, cost = rng.choice(self.edges())
        self.remove_link(router1_id, router2_id)
        return router1_id, router2_id, cost


