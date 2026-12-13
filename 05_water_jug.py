from collections import deque

def water_jug(capacity_a, capacity_b, target):
    start = (0, 0)
    queue = deque([start])
    parent = {start: None}

    while queue:
        a, b = queue.popleft()
        if a == target or b == target:
            path = []
            state = (a, b)
            while state is not None:
                path.append(state)
                state = parent[state]
            return path[::-1]

        pour_ab = min(a, capacity_b - b)
        pour_ba = min(b, capacity_a - a)
        next_states = [
            (capacity_a, b),                 # Fill A
            (a, capacity_b),                 # Fill B
            (0, b),                          # Empty A
            (a, 0),                          # Empty B
            (a - pour_ab, b + pour_ab),      # Pour A into B
            (a + pour_ba, b - pour_ba)       # Pour B into A
        ]

        for state in next_states:
            if state not in parent:
                parent[state] = (a, b)
                queue.append(state)
    return None

try:
    x = int(input("Enter capacity of Jug A: "))
    y = int(input("Enter capacity of Jug B: "))
    target = int(input("Enter target amount: "))

    if x <= 0 or y <= 0 or target < 0 or target > max(x, y):
        print("Please enter positive jug capacities and a valid target.")
    else:
        result = water_jug(x, y, target)
        if result:
            print("Steps (Jug A, Jug B):")
            for step, state in enumerate(result):
                print(f"Step {step}: {state}")
        else:
            print("Target cannot be measured with these jug capacities.")
except ValueError:
    print("Please enter integers only.")
