# Group B - Experiment 1: Robot Path Planning using BFS

from collections import deque

grid = [
    ["S", ".", "#", "."],
    [".", ".", "#", "."],
    ["#", ".", ".", "."],
    [".", "#", ".", "G"],
]
start = (0, 0)
goal = (3, 3)
queue = deque([[start]])  # The queue stores complete paths.
visited = {start}
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # Right, Down, Left, Up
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
