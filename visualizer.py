"""Display topology and animate the actual packet path, without computing routes."""
import networkx as nx
import matplotlib.pyplot as plt

def visualize_network(network, path=None, animate=False, save=None):
    graph = nx.Graph()
    graph.add_nodes_from(network.routers)
    graph.add_weighted_edges_from(network.edges())
    pos = nx.spring_layout(graph, seed=42, weight=None)
    fig, ax = plt.subplots(figsize=(9, 6))
    path = path or []
    def draw(count):
        ax.clear()
        nx.draw_networkx(graph, pos, ax=ax, node_color='#b9d9ef', node_size=850, edge_color='#9ca3af', font_size=9)
        nx.draw_networkx_edge_labels(graph, pos, ax=ax, edge_labels=nx.get_edge_attributes(graph,'weight'), font_size=9)
        active = path[:count]
        edges = [(a,b) for a,b in zip(active,active[1:]) if graph.has_edge(a,b)]
        if edges:
            nx.draw_networkx_edges(graph,pos,ax=ax,edgelist=edges,edge_color='#16834b',width=4)
        if active:
            nx.draw_networkx_nodes(graph,pos,ax=ax,nodelist=[active[-1]],node_color='#f6ad55',node_size=850)
            nx.draw_networkx_labels(graph,pos,ax=ax,font_size=9)
        ax.set_title('CP372 | Routing simulator' + (' — ' + ' → '.join(active) if active else ''))
        ax.axis('off')
    if animate and path and not save:
        plt.show(block=False)
        for count in range(1,len(path)+1):
            if not plt.fignum_exists(fig.number):
                return
            draw(count)
            plt.pause(0.6)
    draw(len(path))
    if save:
        fig.savefig(save,dpi=150,bbox_inches='tight')
        plt.close(fig)
    else:
        plt.show()
