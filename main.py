#main.py
#COSC 450 Final Project Python by Annie Martz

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
    print("\nChoose a Search Algorithm to use:")
    print("A. Breadth-First Search (BFS)")
    print("B. Depth-First Search (DFS)")
    print("C. Dijkstra's Algorithm")
    print("D. Greedy Best-First Search")

    choice = input("Enter your algorithm (A-D):").upper()

    total_cost = None

    if choice == "A":
        path, explored = bfs(network, start, goal)
    elif choice == "B":
        path, explored = dfs(network, start, goal)
    elif choice == "C":
        path, explored, total_cost = dijkstra(network, weights, start, goal)
    elif choice == "D":
        path, explored = greedy(network, heuristic, start, goal)

    if path is None:
        print("No route found.")
    else:
        print("Route:", " -> ".join(path))
        print("Path length:", len(path) - 1, "edges")
        print("Nodes explored:", explored)

        if total_cost is not None:
            print("Total latency cost:", total_cost, "ms")
