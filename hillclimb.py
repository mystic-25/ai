# Hill Climbing Algorithm Implementation in Python
# ------------------------------------------------
# Hill Climbing is an informed search algorithm that continuously moves
# in the direction of increasing value (uphill) until a peak is reached.

import random

# Define an evaluation function (objective function)
# Example: f(x) = -x^2 + 6x + 5 (we want to maximize this)
def objective_function(x):
    return -x**2 + 6*x + 5

# Hill Climbing algorithm
def hill_climbing(max_iterations=100, step_size=0.1):
    # Start with a random solution (within some range)
    current_x = random.uniform(0, 6)
    current_value = objective_function(current_x)

    print("Hill Climbing Iteration Details:\n")
    print(f"Starting point: x = {current_x:.3f}, f(x) = {current_value:.3f}")

    for i in range(max_iterations):
        # Generate a small random step (neighbor)
        new_x = current_x + random.uniform(-step_size, step_size)
        new_value = objective_function(new_x)

        print(f"Iteration {i+1}: x = {new_x:.3f}, f(x) = {new_value:.3f}")

        # If the new solution is better, move to it
        if new_value > current_value:
            current_x, current_value = new_x, new_value
            print(f"  Moved to better solution -> x = {current_x:.3f}, f(x) = {current_value:.3f}")

    print("\nReached local maximum.")
    return current_x, current_value


# Run the Hill Climbing algorithm
best_x, best_value = hill_climbing()

print("\nBest solution found:")
print(f"x = {best_x:.3f}, f(x) = {best_value:.3f}")
