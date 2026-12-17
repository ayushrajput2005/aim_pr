# Group A - Experiment 2: Model-Based Grid Navigation

# The world is known to the environment, but the agent discovers it by sensing.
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
route = [start]  # The route is also the stack used for backtracking.
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # Right, Down, Left, Up
rows = len(world)
columns = len(world[0])

while route:
    if position == goal:
        print("Goal reached!")
        break

    next_position = None

    # Sense neighboring cells and remember whether each is blocked or free.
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
