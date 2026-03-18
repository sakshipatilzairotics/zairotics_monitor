import networkx as nx
import matplotlib.pyplot as plt

class GraphVisualizer:
    def __init__(self, graph):
        self.graph = graph

    def draw(self):
        G = nx.DiGraph()

        # Add nodes
        for node in self.graph.nodes:
            G.add_node(node)

        # Add edges
        for from_node, to_node, relation in self.graph.edges:
            G.add_edge(from_node, to_node, label=relation)

        # Layout
        pos = nx.spring_layout(G)

        # Draw nodes and edges
        nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=2000, arrows=True)

        # Draw edge labels
        edge_labels = nx.get_edge_attributes(G, "label")
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

        plt.title("Zairotics Knowledge Graph")
        plt.show()