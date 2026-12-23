
from collections import deque

def water_jug(capacity1, capacity2, target):

    visited = set()
    queue = deque()

    queue.append((0, 0, []))

    while queue:
        jug1, jug2, path = queue.popleft()

        if (jug1, jug2) in visited:
            continue

        visited.add((jug1, jug2))

        path = path + [(jug1, jug2)]

        # Check whether target is reached
        if jug1 == target or jug2 == target:
            print("Solution found:")
            for state in path:
                print("Jug 1:", state[0], "Jug 2:", state[1])
            return

        # Generate all possible operations
        next_states = [
            (capacity1, jug2),  # Fill Jug 1
            (jug1, capacity2),  # Fill Jug 2
            (0, jug2),          # Empty Jug 1
            (jug1, 0),          # Empty Jug 2
            (jug1 - min(jug1, capacity2 - jug2),
             jug2 + min(jug1, capacity2 - jug2)),  # Pour Jug 1 into Jug 2
            (jug1 + min(jug2, capacity1 - jug1),
             jug2 - min(jug2, capacity1 - jug1))   # Pour Jug 2 into Jug 1
        ]

        for state in next_states:
            if state not in visited:
                queue.append((state[0], state[1], path))

    print("No solution exists.")

# Main program
capacity1 = int(input("Enter capacity of Jug 1: "))
capacity2 = int(input("Enter capacity of Jug 2: "))
target = int(input("Enter target amount: "))

water_jug(capacity1, capacity2, target)
