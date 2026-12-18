
maze = [
    ["S", ".", ".", "#"],
    [".", "#", ".", "."],
    [".", ".", "#", "#"],
    ["#", ".", ".", "G"],
]
rows = len(maze)
columns = len(maze[0])
visited = set()
path = []
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def depth_first_search(row, column):
    if not (0 <= row < rows and 0 <= column < columns):
        return False
    if maze[row][column] == "#" or (row, column) in visited:
        return False

    visited.add((row, column))
    path.append((row, column))
    print("Visiting:", (row, column))

    if maze[row][column] == "G":
        return True

    for row_change, column_change in directions:
        if depth_first_search(row + row_change, column + column_change):
            return True

    print("Backtracking from:", (row, column))
    path.pop()
    return False


if depth_first_search(0, 0):
    print("Path found:", path)
    print("Total moves:", len(path) - 1)

    for row, column in path:
        if maze[row][column] == ".":
            maze[row][column] = "*"

    print("Final maze:")
    for row in maze:
        print(" ".join(row))
else:
    print("No path found.")

"""
EXPLANATION AND THEORY: This practical solves a maze using recursive Depth-First Search and backtracking. The maze is a
4 × 4 grid with S as the start, G as the goal, # as obstacles, and . as free cells. The DFS
function receives a row and column, first checking grid boundaries and then rejecting walls or
already visited positions.

A successful or new cell is added to visited and appended to path, and the goal is returned as
soon as G is found. The four directions are explored in the order Right, Down, Left, and Up.
Recursion means a new function call explores a deeper position, while the original call waits
until the deeper branch succeeds or fails. If all branches from a cell fail, the program prints
a backtracking operation and removes that cell with path.pop(), so path contains only the
current successful or candidate route.

Visited prevents an explored cell from being used again and protects against loops. DFS can find
a valid path but does not guarantee the shortest path; BFS would guarantee the shortest path for
equal-cost grid movements. This practical demonstrates recursion, depth-first exploration, dead
ends, visited states, backtracking, and path reconstruction.
"""
