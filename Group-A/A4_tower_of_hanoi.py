# Group A - Experiment 4: Tower of Hanoi using Breadth-First Search

from collections import deque

rods = ["A", "B", "C"]
start = ((3, 2, 1), (), ())  # The last disk in each tuple is on top.
goal = ((), (), (3, 2, 1))
queue = deque([(start, [])])  # Store each state and the moves leading to it.
visited = {start}

while queue:
    state, path = queue.popleft()

    if state == goal:
        print("Solution found!")
        for number, move in enumerate(path, 1):
            print("Step", number, ":", move)
        print("Total moves:", len(path))
        break

    for source in range(3):
        if not state[source]:
            continue

        for target in range(3):
            if source == target:
                continue

            disk = state[source][-1]
            if state[target] and state[target][-1] < disk:
                continue

            new_state = [list(rod) for rod in state]
            new_state[source].pop()
            new_state[target].append(disk)
            new_state = tuple(tuple(rod) for rod in new_state)

            if new_state not in visited:
                visited.add(new_state)
                move = "Move disk {} from {} to {}".format(
                    disk, rods[source], rods[target]
                )
                queue.append((new_state, path + [move]))
