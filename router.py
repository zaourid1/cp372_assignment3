"""
computer network: weighted, undirected graph
defining a Router class
"""

from djikstra import dijkstra, reconstruct

class Router:

    def __init__(self, router_id):
        
        self.router_id = router_id

        self.neighbors = {}

        self.routing_table = {}
        self.link_state_db = {}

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
        print(f'Router {self.router_id}: {self.neighbors}')

    def receive_advertisement(self, origin, links):
        self.link_state_db[origin] = dict(links)

    def compute_table(self, destinations):
        distances, previous = dijkstra(self.link_state_db, self.router_id)
        self.routing_table = {}
        for destination in destinations:
            if destination == self.router_id:
                continue
            path = reconstruct(previous, self.router_id, destination)
            self.routing_table[destination] = {
                'next_hop': path[1] if path else None,
                'cost': distances.get(destination, float('inf')),
                'path': path,
            }

    def display_table(self):
        print(f'Routing table for {self.router_id}')
        print(f'{"Destination":<14}{"Next hop":<12}Cost')
        for destination, row in self.routing_table.items():
            print(f'{destination:<14}{str(row["next_hop"] or "-"):<12}{row["cost"]}')

    def receive_packet(self, packet, verbose=True):
        """Process a packet and return the next-hop ID, or None."""
        if self.router_id in packet.path:
            raise RuntimeError('Forwarding loop detected')
        if packet.path:
            packet.hop_count += 1
            packet.total_cost += self.neighbors[packet.path[-1]]
        packet.path.append(self.router_id)
        if verbose:
            print(f'Packet.{packet.packet_id} received by {self.router_id}')
        if self.router_id == packet.destination:
            packet.delivered = True
            if verbose:
                print(f'Forwarding Path for Packet.{packet.packet_id}: ' + ' -> '.join(packet.path))
                print(f'Hop Count: {packet.hop_count}\nTotal Cost: {packet.total_cost}')
            return None
        row = self.routing_table.get(packet.destination, {})
        next_hop = row.get('next_hop')
        if next_hop is None and verbose:
            print('Packet dropped: destination unreachable')
        return next_hop
