# Group B - Experiment 2: Maze Solving using Recursive DFS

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
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # Right, Down, Left, Up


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
