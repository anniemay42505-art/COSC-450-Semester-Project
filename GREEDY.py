#greedy.py
#Greedy Best First Algorithm Logic

import heapq


def greedy(network, heuristic, start, goal):
    #store remaining cost, computer, path
    priority_queue = [(heuristic[start], start, [start])]

    visited = {start}
    nodes_explored = 0

    while priority_queue:
        estimate, current, path = heapq.heappop(priority_queue)
        nodes_explored += 1

        #reached destination?
        if current == goal:
            return path, nodes_explored

        #explore connected computers
        for neighbor in network[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]

                heapq.heappush(
                    priority_queue,
                    (heuristic[neighbor], neighbor, new_path)
                )

    return None, nodes_explored