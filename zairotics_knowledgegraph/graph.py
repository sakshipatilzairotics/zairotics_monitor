class KnowledgeGraph:
    def __init__(self):
        self.nodes = {}
        self.edges = []

    def add_node(self, name, data=None):
        self.nodes[name] = data

    def add_edge(self, from_node, to_node, relation):
        self.edges.append((from_node, to_node, relation))

    def get_connections(self, node_name):
        connections = []
        for f, t, r in self.edges:
            if f == node_name:
                connections.append((t, r))
        return connections