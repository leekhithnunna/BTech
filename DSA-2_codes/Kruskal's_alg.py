import heapq

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, u):
        if self.parent[u] != u:
            self.parent[u] = self.find(self.parent[u])
        return self.parent[u]

    def union(self, u, v):
        root_u = self.find(u)
        root_v = self.find(v)
        if root_u != root_v:
            if self.rank[root_u] > self.rank[root_v]:
                self.parent[root_v] = root_u
            elif self.rank[root_u] < self.rank[root_v]:
                self.parent[root_u] = root_v
            else:
                self.parent[root_v] = root_u
                self.rank[root_u] += 1

def kruskal_algorithm(graph):
    mst = []
    edges = []
    for u in graph:
        for v, cost in graph[u]:
            edges.append((cost, u, v))
    heapq.heapify(edges)

    uf = UnionFind(len(graph))

    while edges and len(mst) < len(graph) - 1:
        cost, u, v = heapq.heappop(edges)
        if uf.find(u) != uf.find(v):
            uf.union(u, v)
            mst.append((u, v, cost))

    return mst

graph = {
    0: [(1, 1), (2, 7), (4, 5)],  # A: B, C, E
    1: [(0, 1), (2, 3)],          # B: A, C
    2: [(0, 7), (1, 3), (3, 4), (4, 10)],  # C: A, B, D, E
    3: [(2, 4), (4, 2)],          # D: C, E
    4: [(0, 5), (2, 10), (3, 2)]  # E: A, C, D
}

mst = kruskal_algorithm(graph)
print("Minimum Spanning Tree:", mst)
