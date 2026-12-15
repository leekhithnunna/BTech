import copy
from heapq import heappush, heappop

size = 3
moves = [(1, 0), (0, -1), (-1, 0), (0, 1)]

class Node:
    def __init__(self, parent, matrix, empty_pos, cost, level):
        self.parent, self.matrix, self.empty_pos, self.cost, self.level = parent, matrix, empty_pos, cost, level

    def __lt__(self, other):
        return self.cost < other.cost

def calculate_cost(matrix, goal):
    return sum(matrix[i][j] != goal[i][j] and matrix[i][j] != 0 for i in range(size) for j in range(size))

def create_node(matrix, empty_pos, new_pos, level, parent, goal):
    new_matrix = copy.deepcopy(matrix)
    x1, y1, x2, y2 = *empty_pos, *new_pos
    new_matrix[x1][y1], new_matrix[x2][y2] = new_matrix[x2][y2], new_matrix[x1][y1]
    return Node(parent, new_matrix, new_pos, calculate_cost(new_matrix, goal), level)

def print_matrix(matrix):
    for row in matrix:
        print(" ".join(map(str, row)))
    print()

def print_solution_path(node):
    if node:
        print_solution_path(node.parent)
        print_matrix(node.matrix)

def solve_puzzle(initial, empty_pos, goal):
    pq = [Node(None, initial, empty_pos, calculate_cost(initial, goal), 0)]

    while pq:
        min_node = heappop(pq)
        if min_node.cost == 0:
            print("Solution Path:")
            print_solution_path(min_node)
            return

        for move in moves:
            new_pos = [min_node.empty_pos[0] + move[0], min_node.empty_pos[1] + move[1]]
            if 0 <= new_pos[0] < size and 0 <= new_pos[1] < size:
                heappush(pq, create_node(min_node.matrix, min_node.empty_pos, new_pos, min_node.level + 1, min_node, goal))

initial_state = [[1, 2, 3], [5, 6, 0], [7, 8, 4]]
goal_state = [[1, 2, 3], [5, 8, 6], [0, 7, 4]]
empty_position = [1, 2]

print("Initial State:"); print_matrix(initial_state)
print("Goal State:"); print_matrix(goal_state)
print("\nSolving the puzzle...\n")
solve_puzzle(initial_state, empty_position, goal_state)
