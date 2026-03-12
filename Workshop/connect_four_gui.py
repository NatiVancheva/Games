import tkinter as tk
from tkinter import messagebox

class InvalidColumnError(Exception):
    pass

class FullColumnError(Exception):
    pass

def create_matrix(row, cols):
    return [[0 for _ in range(cols)] for _ in range(row)]

def validate_column_choice(column, max_idx):
    if not (0 <= column < max_idx):
        raise InvalidColumnError

def place_player_choice(ma, c, player_n):
    for r in range(len(ma) - 1, -1, -1):
        if ma[r][c] == 0:
            ma[r][c] = player_n
            return r, c
    raise FullColumnError

def is_player_num(ma, r, c, player_n):
    try:
        return ma[r][c] == player_n
    except IndexError:
        return False

def is_vertical_win(ma, r, c, player_n, slots):
    return all(is_player_num(ma, r + idx, c, player_n) for idx in range(slots))

def is_horizontal_win(ma, r, c, player_n, slots):
    filled = 1
    for idx in range(1, slots):
        if is_player_num(ma, r, c + idx, player_n):
            filled += 1
        else:
            break

    for idx in range(1, slots):
        if is_player_num(ma, r, c - idx, player_n):
            filled += 1
        else:
            break

    return filled >= slots

def is_left_diagonal_win(ma, r, c, player_n, slots):
    filled = 1
    for idx in range(1, slots):
        if is_player_num(ma, r + idx, c + idx, player_n):
            filled += 1
        else:
            break

    for idx in range(1, slots):
        if is_player_num(ma, r - idx, c - idx, player_n):
            filled += 1
        else:
            break

    return filled >= slots

def is_right_diagonal_win(ma, r, c, player_n, slots):
    filled = 1
    for idx in range(1, slots):
        if is_player_num(ma, r - idx, c + idx, player_n):
            filled += 1
        else:
            break

    for idx in range(1, slots):
        if is_player_num(ma, r + idx, c - idx, player_n):
            filled += 1
        else:
            break

    return filled >= slots

def is_winner(ma, r, c, player_n, slots):
    return (
        is_vertical_win(ma, r, c, player_n, slots) or
        is_horizontal_win(ma, r, c, player_n, slots) or
        is_left_diagonal_win(ma, r, c, player_n, slots) or
        is_right_diagonal_win(ma, r, c, player_n, slots)
    )

def update_ui(labels, row, col, player_num):
    color = "red" if player_num == 1 else "blue"
    labels[row][col].config(bg=color)

def reset_game(ma, labels):
    for r in range(len(ma)):
        for c in range(len(ma[0])):
            ma[r][c] = 0
            labels[r][c].config(bg="white")

def handle_column_click(ma, labels, column_num, player_num, counter, rows, cols, slots):
    try:
        validate_column_choice(column_num, cols)
        row, column_num = place_player_choice(ma, column_num, player_num)
        update_ui(labels, row, column_num, player_num)
        if is_winner(ma, row, column_num, player_num, slots):
            messagebox.showinfo("Game over!", f"The winner is Player {player_num}!")
            reset_game(ma, labels)
        counter += 1
        if counter == rows * cols:
            messagebox.showinfo("Game over!", "The winner is a draw!")
            return 1, 0
        return 2 if player_num == 1 else 1, counter
    except FullColumnError:
        messagebox.showerror("Invalid move!", "This column is full, please sellect another!")
    return player_num, counter


def create_ui(root, rows, cols, slots_to_win):
    matrix = create_matrix(rows, cols)
    labels = [[tk.Label(root, text=" ", width=4, height=2, bg="white", relief="solid") for _ in range(cols)] for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            labels[r][c].grid(row=r+1, column=c)

    player_state = {"player_num": 1, "counter": 0}

    def on_click(column_num, p_state):
        p_state["player_num"], p_state["counter"] = handle_column_click(matrix, labels, column_num, player_state["player_num"], player_state["counter"], rows, cols, slots_to_win)

    buttons = [tk.Button(root, text="↓",width=4, height=2, bg="yellow", command=lambda c_idx=col: on_click(c_idx, player_state)) for col in range(cols)]
    for col, button in enumerate(buttons):
        button.grid(row=0, column=col)

def start_game():
    root = tk.Tk()
    root.title("Connect Four")

    rows, cols, slots_to_win = 6, 7, 4
    create_ui(root, rows, cols, slots_to_win)
    root.mainloop()

if __name__ == "__main__":
    start_game()