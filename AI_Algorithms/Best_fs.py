from queue import PriorityQueue

graph = {
    'S': [('A', 9), ('B', 7), ('C', 8)],
    'A': [],
    'B': [('D', 8), ('H', 6)],
    'C': [],
    'D': [],
    'H': [('F', 6), ('G', 3)],
    'F': [],
    'G': [('E', 0)],
    'E': []  
}
heuristic = {
    'S': 10,
    'A': 9,
    'B': 7,
    'C': 8,
    'D': 8,
    'H': 6,
    'F': 6,
    'G': 3,
    'E': 0  
}
def best_first_search(start, goal):
    visited = set()  
    pq = PriorityQueue()  
    pq.put((heuristic[start], start))  
    while not pq.empty():
        h_value, current_node = pq.get()

        if current_node == goal:
            print(f"Goal node {goal} found!")
            return

        if current_node not in visited:
            print(f"Visiting node {current_node} with heuristic value {h_value}")
            visited.add(current_node)

            for neighbor, h in graph[current_node]:
                if neighbor not in visited:
                    pq.put((heuristic[neighbor], neighbor))
    print("Goal node not found!")

start_node = 'S'
goal_node = 'E'
best_first_search(start_node, goal_node)