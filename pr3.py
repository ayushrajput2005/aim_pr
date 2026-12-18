
import heapq

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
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


frontier = [(manhattan_distance(start), 0, start)]
cost = {start: 0}
parent = {start: None}
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

while frontier:
    estimated_total, moves_so_far, state = heapq.heappop(frontier)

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

"""
EXPLANATION AND THEORY: This practical solves the 8-puzzle using A* search and the Manhattan-distance heuristic. A
puzzle state is represented as a tuple of nine values, with 0 representing the blank and each
numbered tile occupying one of the remaining positions. A* uses the evaluation function f(n) =
g(n) + h(n), where g(n) is the actual number of moves from the initial state and h(n) is the
estimated number of moves remaining. The Manhattan-distance heuristic adds, for every numbered
tile, the absolute difference between its current row and goal row plus the difference between
its current column and goal column; the blank tile is ignored.

Python heapq stores states in a priority queue ordered by f(n), allowing the state with the
smallest estimated total cost to be explored first. Valid moves swap the blank with adjacent
tiles to the Right, Down, Left, or Up. The cost dictionary remembers the lowest known g(n) for
each state, the parent dictionary records the state from which a better state was reached, and
duplicate or outdated entries are avoided. When the goal state is removed, the parent links are
reversed to reconstruct the complete solution path.

A* is informed search because it combines the known path cost with a heuristic estimate.
"""
