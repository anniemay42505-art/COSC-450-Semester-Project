#main.py
#COSC 450 Final Project Python by Annie Martz
from time import perf_counter

from network import network, weights, heuristic
from BFS import bfs
from DFS import dfs
from DIJKSTRA import dijkstra
from GREEDY import greedy

start = input("Enter the starting computer: ").upper()
goal = input("Enter the destination computer: ").upper()

if start not in network or goal not in network:
    print("Invalid computer name.")
else:
    algorithms = [
        ("BFS", lambda: bfs(network, start, goal)), ("DFS", lambda: dfs(network, start, goal)),
        ("Dijkstra", lambda: dijkstra(network, weights, start, goal)),
        ("Greedy", lambda: greedy(network, heuristic, start, goal))
    ]

    print(f"\nComparing routes from {start} to {goal}\n")

    print(
        f"{'Algorithm':<12}"
        f"{'Route':<25}"
        f"{'Path Length':<15}"
        f"{'Nodes Explored':<17}"
        f"{'Time (ms)':<12}"
        f"{'Cost (ms)':<12}"
    )
    print("-" * 93)

    for name, run_algorithm in algorithms:
        start_time = perf_counter()
        result = run_algorithm()
        end_time = perf_counter()

        if name == "Dijkstra":
            path, explored, cost = result
        elif name == "Greedy":
            path, explored = result
            cost = sum(weights[path[i]][path[i + 1]]
            for i in range(len(path) - 1)
            ) if path else None
        else:
            path, explored = result
            cost = sum(weights[path[i]][path[i + 1]]
            for i in range(len(path) - 1)
            ) if path else None

        elapsed_ms = (end_time - start_time) * 1000

        if path:
            route = " -> ".join(path)
            path_length = len(path) - 1
            cost_display = f"{cost}" if cost is not None else "N/A"
        else:
            route = "No route"
            path_length = "N/A"
            cost_display = "N/A"

        print(
            f"{name:<12}"
            f"{route:<25}"
            f"{str(path_length):<15}"
            f"{explored:<17}"
            f"{elapsed_ms:<12.4f}"
            f"{cost_display:<12}"
        )