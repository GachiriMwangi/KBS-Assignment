import random

def calculate_conflicts(board):
    """
    Calculate the number of pairs of queens that are attacking each other.
    A conflict happens if two queens share the same row, column, or diagonal.
    """
    conflicts = 0
    n = len(board)
    for i in range(n):
        for j in range(i + 1, n):
            # Check if queens are on the same column or diagonal
            if board[i] == board[j] or abs(board[i] - board[j]) == j - i:
                conflicts += 1
    return conflicts

def hill_climbing(n):
    """
    Hill Climbing algorithm to solve the N-Queens problem.
    """
    # Generate an initial state (random solution)
    board = [random.randint(0, n - 1) for _ in range(n)]
    current_conflicts = calculate_conflicts(board)

    # Iterate until no more conflicts
    while current_conflicts > 0:
        next_board = board[:]
        best_conflicts = current_conflicts
        best_board = board[:]

        # Try all possible moves
        for i in range(n):
            for j in range(n):
                if j != board[i]:  # Don't try moving to the same column
                    new_board = board[:]
                    new_board[i] = j
                    new_conflicts = calculate_conflicts(new_board)

                    # If we found a board with fewer conflicts, update
                    if new_conflicts < best_conflicts:
                        best_conflicts = new_conflicts
                        best_board = new_board

        if best_conflicts >= current_conflicts:  # If no improvement, stop
            break

        board = best_board
        current_conflicts = best_conflicts

    return board if current_conflicts == 0 else None

# Example: Solve N-Queens for n=8
n = 8
solution = hill_climbing(n)
if solution:
    print("Solution found:", solution)
else:
    print("No solution found.")
