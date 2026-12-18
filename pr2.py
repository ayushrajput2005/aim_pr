
world = [
    ["S", ".", ".", "#"],
    [".", "#", ".", "."],
    [".", ".", "#", "#"],
    ["#", ".", ".", "G"],
]

start = (0, 0)
goal = (3, 3)
position = start
visited = {start}
known = {start: "Free"}
route = [start]
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
rows = len(world)
columns = len(world[0])

while route:
    if position == goal:
        print("Goal reached!")
        break

    next_position = None

    for row_change, column_change in directions:
        row = position[0] + row_change
        column = position[1] + column_change

        if not (0 <= row < rows and 0 <= column < columns):
            continue

        neighbor = (row, column)
        if neighbor not in known:
            if world[row][column] == "#":
                known[neighbor] = "Blocked"
            else:
                known[neighbor] = "Free"

        if known[neighbor] == "Free" and neighbor not in visited:
            next_position = neighbor
            break

    if next_position is not None:
        position = next_position
        visited.add(position)
        route.append(position)
        print("Move to:", position)
    elif len(route) > 1:
        route.pop()
        position = route[-1]
        print("Backtrack to:", position)
    else:
        print("Goal cannot be reached.")
        break

if position == goal:
    print("Final path:", route)
    print("Total path moves:", len(route) - 1)

blocked_cells = sorted(cell for cell in known if known[cell] == "Blocked")
print("Discovered blocked cells:", blocked_cells)

"""
EXPLANATION AND THEORY: This practical implements a model-based intelligent agent that explores a 4 × 4 grid containing
a start, a goal, free cells, and obstacles. The agent starts at (0, 0), aims for (3, 3), and
maintains internal information using position, visited, known, and route. Position represents
the agent's current cell, visited stores cells already explored, known stores the observed
condition of discovered neighbors, and route acts as a stack for navigation and backtracking.
The world is sensed locally rather than learned by a machine-learning algorithm.

The directions are tried in the fixed order Right, Down, Left, and Up. When a neighboring cell
is inside the grid and has not been visited, it is remembered and, if free, selected as the next
position. If no valid unexplored neighbor exists, the agent is at a dead end and removes the
latest cell from the route stack, then moves back to the previous cell. This differs from a
simple reflex agent because the program maintains an internal model of the environment.

It demonstrates internal state, environment representation, sensing, exploration, visited
states, and backtracking, while stopping only when the goal is reached.
"""
