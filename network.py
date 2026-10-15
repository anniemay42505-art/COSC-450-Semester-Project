#network.py
#network, weights, and latency to each node

#computers and their connections
network = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "E"],
    "D": ["B", "F"],
    "E": ["C", "F"],
    "F": ["D", "E"]
}

#latency costs between computers (millisec)
weights = {
    "A": {"B": 4, "C": 2},
    "B": {"A": 4, "D": 5},
    "C": {"A": 2, "E": 8},
    "D": {"B": 5, "F": 3},
    "E": {"C": 8, "F": 2},
    "F": {"D": 3, "E": 2}
}

#estimated latency to computer F (millisec)
heuristic = {
    "A": 7,
    "B": 6,
    "C": 5,
    "D": 3,
    "E": 2,
    "F": 0
}

