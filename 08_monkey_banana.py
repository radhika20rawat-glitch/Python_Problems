from collections import deque

# State = (monkey_position, box_position, has_banana)
# Positions: door, middle, window; banana hangs at the middle.
START = ("door", "window", False)
GOAL = ("middle", "middle", True)

def successors(state):
    monkey, box, has_banana = state
    result = []

    if has_banana:
        return result

    # Monkey can walk to any other location when not carrying the box.
    for place in ("door", "middle", "window"):
        if place != monkey:
            result.append(((place, box, False), f"Monkey walks from {monkey} to {place}"))

    # Monkey pushes the box when both are at the same position.
    if monkey == box:
        for place in ("door", "middle", "window"):
            if place != box:
                result.append(((place, place, False), f"Monkey pushes box from {box} to {place}"))

    # Monkey climbs the box and gets banana if both are below it.
    if monkey == "middle" and box == "middle":
        result.append((("middle", "middle", True), "Monkey climbs the box and gets the banana"))

    return result

def solve():
    queue = deque([START])
    parent = {START: None}
    action = {}

    while queue:
        state = queue.popleft()
        if state == GOAL:
            steps = []
            while parent[state] is not None:
                steps.append(action[state])
                state = parent[state]
            return steps[::-1]

        for next_state, description in successors(state):
            if next_state not in parent:
                parent[next_state] = state
                action[next_state] = description
                queue.append(next_state)
    return None

solution = solve()
if solution:
    print("Solution to Monkey-Banana Problem:")
    for number, step in enumerate(solution, 1):
        print(f"{number}. {step}")
else:
    print("No solution found.")
