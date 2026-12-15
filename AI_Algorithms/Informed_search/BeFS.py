from collections import deque

def is_valid_move(grid, visited, row, col):
    return (0 <= row < len(grid) and
            0 <= col < len(grid[0]) and
            grid[row][col] != 1 and  
            not visited[row][col])

def bfs_shortest_path(grid, start, end):
    n = len(grid)
    m = len(grid[0])

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    queue = deque([(*start, 0)])  
    visited = [[False for _ in range(m)] for _ in range(n)]
    visited[start[0]][start[1]] = True

    while queue:
        row, col, dist = queue.popleft()

        if (row, col) == end:
            return dist

        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc

            if is_valid_move(grid, visited, new_row, new_col):
                visited[new_row][new_col] = True
                queue.append((new_row, new_col, dist + 1))

    return -1  

input_matrix = [
    ['S', 0, 0],
    [1, 1, 0],
    [0, 0, 'E']
]

n = len(input_matrix)
m = len(input_matrix[0])
grid = []
start = None
end = None

for i in range(n):
    row = []
    for j in range(m):
        if input_matrix[i][j] == 'S':
            row.append(0)
            start = (i, j)  
        elif input_matrix[i][j] == 'E':
            row.append(0)
            end = (i, j)  
        else:
            row.append(input_matrix[i][j])  
    grid.append(row)

shortest_path_length = bfs_shortest_path(grid, start, end)
print(shortest_path_length)