import heapq

def prims_algorithm(graph, start_node):
    mst = []  # Minimum Spanning Tree
    visited = set([start_node])
    edges = [(cost, start_node, to) for to, cost in graph[start_node]]
    heapq.heapify(edges)

    while edges:
        cost, frm, to = heapq.heappop(edges)
        if to not in visited:
            visited.add(to)
            mst.append((frm, to, cost))

            for to_next, cost in graph[to]:
                if to_next not in visited:
                    heapq.heappush(edges, (cost, to, to_next))
    
    return mst

graph = {
    'A': [('C', 3)],
    'B': [('C', 10), ('D', 4)],
    'C': [('A', 3), ('B', 10), ('D', 2), ('E', 6)],
    'D': [('B', 4), ('C', 2), ('E', 1)],
    'E': [('D', 1), ('C', 6)]
}

mst = prims_algorithm(graph, 'A')
print("Minimum Spanning Tree:", mst)
