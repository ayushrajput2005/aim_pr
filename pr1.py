rooms = {"A": "Dirty", "B": "Dirty"}
location = "A"
cleaned = 0

for step in range(1, 5):
    status = rooms[location]

    if status == "Dirty":
        action = "SUCK"
        rooms[location] = "Clean"
        cleaned += 1

    elif location == "A":
        action = "RIGHT"
        location = "B"

    else:
        action = "LEFT"
        location = "A"

    print("Step", step, "- Action:", action)

print("Final rooms:", rooms)
print("Rooms cleaned:", cleaned)

"""
EXPLANATION AND THEORY: This practical implements a simple reflex agent for a two-room Vacuum Cleaner World. The
environment has rooms A and B, each of which may be Dirty or Clean, and the agent starts in Room
A. The agent uses only the current percept, consisting of its location and the cleanliness of
that room, and therefore does not maintain memory of earlier states. If the present room is
Dirty, the agent performs SUCK and changes it from Dirty to Clean.

If the agent is in clean Room A, it performs RIGHT, while if it is in clean Room B, it performs
LEFT. The loop executes exactly four steps and counts cleaning actions. These are condition-
action rules, so the agent is an example of a simple reflex or reactive agent. It is rational
for cleaning both rooms, but after both rooms become clean it has no stopping rule or internal
memory, so an unnecessary movement may still occur.

The practical demonstrates an agent, percept, environment, action, and the difference between
short-term action rules and more informed agent behavior.
"""
