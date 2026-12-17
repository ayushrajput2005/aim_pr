# Group A - Experiment 3: A* Search for the 8-Puzzle

import heapq

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)  # 0 represents the blank tile.
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def manhattan_distance(state):
    distance = 0

    for index, tile in enumerate(state):
        if tile != 0:
            goal_index = goal.index(tile)
            current_row, current_column = divmod(index, 3)
            goal_row, goal_column = divmod(goal_index, 3)
            distance += abs(current_row - goal_row)
            distance += abs(current_column - goal_column)

    return distance


# Each heap item contains the f-score, path cost, and puzzle state.
frontier = [(manhattan_distance(start), 0, start)]
cost = {start: 0}
parent = {start: None}
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # Right, Down, Left, Up

while frontier:
    estimated_total, moves_so_far, state = heapq.heappop(frontier)

    # Skip an older heap entry if a better route to this state was found.
    if moves_so_far != cost[state]:
        continue

    if state == goal:
        break

    blank_index = state.index(0)
    blank_row, blank_column = divmod(blank_index, 3)

    for row_change, column_change in directions:
        row = blank_row + row_change
        column = blank_column + column_change

        if 0 <= row < 3 and 0 <= column < 3:
            neighbor_index = row * 3 + column
            board = list(state)
            board[blank_index], board[neighbor_index] = (
                board[neighbor_index],
                board[blank_index],
            )
            neighbor = tuple(board)
            new_cost = moves_so_far + 1

            if new_cost < cost.get(neighbor, float("inf")):
                cost[neighbor] = new_cost
                parent[neighbor] = state
                score = new_cost + manhattan_distance(neighbor)
                heapq.heappush(frontier, (score, new_cost, neighbor))

if goal in parent:
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()
    print("Solution found! Total moves:", len(path) - 1)

    for step, state in enumerate(path):
        print("Step", step)
        for index in range(0, 9, 3):
            row = ["_" if tile == 0 else str(tile) for tile in state[index:index + 3]]
            print(" ".join(row))
else:
    print("No solution found.")
