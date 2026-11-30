import unittest
import networkx as nx
from main import build_network
from network import Network

class SimulatorTests(unittest.TestCase):
    def check_network(self, net):
        net.recompute()
        g=nx.Graph(); g.add_nodes_from(net.routers); g.add_weighted_edges_from(net.edges())
        for a,r in net.routers.items():
            for b,w in r.neighbors.items(): self.assertEqual(net.routers[b].neighbors[a],w)
            self.assertEqual(set(r.link_state_db),net.reachable(a))
            for b,row in r.routing_table.items():
                packet=net.forward(a,b,verbose=False)
                if nx.has_path(g,a,b):
                    self.assertTrue(packet.delivered)
                    self.assertEqual(packet.total_cost,nx.shortest_path_length(g,a,b,weight='weight'))
                    self.assertEqual(row['cost'],packet.total_cost)
                    self.assertEqual(packet.hop_count,len(packet.path)-1)
                else:
                    self.assertFalse(packet.delivered)
                    self.assertEqual(row['cost'],float('inf'))
    def test_fixed(self):
        net=build_network(); self.assertEqual(len(net.edges()),15); self.check_network(net)
    def test_random(self):
        for n in (10,20,50):
            for seed in range(3):
                net=Network.generate_random(n,seed); self.assertTrue(net.is_connected()); self.assertLess(len(net.edges()),n*(n-1)//2); self.check_network(net); net.random_failure(); self.assertTrue(net.is_connected()); self.check_network(net)
    def test_partition(self):
        net=build_network()
        for b in list(net.routers['R1'].neighbors): net.remove_link('R1',b)
        self.check_network(net)
    def test_same_router(self):
        net=build_network(); net.recompute(); p=net.forward('R1','R1',verbose=False); self.assertTrue(p.delivered); self.assertEqual(p.hop_count,0)
if __name__=='__main__': unittest.main()
