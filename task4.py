# Tic Tac Toe Game (2 Players)

board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

def print_board():
    print()
    for row in board:
        print(" | ".join(row))
        print("-" * 9)
    print()

def check_winner(player):
    # Check rows
    for row in board:
        if row[0] == row[1] == row[2] == player:
            return True

    # Check columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] == player:
            return True

    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] == player:
        return True

    if board[0][2] == board[1][1] == board[2][0] == player:
        return True

    return False

def is_draw():
    for row in board:
        if " " in row:
            return False
    return True

current_player = "X"

print("Welcome to Tic Tac Toe!")
print("Player X and Player O take turns.")

while True:
    print_board()

    try:
        row = int(input(f"Player {current_player}, enter row (1-3): ")) - 1
        col = int(input(f"Player {current_player}, enter column (1-3): ")) - 1

        if row not in [0, 1, 2] or col not in [0, 1, 2]:
            print("Invalid position! Try again.")
            continue

        if board[row][col] != " ":
            print("That position is already taken! Try again.")
            continue

        board[row][col] = current_player

        if check_winner(current_player):
            print_board()
            print(f"Player {current_player} wins!")
            break

        if is_draw():
            print_board()
            print("The game is a draw!")
            break

        current_player = "O" if current_player == "X" else "X"

    except ValueError:
        print("Please enter numbers only.")