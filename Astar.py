# A* Search Algorithm Implementation in Python
# ---------------------------------------------
# A* is an informed search algorithm that uses both:
#   - the actual cost from start to current node (g)
#   - the estimated cost from current node to goal (h)
# It uses a heuristic function to guide the search more efficiently.

from queue import PriorityQueue

# Define the graph as an adjacency list with costs
graph = {
    'A': {'B': 1, 'C': 3},
    'B': {'D': 1, 'E': 5},
    'C': {'F': 2},
    'D': {},
    'E': {'F': 1},
    'F': {}
}

# Define heuristic values for each node (estimated cost to reach goal)
heuristic = {
    'A': 6,
    'B': 4,
    'C': 2,
    'D': 4,
    'E': 1,
    'F': 0
}

def a_star(graph, start, goal, heuristic):
    open_list = PriorityQueue()
    open_list.put((0, [start]))  # (total cost, path)
    visited = set()
    iteration = 1

    print("A* Search Iteration Details:\n")

    while not open_list.empty():
        total_cost, path = open_list.get()
        node = path[-1]

        print(f"Iteration {iteration}:")
        print(f"  Current Path: {path}")
        print(f"  Total (f) = g + h = {total_cost}")
        iteration += 1

        if node == goal:
            print("\nGoal reached!")
            return path

        if node not in visited:
            visited.add(node)
            for neighbor, cost in graph[node].items():
                if neighbor not in visited:
                    # g = actual cost so far
                    g = path_cost(graph, path)
                    # f = g + h
                    f = g + cost + heuristic[neighbor]
                    new_path = list(path)
                    new_path.append(neighbor)
                    open_list.put((f, new_path))
                    print(f"  Added to queue: {new_path} with f={f}")
            print("-" * 40)
    return None


# Helper function to calculate total path cost (g)
def path_cost(graph, path):
    total = 0
    for i in range(len(path) - 1):
        total += graph[path[i]][path[i+1]]
    return total


# Main program
start = 'A'
goal = 'F'

result = a_star(graph, start, goal, heuristic)

# Display final path
if result:
    print("\nFinal Path Found:", " -> ".join(result))
else:
    print("\nNo path found between", start, "and", goal)
