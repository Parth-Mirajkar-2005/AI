class NQueenSolver:
    def __init__(self):
        self.n = int(input("Enter the size of the chess board: "))
        self.board = [['X'] * self.n for _ in range(self.n)]

    def is_valid(self, row, col):
        # Check vertically upward
        for i in range(row - 1, -1, -1):
            if self.board[i][col] == 'Q':
                return False

        # Check upper-left diagonal
        i, j = row - 1, col - 1
        while i >= 0 and j >= 0:
            if self.board[i][j] == 'Q':
                return False
            i -= 1
            j -= 1

        # Check upper-right diagonal
        i, j = row - 1, col + 1
        while i >= 0 and j < self.n:
            if self.board[i][j] == 'Q':
                return False
            i -= 1
            j += 1

        return True

    def solve_helper(self, result, row):
        if row >= self.n:
            # Store a copy of current valid configuration
            result.append([''.join(r) for r in self.board])
            return

        for col in range(self.n):
            if self.is_valid(row, col):
                self.board[row][col] = 'Q'
                self.solve_helper(result, row + 1)
                self.board[row][col] = 'X'  # backtrack

    def solve(self):
        result = []
        self.solve_helper(result, 0)
        return result


if __name__ == "__main__":
    solver = NQueenSolver()
    results = solver.solve()

    for idx, solution in enumerate(results, 1):
        print(f"Solution {idx}:")
        for row in solution:
            print('  '.join(row))
        print("------------------------------------------")
