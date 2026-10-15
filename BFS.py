#bfs.py
#Breadth First Search Logic

from collections import deque

def bfs(network, start, goal):
    queue = deque([(start, [start])])
    visited = {start}
    nodes_explored = 0

    while queue:
        current, path = queue.popleft()
        nodes_explored += 1

        if current == goal:
            return path, nodes_explored

        for neighbor in network[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]
                queue.append((neighbor, new_path))

    return None, nodes_explored