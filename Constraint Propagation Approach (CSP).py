# Function to check if placing a queen at (row, col) is valid
def is_valid(board, row, col, cols, diag1, diag2):
    """
    Check if placing a queen at (row, col) conflicts with the existing queens.
    We check column and diagonal conflicts using sets to track invalid positions.
    """
    if col in cols or (row - col) in diag1 or (row + col) in diag2:
        return False
    return True

# Function to apply constraint propagation: reducing the domain for future rows
def constraint_propagate(row, col, n, cols, diag1, diag2, domains):
    """
    After placing a queen at (row, col), constraint propagation eliminates that column and diagonals
    from the domains of the future rows.
    """
    cols.add(col)  # Mark the column as occupied
    diag1.add(row - col)  # Mark the diagonal (row - col) as occupied
    diag2.add(row + col)  # Mark the diagonal (row + col) as occupied

    # Eliminate the current column from the domain of future rows
    for r in range(row + 1, n):
        if col in domains[r]:
            domains[r].remove(col)  # Remove the column from the domain

# Backtracking function with Constraint Propagation
def backtrack_constraint_propagation(n, row=0, board=None, cols=None, diag1=None, diag2=None, domains=None):
    """
    Solves the N-Queens problem using backtracking with constraint propagation.
    After placing each queen, constraint propagation eliminates invalid columns for future rows.
    """
    if board is None:
        board = [-1] * n  # Initialize the board
    if cols is None:
        cols = set()  # Set to track columns with queens
    if diag1 is None:
        diag1 = set()  # Set to track diagonals (row - col)
    if diag2 is None:
        diag2 = set()  # Set to track diagonals (row + col)
    if domains is None:
        domains = [set(range(n)) for _ in range(n)]  # Initialize domains for each row
    
    # If all queens are placed, return the board
    if row == n:
        return board
    
    # Try each possible column in the current row
    for col in list(domains[row]):
        if is_valid(board, row, col, cols, diag1, diag2):
            board[row] = col  # Place queen in the current row and column
            constraint_propagate(row, col, n, cols, diag1, diag2, domains)  # Apply constraint propagation
            result = backtrack_constraint_propagation(n, row + 1, board, cols, diag1, diag2, domains)
            if result:  # If a solution is found, return it
                return result
            board[row] = -1  # Backtrack if the solution is not found
            # Undo constraint propagation (restore previous state)
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)
            for r in range(row + 1, n):
                domains[r].add(col)
    
    return None  # If no solution is found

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
solution = backtrack_constraint_propagation(n)
if solution:
    print("Solution found using Backtracking with Constraint Propagation:")
    print_solution(solution)
else:
    print("No solution found.")
