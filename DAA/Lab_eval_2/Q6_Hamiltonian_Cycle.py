def is_feasible(next_node, position, curr_line, adjacency_matrix):
    prev_node = curr_line[position - 1]
    if adjacency_matrix[prev_node][next_node] == 0:
        return False
    if next_node in curr_line:
        return False
    return True

def search_hamiltonian(adjacency_matrix, curr_line, position):
    total_nodes = len(adjacency_matrix)
    if position == total_nodes:
        return adjacency_matrix[curr_line[-1]][curr_line[0]] == 1

    for candidate in range(1, total_nodes):
        if is_feasible(candidate, position, curr_line, adjacency_matrix):
            curr_line[position] = candidate
            if search_hamiltonian(adjacency_matrix, curr_line, position + 1):
                return True
            curr_line[position] = -1  
    return False

def h_cycle(g):
    n = len(g)
    path = [-1] * n
    path[0] = 0
    if not search_hamiltonian(g, path, 1):  
        print("No Hamiltonian Cycle")
        return
    path.append(path[0])
    print("Cycle:", ' -> '.join(map(str, path)))

g1 = [
    [0, 1, 0, 1, 0],
    [1, 0, 0, 1, 1],
    [0, 0, 0, 1, 0],
    [1, 1, 1, 0, 1],
    [0, 1, 0, 1, 0]
]
g2 = [
    [0, 1, 0, 1, 0],
    [1, 0, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 1, 0, 1],
    [0, 0, 0, 1, 0]
]

print("Graph 1:")
h_cycle(g1)
print("Graph 2:")
h_cycle(g2)