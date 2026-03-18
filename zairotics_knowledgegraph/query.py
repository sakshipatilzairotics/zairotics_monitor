class QueryEngine:
    def __init__(self, graph):
        self.graph = graph

    def find_related(self, node_name):
        return self.graph.get_connections(node_name)