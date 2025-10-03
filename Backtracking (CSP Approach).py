# Function to check if placing a queen at (row, col) is valid
def is_valid(board, row, col):
    """
    Check if placing a queen at (row, col) conflicts with the existing queens.
    We check column and diagonals for conflicts.
    """
    for i in range(row):
        # Check if the column is already occupied by a queen
        if board[i] == col:
            return False
        # Check if the queen is placed on the same diagonal
        if abs(board[i] - col) == row - i:
            return False
    return True

# Backtracking function to solve the N-Queens problem
def backtrack(n, row=0, board=None):
    """
    Solves the N-Queens problem using simple backtracking.
    The function places a queen in each row one by one and backtracks when a conflict is found.
    """
    if board is None:
        board = [-1] * n  # Initialize the board with -1 (no queens placed)

    # If all queens are placed, return the board
    if row == n:
        return board

    # Try placing the queen in each column of the current row
    for col in range(n):
        if is_valid(board, row, col):
            board[row] = col  # Place queen in the current row and column
            result = backtrack(n, row + 1, board)  # Recurse to place the next queen
            if result:  # If a solution is found, return it
                return result
            board[row] = -1  # Backtrack if the solution is not found

    return None  # No solution found

# Function to display the solution in a readable format
def print_solution(board):
    """
    Display the board in a readable format where "Q" represents a queen and "." represents an empty space.
    """
    n = len(board)
    for row in range(n):
        line = ['Q' if col == board[row] else '.' for col in range(n)]
        print(" ".join(line))

# Example usage for N=5
n = 5
solution = backtrack(n)
if solution:
    print("Solution found using Backtracking:")
    print_solution(solution)
else:
    print("No solution found.")
