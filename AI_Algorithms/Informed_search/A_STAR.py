import heapq

def a_star(maze):
    n = len(maze)
    m = len(maze[0])

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    open_set = []
    heapq.heappush(open_set, (0, (0, 0)))  

    g_cost = [[float('inf')] * m for _ in range(n)]
    g_cost[0][0] = 0

    def heuristic(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    visited = set()

    while open_set:
        current_cost, current = heapq.heappop(open_set)
        row, col = current

        if current == (n - 1, m - 1):
            return g_cost[row][col]

        if current in visited:
            continue

        visited.add(current)

        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc

            if 0 <= new_row < n and 0 <= new_col < m and maze[new_row][new_col] == 0:

                tentative_g_cost = g_cost[row][col] + 1

                if tentative_g_cost < g_cost[new_row][new_col]:
                    g_cost[new_row][new_col] = tentative_g_cost
                    total_cost = tentative_g_cost + heuristic((new_row, new_col), (n - 1, m - 1))
                    heapq.heappush(open_set, (total_cost, (new_row, new_col)))

    return -1  

maze_input = [
    [0, 1, 0],  
    [0, 0, 0],
    [1, 1, 0]
]

shortest_path_cost = a_star(maze_input)

print(shortest_path_cost)  