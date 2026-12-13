# Graph represented as an adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()

    visited.add(start)
    print(start, end=" ")

    for neighbour in graph.get(start, []):
        if neighbour not in visited:
            dfs(graph, neighbour, visited)

start_node = input("Enter starting node (A-F): ").strip().upper()
if start_node in graph:
    print("DFS Traversal:", end=" ")
    dfs(graph, start_node)
    print()
else:
    print("Invalid starting node.")
