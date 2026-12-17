# Group A - Experiment 1: Simple Reflex Vacuum Cleaner Agent

rooms = {"A": "Dirty", "B": "Dirty"}
location = "A"
cleaning_actions = 0

# Observe the current room and act exactly four times.
for step in range(1, 5):
    if rooms[location] == "Dirty":
        action = "SUCK"
        rooms[location] = "Clean"
        cleaning_actions += 1
    elif location == "A":
        action = "RIGHT"
        location = "B"
    else:
        action = "LEFT"
        location = "A"

    print("Step", step, "- Action:", action)

print("Final rooms:", rooms)
print("Total cleaning actions:", cleaning_actions)
