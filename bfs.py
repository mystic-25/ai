# Breadth-First Search (BFS) Implementation in Python
# ---------------------------------------------------
# This version displays every iteration of the search process.

from collections import deque

def bfs(graph, start, goal):
    visited = []
    queue = deque([[start]])
    iteration = 1  # To count the number of iterations

    print("BFS Iteration Details:\n")

    while queue:
        print(f"Iteration {iteration}:")
        path = queue.popleft()
        node = path[-1]
        print(f"  Current Path: {path}")
        print(f"  Node being explored: {node}")

        if node not in visited:
            visited.append(node)
            print(f"  Visited Nodes: {visited}")

            if node == goal:
                print("\nGoal reached!")
                return path

            # Enqueue all unvisited neighbors
            for neighbour in graph.get(node, []):
                if neighbour not in visited:
                    new_path = list(path)
                    new_path.append(neighbour)
                    queue.append(new_path)
                    print(f"  Added new path to queue: {new_path}")

        print(f"  Queue Status: {list(queue)}")
        print("-" * 40)
        iteration += 1

    return None


# Define the graph (Adjacency List)
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

# Define start and goal
start = 'A'
goal = 'F'

# Run BFS
result = bfs(graph, start, goal)

# Final output
if result:
    print("\nFinal Path Found:", " -> ".join(result))
else:
    print("\nNo path found between", start, "and", goal)
