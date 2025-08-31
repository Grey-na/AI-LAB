# Implementation of Vacuum Cleaner Problem using Production System

# Initial State
room_A = "dirty"
room_B = "dirty"
vacuum_at = "A"
step = 1  # step counter

print(f"Initial State:\nRoom A -> {room_A}\nRoom B -> {room_B}\nVacuum At -> {vacuum_at}\n")

# Goal: Both rooms should be clean
while room_A == "dirty" or room_B == "dirty":
    # Rule 1: If current room is dirty, clean it
    if vacuum_at == "A" and room_A == "dirty":
        room_A = "clean"
        print(f"Step {step}: Vacuum cleans Room A")
        step += 1
        continue

    if vacuum_at == "B" and room_B == "dirty":
        room_B = "clean"
        print(f"Step {step}: Vacuum cleans Room B")
        step += 1
        continue

    # Rule 2: Move to the other room if current room is clean
    if vacuum_at == "A" and room_A == "clean":
        vacuum_at = "B"
        print(f"Step {step}: Vacuum moves to Room B")
        step += 1
        continue

    if vacuum_at == "B" and room_B == "clean":
        vacuum_at = "A"
        print(f"Step {step}: Vacuum moves to Room A")
        step += 1
        continue

# Stop
print(f"\nBoth rooms are clean in {step - 1} steps.")
