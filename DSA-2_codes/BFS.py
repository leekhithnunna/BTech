from collections import deque
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}
start = 'B'
queue = deque([start])
visited = set([start])
order_of_traversal = []

while queue:
    # Dequeue a node from the front of the queue
    node = queue.popleft()
    order_of_traversal.append(node)
    
    # Iterate through all the adjacent nodes
    for neighbor in graph[node]:
        if neighbor not in visited:
            # Mark the neighbor as visited and enqueue it
            visited.add(neighbor)
            queue.append(neighbor)
print("BFS traversal starting from node", start, ":", order_of_traversal)
