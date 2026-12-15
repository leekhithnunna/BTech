import random

dist_mat = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

def total_dist(path):
    total = 0
    for i in range(len(path) - 1):
        total += dist_mat[path[i]][path[i+1]]
    total += dist_mat[path[-1]][path[0]]  
    return total

def hill_climbing_tsp(num_cities, max_iterations=10000):
    current_path = list(range(num_cities))  
    current_dist = total_dist(current_path)

    for _ in range(max_iterations):
        neighbor_path = current_path.copy()
        i, j = random.sample(range(num_cities), 2)
        neighbor_path[i], neighbor_path[j] = neighbor_path[j], neighbor_path[i]
        neighbor_distance = total_dist(neighbor_path)

        if neighbor_distance < current_dist:
            current_path = neighbor_path
            current_dist = neighbor_distance
    return current_path

def main():
    num_cities = 4  
    solution = hill_climbing_tsp(num_cities)
    print("Optimal path:", solution)
    print("Total distance:", total_dist(solution))

if __name__ == "__main__":
    main()
