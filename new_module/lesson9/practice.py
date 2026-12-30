# Game "Хрестики нулики"


def get_board() -> list[list[str]]:
    board = []
    for _ in range(3):
        board.append(["", "", ""])
    return board


def print_board(board: list[list[str]]):
    for i in range(3):
        row_cells = []
        for cell in board[i]:
            if cell == "":
                row_cells.append("_")
            else:
                row_cells.append(cell)
        print(" | ".join(row_cells))
        if i < 2:
            print("-" * 9)


def make_move(board: list[list[str]], symbol: str):
    while True:
        row_row = input("Введіть рядок: ").strip()
        col_column = input("Введіть стовпець: ").strip()

        if not row_row.isdigit() or not col_column.isdigit():
            print("Треба ввести значення від 1 до 3")
            continue

        row = int(row_row) - 1
        col = int(col_column) - 1

        if 0 > row > 2 or 0 > col > 2:
            print("Треба ввести значення від 1 до 3")
            continue

        if board[row][col] != "":
            print("Клітинка вже зайнята")
            continue

        board[row][col] = symbol
        return


def check_winner(board: list[list[str]]) -> str:
    for row in range(3):
        if (
            board[row][0] != ""
            and board[row][0] == board[row][1]
            and board[row][1] == board[row][2]
        ):
            return board[row][0]

    for col in range(3):
        if (
            board[0][col] != ""
            and board[0][col] == board[1][col]
            and board[1][col] == board[2][col]
        ):
            return board[0][col]

    if board[0][0] != "" and board[0][0] == board[1][1] and board[1][1] == board[2][2]:
        return board[0][0]

    if board[0][2] != "" and board[0][2] == board[1][1] and board[1][1] == board[2][0]:
        return board[0][2]

    return None


def is_board_full(board: list[list[str]]) -> bool:
    for row in board:
        for cell in row:
            if cell == "":
                return False
    return True


def play_game() -> None:
    board = get_board()

    current_symbol = "x"
    while True:
        print_board(board)
        print(f"Хід гравця: {current_symbol}")
        make_move(board, current_symbol)

        winner = check_winner(board)
        if winner is not None:
            print_board(board)
            print(f"Переміг гравець: {winner}")
            return

        if is_board_full(board):
            print_board(board)
            print("Нічия!")
            return
        if current_symbol == "x":
            current_symbol = "0"
        else:
            current_symbol = "x"


if __name__ == "__main__":
    play_game()
