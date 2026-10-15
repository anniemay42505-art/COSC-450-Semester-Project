#dfs.py
#Depth First Search Logic

def dfs(network, start, goal):
    #stores current computer and path to it
    stack = [(start, [start])]

    #computers we've visited
    visited = {start}

    #computers explored
    nodes_explored = 0

    while stack:
        current, path = stack.pop()
        nodes_explored += 1

        #reached the destination?
        if current == goal:
            return path, nodes_explored

        #explore connections
        for neighbor in network[current]:
            if neighbor not in visited:
                visited.add(neighbor)

                #extend current path
                new_path = path + [neighbor]

                #add neighbor
                stack.append((neighbor, new_path))

    #no path found
    return None, nodes_explored

