
from collections import deque

grid = [
    ["S", ".", "#", "."],
    [".", ".", "#", "."],
    ["#", ".", ".", "."],
    [".", "#", ".", "G"],
]
start = (0, 0)
goal = (3, 3)
queue = deque([[start]])
visited = {start}
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
rows = len(grid)
columns = len(grid[0])
solution = None

while queue:
    path = queue.popleft()
    row, column = path[-1]

    if (row, column) == goal:
        solution = path
        break

    for row_change, column_change in directions:
        next_row = row + row_change
        next_column = column + column_change

        if 0 <= next_row < rows and 0 <= next_column < columns:
            next_position = (next_row, next_column)
            if grid[next_row][next_column] != "#" and next_position not in visited:
                visited.add(next_position)
                queue.append(path + [next_position])

if solution is not None:
    print("Shortest path:", solution)
    print("Total moves:", len(solution) - 1)

    for row, column in solution:
        if grid[row][column] == ".":
            grid[row][column] = "*"

    print("Path on grid:")
    for row in grid:
        print(" ".join(row))
else:
    print("No path found.")

"""
EXPLANATION AND THEORY: This practical uses Breadth-First Search for shortest-path planning in a robot grid. S is the
start, G is the goal, # cells are obstacles, and . cells are free positions. The start and goal
are represented as row-column tuples, and a move to an adjacent cell is a transition with cost
one.

BFS stores complete paths in a deque and removes the oldest path first, so it explores cells
level by level from the start. The directions are Right, Down, Left, and Up. Before extending a
path, the program checks that the neighbor is inside the grid, is not an obstacle, and is not in
the visited set. Adding a cell to visited when it enters the queue prevents repeated exploration
and redundant paths.

The first path that reaches G is a shortest path because BFS explores every position at the
current distance before any position at the next distance. Every move has equal cost, making the
shortest path correspond to the smallest number of moves. The final path is marked using * on a
copy of the grid so S and G remain visible. This is a state-space search practical demonstrating
queue operations, visited states, path storage, obstacle avoidance, shortest-path search, and
grid representation.
"""
