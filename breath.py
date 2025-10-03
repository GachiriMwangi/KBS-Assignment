from collections import deque

def water_jug_bfs(capacity_jug1, capacity_jug2, target_amount):
    # Check if the target is achievable
    if target_amount > max(capacity_jug1, capacity_jug2):
        return None

    visited_states = set()
    queue = deque([(0, 0)])  # Starting with both jugs empty
    parent_map = { (0, 0): None }  # Initialize with the starting state

    while queue:
        current_jug1, current_jug2 = queue.popleft()

        # Check if we've reached the target
        if current_jug1 == target_amount or current_jug2 == target_amount:
            path = []
            state = (current_jug1, current_jug2)
            
            # Backtrack to reconstruct the path without reversing
            while state is not None:
                path.append(state)
                state = parent_map[state]

            # Since we built the path backwards, we need to reverse it for output
            path.reverse()  # This is now necessary to display correctly
            
            print("Steps to reach the target:")
            for i, step in enumerate(path):
                print(f"Step {i + 1}: Jug1 = {step[0]}, Jug2 = {step[1]}")
            return path

        visited_states.add((current_jug1, current_jug2))

        # Generate all possible next states
        next_states = [
            (capacity_jug1, current_jug2),  # Fill Jug 1
            (current_jug1, capacity_jug2),  # Fill Jug 2
            (0, current_jug2),               # Empty Jug 1
            (current_jug1, 0),               # Empty Jug 2
            (max(0, current_jug1 - (capacity_jug2 - current_jug2)), 
             min(capacity_jug2, current_jug2 + current_jug1)),  # Pour Jug 1 -> Jug 2
            (min(capacity_jug1, current_jug1 + current_jug2), 
             max(0, current_jug2 - (capacity_jug1 - current_jug1)))   # Pour Jug 2 -> Jug 1
        ]

        for next_state in next_states:
            if next_state not in visited_states:
                queue.append(next_state)
                parent_map[next_state] = (current_jug1, current_jug2)

    return None  # No solution found

# Example usage
if __name__ == "__main__":
    result = water_jug_bfs(4, 3, 2)
    if not result:
        print("No solution possible.")
