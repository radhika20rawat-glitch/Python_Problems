from itertools import permutations

# Distance matrix: rows and columns represent cities A, B, C, D.
# Replace these values with the distances from your experiment.
cities = ["A", "B", "C", "D"]
distance = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

start = 0
best_cost = float("inf")
best_route = None

for order in permutations(range(1, len(cities))):
    route = (start,) + order + (start,)
    cost = sum(distance[route[i]][route[i + 1]] for i in range(len(route) - 1))

    if cost < best_cost:
        best_cost = cost
        best_route = route

print("Shortest route:", " -> ".join(cities[i] for i in best_route))
print("Minimum travelling cost:", best_cost)
