from collections import deque

# State = (missionaries_left, cannibals_left, boat_side)
# boat_side: 0 = left bank, 1 = right bank
TOTAL_M = 3
TOTAL_C = 3
BOAT_CAPACITY = 2
START = (3, 3, 0)
GOAL = (0, 0, 1)

def safe(m_left, c_left):
    m_right = TOTAL_M - m_left
    c_right = TOTAL_C - c_left

    if not (0 <= m_left <= TOTAL_M and 0 <= c_left <= TOTAL_C):
        return False
    if not (0 <= m_right <= TOTAL_M and 0 <= c_right <= TOTAL_C):
        return False

    # Cannibals must not outnumber missionaries on either bank
    # wherever missionaries are present.
    if m_left > 0 and c_left > m_left:
        return False
    if m_right > 0 and c_right > m_right:
        return False
    return True

def solve():
    queue = deque([START])
    parent = {START: None}
    move_used = {}

    possible_moves = [(2, 0), (0, 2), (1, 1), (1, 0), (0, 1)]

    while queue:
        state = queue.popleft()
        if state == GOAL:
            path = []
            while parent[state] is not None:
                path.append((state, move_used[state]))
                state = parent[state]
            return path[::-1]

        m_left, c_left, boat = state
        for m, c in possible_moves:
            if boat == 0:
                new_state = (m_left - m, c_left - c, 1)
                direction = "Left to Right"
            else:
                new_state = (m_left + m, c_left + c, 0)
                direction = "Right to Left"

            if m + c == 0 or m + c > BOAT_CAPACITY:
                continue
            if safe(new_state[0], new_state[1]) and new_state not in parent:
                parent[new_state] = state
                move_used[new_state] = (m, c, direction)
                queue.append(new_state)
    return None

solution = solve()
if solution is None:
    print("No solution found.")
else:
    print("Solution (M = missionaries, C = cannibals):")
    print("Initial state: (3M, 3C, boat on left)")
    for step, (state, move) in enumerate(solution, 1):
        m, c, direction = move
        print(f"Step {step}: {m}M and {c}C cross {direction}. New state: {state}")
    print("All missionaries and cannibals have crossed safely.")
