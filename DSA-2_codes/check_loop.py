from collections import defaultdict

class Check:
    def __init__(self, vertices):
        self.vertices = vertices
        self.adjacency_list = defaultdict(list)

    def add_edge(self, source, destination):
        if source == destination:
            print(f"Self-loop detected. Edge not added: {source} -> {destination}")
            return
        if destination in self.adjacency_list[source]:
            print(f"Parallel edge detected. Edge not added: {source} -> {destination}")
            return
        self.adjacency_list[source].append(destination)
        self.adjacency_list[destination].append(source)

    def print_graph(self):
        for vertex in range(self.vertices):
            print(f"Vertex {vertex}:", end="")
            for node in self.adjacency_list[vertex]:
                print(f" -> {node}", end="")
            print()

if __name__ == "__main__":
    vertices = 5
    edges = 10
    graph = Check(vertices)
    edge_list = [
        [0, 1], [0, 2], [0, 3], [0, 4],
        [1, 2], [1, 3], [1, 4],
        [2, 3], [2, 4],
        [3, 4]
    ]
    for i in range(edges):
        graph.add_edge(edge_list[i][0], edge_list[i][1])

    graph.add_edge(0, 0)  # Self-loop
    graph.add_edge(1, 1)  # Self-loop
    graph.add_edge(0, 1)  # Parallel edge
    graph.add_edge(2, 3)  # Parallel edge
    graph.print_graph()
