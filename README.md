# AI Laboratory Practicals – Python 3

Eight beginner-friendly Artificial Intelligence laboratory experiments for Academic Year 2026–27. Each program is an independent Python 3 script and uses only the Python standard library. The programs follow the supplied laboratory manual's algorithms and the requested filenames.

## Repository structure

```text
AI-Laboratory-Practicals/
├── README.md
├── Group-A/
│   ├── A1_vacuum_cleaner.py
│   ├── A2_model_based_grid.py
│   ├── A3_astar_8puzzle.py
│   └── A4_tower_of_hanoi.py
└── Group-B/
    ├── B1_bfs_robot.py
    ├── B2_dfs_maze.py
    ├── B3_rule_chatbot.py
    └── B4_number_guessing.py
```

## Requirements

- Python 3
- No external packages or dependencies

Check that Python is installed:

```bash
python3 --version
```

## Clone and run

Clone the repository and enter its folder:

```bash
git clone <repository-url>
cd AI-Laboratory-Practicals
```

Run any experiment using `python3` and its path. For example:

```bash
python3 Group-A/A1_vacuum_cleaner.py
```

All commands for the eight experiments are listed below. Run the interactive chatbot and number guessing agent in a terminal so you can enter replies.

## Group A – Part A

### Experiment A1: Simple Reflex Agent for Vacuum Cleaner World

**Aim:** Simulate a simple reflex agent that cleans two rooms using the current room's condition and location.

**Theory concepts:** An agent receives a percept and chooses an action. A simple reflex agent follows condition-action rules without remembering earlier states. The rules here are `Dirty -> SUCK`, `Clean in A -> RIGHT`, and `Clean in B -> LEFT`.

**Algorithm summary:** Start in A with both rooms dirty; check the current room four times; clean if dirty or move to the other room if clean; count cleaning actions.

**Run:**

```bash
python3 Group-A/A1_vacuum_cleaner.py
```

**Expected output:**

```text
Step 1 - Action: SUCK
Step 2 - Action: RIGHT
Step 3 - Action: SUCK
Step 4 - Action: LEFT
Final rooms: {'A': 'Clean', 'B': 'Clean'}
Total cleaning actions: 2
```

**Viva questions**

- What is a simple reflex agent? — An agent that selects an action from its current percept using fixed rules.
- What does `rooms[location]` represent? — The cleanliness status of the room where the agent currently is.
- Why does the agent move LEFT at the final step? — It follows the rule for a clean room B and has no memory-based stopping rule.

### Experiment A2: Model-Based Intelligent Agent for Grid Navigation

**Aim:** Navigate a 4×4 grid by sensing cells and maintaining an internal model.

**Theory concepts:** A model-based agent stores information about its environment. `position` is its current cell, `known` records sensed free/blocked cells, `visited` prevents repeated exploration, and `route` is a stack for backtracking. This is observation-based model updating, not machine-learning training.

**Algorithm summary:** Starting at `(0, 0)`, sense neighbors in Right, Down, Left, Up order. Move to the first known-free unvisited cell. If none is available, pop the route stack and return to the previous cell. Stop at `(3, 3)`.

**Run:**

```bash
python3 Group-A/A2_model_based_grid.py
```

**Expected result:** The agent reaches `(3, 3)`. Its final route is `[(0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (3, 2), (3, 3)]`, with 6 path moves. It also prints movements, backtracking, and the discovered blocked cells.

**Viva questions**

- Why is this agent model-based? — It stores sensed cell information and uses it to choose future actions.
- Why is `route` a stack? — The most recent location is removed first when backtracking.
- What is the difference between `visited` and `known`? — `visited` tracks explored free cells; `known` tracks sensed cells and whether they are blocked or free.

### Experiment A3: A* Search for the 8-Puzzle

**Aim:** Solve the given 8-puzzle using A* search and Manhattan distance.

**Theory concepts:** A state is a tuple of nine tile positions, with `0` as the blank. A* uses `f(n) = g(n) + h(n)`, where `g` counts moves already made and `h` estimates remaining moves. Manhattan distance sums each numbered tile's row and column distance from its goal position. A min-heap prioritizes the lowest estimated total cost.

**Algorithm summary:** Put the start state on a `heapq` priority queue; repeatedly remove the lowest `f` state; generate legal blank moves in Right, Down, Left, Up order; record any lower cost and its parent; reconstruct the path from the goal.

**Run:**

```bash
python3 Group-A/A3_astar_8puzzle.py
```

**Expected result:** The script prints all three states from the initial board to the goal and reports `Total moves: 2`.

**Viva questions**

- What does `g(n)` mean? — The cost from the start to the current state.
- Why is the blank excluded from Manhattan distance? — It is not a numbered tile whose goal position contributes to the heuristic.
- Why save parent states? — To rebuild the solution path after the goal is found.

### Experiment A4: Tower of Hanoi Using State Space Search

**Aim:** Solve the three-disk Tower of Hanoi with Breadth-First Search.

