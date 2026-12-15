def can_assign_color(vertex, assigned_color, adjacency_matrix, colors):
    for adjacent_vertex in range(len(adjacency_matrix)):
        if adjacency_matrix[vertex][adjacent_vertex] == 1 and colors[adjacent_vertex] == assigned_color:
            return False
    return True

def assign_colors(vertex_index, adjacency_matrix, max_colors, colors):
    if vertex_index == len(adjacency_matrix):
        return True

    for color_choice in range(1, max_colors + 1):
        if can_assign_color(vertex_index, color_choice, adjacency_matrix, colors):
            colors[vertex_index] = color_choice
            if assign_colors(vertex_index + 1, adjacency_matrix, max_colors, colors):
                return True
            colors[vertex_index] = 0  

    return False

def solve_graph_coloring(adjacency_matrix, max_colors):
    total_vertices = len(adjacency_matrix)
    colors_assigned = [0] * total_vertices
    if assign_colors(0, adjacency_matrix, max_colors, colors_assigned):
        return colors_assigned
    return 0

graph = [
    [0, 1, 1, 1],
    [1, 0, 1, 0],
    [1, 1, 0, 1],
    [1, 0, 1, 0]
]

num_colors = 3
solution = solve_graph_coloring(graph, num_colors)
print("Color Assignment:", solution)