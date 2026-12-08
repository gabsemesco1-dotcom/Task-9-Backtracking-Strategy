
# Task 9: Backtracking Strategy
# Logistics Courier Load Optimization

capacity = 10

packages = [
    {"name": "Package 1", "weight": 2, "profit": 6},
    {"name": "Package 2", "weight": 3, "profit": 8},
    {"name": "Package 3", "weight": 5, "profit": 12},
    {"name": "Package 4", "weight": 6, "profit": 15}
]

n = len(packages)

best_profit = 0
best_packages = []
nodes_explored = 0
branches_pruned = 0

# Calculate the maximum remaining profit
remaining_profit = [0] * (n + 1)

for i in range(n - 1, -1, -1):
    remaining_profit[i] = (
        remaining_profit[i + 1] + packages[i]["profit"]
    )


def backtrack(index, current_weight, current_profit, selected):

    global best_profit, best_packages
    global nodes_explored, branches_pruned

    nodes_explored += 1

    # Pruning 1: Exceeding truck capacity
    if current_weight > capacity:
        branches_pruned += 1
        return

    # Pruning 2: Cannot improve the best profit
    if current_profit + remaining_profit[index] <= best_profit:
        branches_pruned += 1
        return

    # All packages have been considered
    if index == n:

        if current_profit > best_profit:
            best_profit = current_profit
            best_packages = selected.copy()

        return

    # Option 1: Include the current package
    backtrack(
        index + 1,
        current_weight + packages[index]["weight"],
        current_profit + packages[index]["profit"],
        selected + [packages[index]]
    )

    # Option 2: Exclude the current package
    backtrack(
        index + 1,
        current_weight,
        current_profit,
        selected
    )


# Start the backtracking algorithm
backtrack(0, 0, 0, [])

# Display results
print("===== OPTIMAL LOGISTICS SOLUTION =====")

print("\nSelected Packages:")

for package in best_packages:
    print(
        f'{package["name"]}: '
        f'{package["weight"]} kg, '
        f'Profit ${package["profit"]}'
    )

total_weight = sum(p["weight"] for p in best_packages)

print("\nTotal Weight:", total_weight, "kg")
print("Total Profit: $", best_profit)

print("\nNodes Explored:", nodes_explored)
print("Branches Pruned:", branches_pruned)
print("Truck Capacity:", capacity, "kg")