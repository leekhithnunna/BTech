class SudokuSolver:
    def __init__(self, board):
        self.board = board
        self.size = 9
        self.subgrid_size = 3

    def is_valid(self, row, col, num):

        for j in range(self.size):
            if self.board[row][j] == num:
                return False

        for i in range(self.size):
            if self.board[i][col] == num:
                return False

        start_row = row - row % self.subgrid_size
        start_col = col - col % self.subgrid_size
        for i in range(start_row, start_row + self.subgrid_size):
            for j in range(start_col, start_col + self.subgrid_size):
                if self.board[i][j] == num:
                    return False

        return True

    def find_empty(self):
        for i in range(self.size):
            for j in range(self.size):
                if self.board[i][j] == 0:
                    return (i, j)  
        return None

    def solve(self):
        empty_cell = self.find_empty()
        if not empty_cell:
            return True  
        row, col = empty_cell

        for num in range(1, 10):
            if self.is_valid(row, col, num):
                self.board[row][col] = num

                if self.solve():  
                    return True

                self.board[row][col] = 0

        return False  

    def get_solution(self):
        if self.solve():
            return self.board
        else:
            return "No solution found"

input_board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

solver = SudokuSolver(input_board)
solution = solver.get_solution()

if solution != "No solution found":
    for row in solution:
        print(row)
else:
    print(solution)
    