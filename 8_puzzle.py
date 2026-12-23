
import heapq

# Goal state
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# Calculate Manhattan distance
def heuristic(state):
    distance = 0

    for i, tile in enumerate(state):
        if tile != 0:
            goal_pos = tile - 1
            distance += abs(i // 3 - goal_pos // 3)
            distance += abs(i % 3 - goal_pos % 3)

    return distance

# Generate possible moves
def get_neighbors(state):
    neighbors = []
    zero = state.index(0)

    moves = [-3, 3, -1, 1]

    for move in moves:
        new_pos = zero + move

        if 0 <= new_pos < 9:
            if move == -1 and zero % 3 == 0:
                continue
            if move == 1 and zero % 3 == 2:
                continue

            new_state = list(state)
            new_state[zero], new_state[new_pos] = (
                new_state[new_pos], new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors

# A* Search Algorithm
def solve(start):
    pq = [(heuristic(start), 0, start, [])]
    visited = set()

    while pq:
        f, g, state, path = heapq.heappop(pq)

        if state == goal:
            return path + [state]

        if state in visited:
            continue

        visited.add(state)

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                new_g = g + 1
                new_f = new_g + heuristic(neighbor)

                heapq.heappush(
                    pq,
                    (new_f, new_g, neighbor, path + [state])
                )

    return None

# Display puzzle
def display(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()

# Main program
start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

print("Initial State:")
display(start)

result = solve(start)

if result:
    print("Solution Found!")
    print("Number of moves:", len(result) - 1)

    for step in result:
        display(step)
else:
    print("No solution exists!")
