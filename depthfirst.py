def water_jug_dfs(jug1_cap, jug2_cap, target):
    visited = set()
    stack = [(0, 0)]  # Initial state: both jugs empty
    parent = {}  # Dictionary to store parent nodes for path reconstruction

    while stack:
        jug1, jug2 = stack.pop()

        if (jug1, jug2) in visited:
            continue
        visited.add((jug1, jug2))

        # Possible actions:
        # 1. Fill Jug 1
        if (jug1_cap, jug2) not in visited:
            stack.append((jug1_cap, jug2))
            parent[(jug1_cap, jug2)] = (jug1, jug2)

        # 2. Fill Jug 2
        if (jug1, jug2_cap) not in visited:
            stack.append((jug1, jug2_cap))
            parent[(jug1, jug2_cap)] = (jug1, jug2)

        # 3. Empty Jug 1
        if (0, jug2) not in visited:
            stack.append((0, jug2))
            parent[(0, jug2)] = (jug1, jug2)

        # 4. Empty Jug 2
        if (jug1, 0) not in visited:
            stack.append((jug1, 0))
            parent[(jug1, 0)] = (jug1, jug2)

        # 5. Pour water from Jug 1 to Jug 2
        pour = min(jug1, jug2_cap - jug2)
        new_jug1, new_jug2 = jug1 - pour, jug2 + pour
        if (new_jug1, new_jug2) not in visited:
            stack.append((new_jug1, new_jug2))
            parent[(new_jug1, new_jug2)] = (jug1, jug2)

        # 6. Pour water from Jug 2 to Jug 1
        pour = min(jug2, jug1_cap - jug1)
        new_jug1, new_jug2 = jug1 + pour, jug2 - pour
        if (new_jug1, new_jug2) not in visited:
            stack.append((new_jug1, new_jug2))
            parent[(new_jug1, new_jug2)] = (jug1, jug2)

        # Check if target is reached
        if jug1 == target or jug2 == target:
            return reconstruct_path(parent, (jug1, jug2))

    return None

def reconstruct_path(parent, end):
    """
    Reconstructs the path from the start to the end state.
    """
    path = [end]
    current = end

    while current != (0, 0):
        path.insert(0, parent[current])
        current = parent[current]

    return path

# Example usage
jug1_capacity = 5
jug2_capacity = 3
target_water = 4

path = water_jug_dfs(jug1_capacity, jug2_capacity, target_water)

if path:
    print("DFS Path:", path)
else:
    print("Target cannot be reached.")