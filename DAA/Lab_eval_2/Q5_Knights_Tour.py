def is_move_safe(current_row, current_col, chessboard, board_size):
    return 0 <= current_row < board_size and 0 <= current_col < board_size and chessboard[current_row][current_col] == -1

def display_board(chessboard):
    for row in chessboard:
        print(row)

def knight_tour(board_size):
    chessboard = [[-1] * board_size for _ in range(board_size)]
    possible_moves = [(2, 1), (2, -1), (-2, 1), (-2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2)]

    def find_solution(current_row, current_col, move_number):
        if move_number == board_size * board_size:
            return True

        for row_offset, col_offset in possible_moves:
            new_row, new_col = current_row + row_offset, current_col + col_offset
            if is_move_safe(new_row, new_col, chessboard, board_size):
                chessboard[new_row][new_col] = move_number
                if find_solution(new_row, new_col, move_number + 1):  
                    return True
                chessboard[new_row][new_col] = -1  
        return False

    chessboard[0][0] = 0  
    if find_solution(0, 0, 1):
        display_board(chessboard)
    else:
        print("No solution found.")

board_size = int(input("Enter the size of the chessboard (N): "))
knight_tour(board_size)