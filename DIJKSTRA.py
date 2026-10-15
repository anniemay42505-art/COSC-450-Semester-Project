#dijkstra.py
#Dijkstra's Algorithm Logic

import heapq

def dijkstra(network, weights, start, goal):
    #store cost, current computer, path
    priority_queue = [(0, start, [start])]

    #cheapest cost found for each computer
    best_cost = {start: 0}

    nodes_explored = 0

    while priority_queue:
        cost, current, path = heapq.heappop(priority_queue)

        #ignore old route
        if cost > best_cost[current]:
            continue

        nodes_explored += 1

        #reached destination?
        if current == goal:
            return path, nodes_explored, cost

        #examine connected computers
        for neighbor in network[current]:
            new_cost = cost + weights[current][neighbor]

            if new_cost < best_cost.get(neighbor, float("inf")):
                best_cost[neighbor] = new_cost
                new_path = path + [neighbor]

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbor, new_path)
                )

    return None, nodes_explored, float("inf")