**Theory concepts:** A state is a tuple containing the contents of rods A, B, and C. Only a rod's top disk can move, and a larger disk cannot be put on a smaller one. BFS explores states level by level using a queue; a visited set prevents repeated states.

**Algorithm summary:** Queue the initial rod arrangement and empty move list; remove the oldest state; generate every legal one-disk move; queue unseen states with the move added; stop at the goal state.

**Run:**

```bash
python3 Group-A/A4_tower_of_hanoi.py
```

**Expected result:** The program prints a legal seven-move solution and `Total moves: 7`.

**Viva questions**

- Why use BFS instead of the recursive puzzle solution? — The experiment searches the state space with a queue as required.
- What does the visited set do? — It prevents the same rod arrangement from being explored repeatedly.
- Which disk is at the top in `(3, 2, 1)`? — Disk 1, because the last tuple item is the top.

## Group B – Part B

### Experiment B1: BFS for Robot Path Planning

**Aim:** Find a shortest path for a robot moving through a 4×4 grid with obstacles.

**Theory concepts:** BFS explores positions in increasing distance from the start. With equal movement cost in four directions, the first goal path found is a shortest path. The queue here stores complete paths.

**Algorithm summary:** Queue a path containing only `(0, 0)`; remove the oldest path; add each valid, unvisited, non-obstacle neighbor; stop when the path ends at `(3, 3)`; mark its free cells with `*`.

**Run:**

```bash
python3 Group-B/B1_bfs_robot.py
```

**Expected result:** A shortest path of 6 moves is printed and marked on the grid.

**Viva questions**

- Why does BFS find a shortest path here? — It explores paths in increasing number of moves and every move has equal cost.
- What is stored in the queue? — Complete candidate paths, each represented as a list of positions.
- Why mark a position visited when adding it to the queue? — To avoid adding it to the queue more than once.

### Experiment B2: DFS for Maze Solving

**Aim:** Solve the maze using recursive Depth-First Search and backtracking.

**Theory concepts:** DFS follows one branch deeply before trying another. Recursion represents each move as a function call. `path.pop()` removes a dead-end cell from the current route; `visited` still records that it was explored.

**Algorithm summary:** Visit the current free, unvisited cell and add it to `path`; if it is the goal, succeed; otherwise recursively try Right, Down, Left, Up. If all branches fail, print the backtrack and pop the cell.

**Run:**

```bash
python3 Group-B/B2_dfs_maze.py
```

**Expected result:** The program prints visited positions and backtracking operations, then prints a valid path with 6 moves and the maze marked using `*`.

**Viva questions**

- Is DFS guaranteed to find a shortest path? — No. It finds a valid path but may not find the shortest one.
- What does the recursive call do? — It explores the next neighboring position using the same search rules.
- Why is a visited set needed? — It prevents revisiting cells and looping indefinitely.

### Experiment B3: Simple Chatbot Using Rules and Pattern Matching

**Aim:** Respond to a small set of predefined messages using string matching and conditional rules.

**Theory concepts:** A rule-based chatbot uses responses written in advance. `lower()` makes matching case-insensitive, `strip()` removes surrounding whitespace, and `in` checks whether a phrase occurs in the message.

**Algorithm summary:** Repeatedly read a message, normalize it, check the goodbye rule and then each known pattern in order, and print the matching response or a default response.

**Run:**

```bash
python3 Group-B/B3_rule_chatbot.py
```

**Expected interaction:**

```text
You: hello
Bot: Hi! How can I help you?
You: how are you
Bot: I am fine. Thank you!
You: what is ai
Bot: AI stands for Artificial Intelligence.
You: bye
Bot: Goodbye! Have a nice day!
```

**Viva questions**

- Does this chatbot learn new responses? — No, it uses fixed rules written by the programmer.
- Why convert the message to lowercase? — So matching works regardless of letter case.
- What does `break` do after `bye`? — It exits the conversation loop.

### Experiment B4: Number Guessing Agent Using Higher/Lower Feedback

**Aim:** Guess a user-selected number from 1 to 10 using binary-search logic.

**Theory concepts:** The agent maintains the possible range using `low` and `high`. The expression `(low + high) // 2` gives the middle integer. Feedback removes the impossible part of the range.

**Algorithm summary:** Guess the midpoint and ask for Higher, Lower, or Correct. Update `low` or `high` from valid feedback. Count guesses, ignore invalid feedback in the attempt count, and report inconsistent feedback if the range becomes empty.

**Run:**

```bash
python3 Group-B/B4_number_guessing.py
```

For the example secret number 7, enter `Higher`, `Lower`, `Higher`, and `Correct` for guesses 5, 8, 6, and 7. The result is `Total attempts: 4`.

**Viva questions**

- Why is `//` used? — It performs floor division and returns an integer midpoint.
- What does Higher feedback mean? — The secret is greater than the current guess, so the new lower bound is `guess + 1`.
- When is feedback inconsistent? — When the remaining range becomes empty (`low > high`).
