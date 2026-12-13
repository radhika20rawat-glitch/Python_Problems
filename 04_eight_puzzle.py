from collections import deque

# 0 represents the blank tile.
# Change the start state if you want to test another puzzle.
START = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)
GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

def neighbours(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)
    moves = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new_pos = nr * 3 + nc
            new_state = list(state)
            new_state[zero], new_state[new_pos] = new_state[new_pos], new_state[zero]
            moves.append(tuple(new_state))
    return moves

def solve(start, goal):
    queue = deque([start])
    parent = {start: None}

    while queue:
        state = queue.popleft()
        if state == goal:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            return path[::-1]

        for nxt in neighbours(state):
            if nxt not in parent:
                parent[nxt] = state
                queue.append(nxt)
    return None

def print_state(state):
    for i in range(0, 9, 3):
        print(*[("_" if x == 0 else x) for x in state[i:i+3]])
    print()

path = solve(START, GOAL)
if path:
    print("Solution found in", len(path) - 1, "moves:")
    for step, state in enumerate(path):
        print("Step", step)
        print_state(state)
else:
    print("No solution found.")
