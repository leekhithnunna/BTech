from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

start = 'A'
stack = [start]  # Use a stack for DFS
visited = set([start])
order_of_traversal = []

while stack:
    # Pop a node from the top of the stack
    node = stack.pop()
    order_of_traversal.append(node)
    
    # Iterate through all the adjacent nodes in reverse order
    for neighbor in reversed(graph[node]):
        if neighbor not in visited:
            # Mark the neighbor as visited and push it onto the stack
            visited.add(neighbor)
            stack.append(neighbor)

print("DFS traversal starting from node", start, ":", order_of_traversal)
