# # COSC450_PythonImplementation

**Route and Path Finder in Python and Prolog**

Annie Martz and Mike Gloekler

## Programming Language Used

- Python

## Compiler/interpreter and version

- Python 3.x
- PyCharm (Python IDE)

## Required libraries or dependencies

- Python 3.x
- `collections.deque` – Used to implement the queue in Breadth-First Search.
- `heapq` – Used to implement priority queues in Dijkstra's Algorithm and Greedy Best-First Search.
- `time.perf_counter` – Used to measure the execution time of each search algorithm.

*All required libraries are included in Python's standard library. No additional installations are necessary.*

## Instructions for compiling and running the program

1. Make sure Python is installed on your computer. You can verify the installation by entering `python --version` in the terminal.
2. Download or clone the project repository and open the project folder in PyCharm or another Python IDE.
3. Make sure all Python files are located in the same project directory:
   - `main.py`
   - `network.py`
   - `BFS.py`
   - `DFS.py`
   - `DIJKSTRA.py`
   - `GREEDY.py`
4. Open the terminal in the project directory.
5. Enter `python main.py` to run the program.
6. You will be prompted to enter the starting and destination computers, ranging from A to F.
7. Once both computers are entered, the program will execute all four search algorithms and display a comparison of their results.

## Implemented features

- **Breadth-First Search (BFS):** Explores a network using a queue to find a path from the starting computer to the destination.
- **Depth-First Search (DFS):** Explores one path as far as possible before backtracking and exploring other paths using a stack.
- **Dijkstra's Algorithm:** Finds the lowest-cost route by considering the latency costs between connected computers. Uses a priority queue to explore the lowest-cost routes first.
- **Greedy Best-First Search:** Uses heuristic estimates to determine which computer to explore next based on its estimated distance to the destination.
- **Route Comparison:** Displays the results of all four algorithms, including the route taken, total path length, number of nodes explored, execution time, and total latency cost.

## Sample Input and Output

**Sample Input**

User enters A as the starting computer and F as the destination computer.

**Sample Output**

Computer Network Search Comparison

| Algorithm | Route | Path Length | Nodes Explored | Time (ms) | Cost (ms) |
|---|---|---:|---:|---:|---:|
| BFS | A → B → D → F | 3 | 6 | (varies) | 12 |
| DFS | A → C → E → F | 3 | 4 | (varies) | 12 |
| Dijkstra | A → B → D → F | 3 | 6 | (varies) | 12 |
| Greedy | A → C → E → F | 3 | 4 | (varies) | 12 |

*Execution times vary depending on hardware and runtime conditions.*

## Known Limitations or Incomplete Features

- The network only contains six computers (A–F).
- Network connections, latency costs, and heuristic values are predefined.
- Heuristic values used for Greedy Best-First Search are designed around computer F as the destination.
- The program requires the user to enter valid computer names (A–F).
- Execution times vary depending on hardware and runtime conditions.