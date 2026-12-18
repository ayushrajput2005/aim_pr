
from collections import deque

rods = ["A", "B", "C"]
start = ((3, 2, 1), (), ())
goal = ((), (), (3, 2, 1))
queue = deque([(start, [])])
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

"""
EXPLANATION AND THEORY: This practical represents the Tower of Hanoi puzzle as a state-space search problem and solves
it using Breadth-First Search. The state consists of three tuples describing the contents of
rods A, B, and C, with the last element of a tuple representing the top disk. Initially, disks
3, 2, and 1 are on rod A, and the goal is to place 3, 2, and 1 on rod C. A legal move takes the
top disk from a nonempty source rod and places it on a target rod, provided the target is empty
or its top disk is larger.

BFS uses a deque and processes states FIFO, which means states are explored level by level and
the first goal state has the minimum number of moves. Every state in the queue is accompanied by
the list of moves needed to reach it. The visited set prevents repeated arrangements from being
entered again and avoids cycles. For every source and target pair, the program creates a new
rod-state tuple and adds it if it has not been visited.

The experiment demonstrates state representation, legal operators, state generation, visited
states, queue-based search, path storage, and minimum-cost search rather than the traditional
recursive Tower of Hanoi solution.
"""
