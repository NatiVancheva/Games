def check_row_winner(board, current_sign):
    for row in board:
        if row.count(current_sign) == 3:
            return True
    return  False

def check_col_winner(board, current_sign):
    for col_index in range(3):
        count = 0
        for row_index in range(3):
            if board[row_index][col_index] == current_sign:
                count += 1
        if count == 3:
            return True
    return False

def check_diagonal_winner(board, current_sign):
    count_primary = 0
    count_secondary = 0
    for index in range(3):
        if board[index][index] == current_sign:
            count_primary += 1
        if board[index][3 - index - 1] == current_sign:
            count_secondary += 1
        if count_primary == 3 or count_secondary == 3:
            return True
    return False

def check_for_winner(board, current_sign):
    is_row_winner = check_row_winner(board, current_sign)
    is_col_winner = check_col_winner(board, current_sign)
    is_diagonal_winner = check_diagonal_winner(board, current_sign)

    if is_row_winner or is_col_winner or is_diagonal_winner:
        return True
    return False

def print_board(board):
    for row in board:
        print(f"| {' | '.join(row)} |")

player1_name = input("Enter name for first player: ")
player2_name = input("Enter name for second player: ")
player1_sign = input(f"{player1_name} would you like to play with 'X' or 'O'?")
board = [[" ", " ", " "] for _ in range(3)]
mapper = {
    1: (0, 0),
    2: (0, 1),
    3: (0, 3),
    4: (1, 0),
    5: (1, 1),
    6: (1, 2),
    7: (2, 0),
    8: (2, 1),
    9: (2, 2)
}

while player1_sign not in ["X", "O"]:
    print("Please enter valid choice")
    player1_sign = input(f"{player1_name} would you like to play with 'X' or 'O'?")

player2_sign = 'O' if player1_sign == 'X' else 'X'
print("This is a numeration of thr board: ")
print("| 1 | 2 | 3 |")
print("| 4 | 5 | 6 |")
print("| 7 | 8 | 9 |")

print(f"{player1_name} starts first!")

turn = 1

while turn < 10:
    current_player = player1_name if turn % 2 != 0 else player2_name
    current_sign = player1_sign if turn % 2 != 0 else player2_sign
    try:
        position = int(input(f"{current_player} please choose free position between 1 and 9"))
    except ValueError:
        print("Please enter a valid number")
        continue

    if not (1 <= position <= 9):
        print("Please enter a valid number between 1 and 9")
        continue
    row, col = mapper[position]
    if board[row][col] != " ":
        print("This position is already occupied.")
        continue

    board[row][col] = current_sign
    print_board(board)
    if turn >= 5 and check_col_winner(board, current_sign):
        print(f"Congrats! {current_player} wins!")

    turn += 1

print("Thanks for player, no winner today!")