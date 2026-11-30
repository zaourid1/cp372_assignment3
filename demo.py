"""Generate a reproducible example and graphical captures."""
import random, time
from pathlib import Path
from main import build_network
from network import Network
from visualizer import visualize_network

def run():
    out=Path(__file__).parent/'screenshots'; out.mkdir(exist_ok=True)
    net=build_network(); net.display_topology(); net.recompute(); net.routers['R1'].display_table()
    print('\nBefore failure:'); p=net.forward('R1','R7')
    visualize_network(net,p.path,save=out/'before.png')
    rng=random.Random(4); delay=rng.uniform(.5,2); print(f'Random delay: {delay:.2f} seconds'); time.sleep(delay)
    a,b,w=net.random_failure(rng); print(f'Failed link: {a}-{b}, cost {w}'); net.recompute(); net.routers['R1'].display_table()
    print('\nAfter failure:'); p=net.forward('R1','R7',2); visualize_network(net,p.path,save=out/'after.png')
    random_net=Network.generate_random(15,42); print('\nRandom topology:'); random_net.display_topology(); visualize_network(random_net,save=out/'random.png')
if __name__=='__main__': run()
