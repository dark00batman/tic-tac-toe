# Name: Kareem Mohamed
# ID: _
# GitHub link: https://github.com/dark00batman/tic-tac-toe

# Builds an empty 3x3 board as a nested list
def create_board():
    layout = [["-" for c in range(3)] for r in range(3)]
    return layout


# Prints the board with row and column numbers
def display_board(board):
    print("  1 2 3")
    for number, row in enumerate(board, start=1):
        print(number, *row)


# Asks the player for a move until it is valid
def get_move(board):
    while True:
        parts = input("Enter your move (row column): ").split()
        if len(parts) != 2:
            print("Invalid input. Please enter two numbers separated by a space.")
            continue
        try:
            row = int(parts[0])
            column = int(parts[1])
        except ValueError:
            print("Invalid input. Please enter valid integers for row and column.")
            continue
        if not (1 <= row <= 3 and 1 <= column <= 3):
            print("Invalid input. Row and column must be between 1 and 3.")
            continue
        if board[row-1][column-1] != "-":
            print("Invalid move. That cell is taken.")
            continue
        # Players count from 1, Python counts from 0
        return row-1, column-1


# Returns True if mark has three in a row, column or diagonal
def check_winner(board, mark):
    for row in board:
        if row.count(mark) == 3:
            return True
    for column in range(3):
        if board[0][column] == board[1][column] == board[2][column] == mark:
            return True
    first = 0
    second = 0
    for i, row in enumerate(board):
        if row[i] == mark:
            first += 1
        if row[2-i] == mark:
            second += 1
    if first == 3 or second == 3:
        return True
    return False


# Returns True if there are no empty cells
def is_board_full(board):
    for row in board:
        if "-" in row:
            return False
    return True


# Tries each empty cell on a copy and returns the one that wins
def find_winning_move(board, mark):
    for row in range(3):
        for column in range(3):
            if board[row][column] == "-":
                copy = [line[:] for line in board]
                copy[row][column] = mark
                if check_winner(copy, mark):
                    return row, column
    return None


# Chooses the computer's move: win, block, center, corner, any cell
def cpu_move(board):
    move = find_winning_move(board, "O")
    if move is not None:
        return move
    move = find_winning_move(board, "X")
    if move is not None:
        return move
    if board[1][1] == "-":
        return 1, 1
    for row, column in [(0, 0), (0, 2), (2, 0), (2, 2)]:
        if board[row][column] == "-":
            return row, column
    for row in range(3):
        for column in range(3):
            if board[row][column] == "-":
                return row, column


# Plays one game and returns "X", "O" or "draw"
def play_round(mode):
    board = create_board()
    mark = "X"
    game_on = True  #flag
    while game_on:
        display_board(board)
        if mode == "2" and mark == "O":
            row, column = cpu_move(board)
        else:
            row, column = get_move(board)
        board[row][column] = mark
        if check_winner(board, mark):
            result = mark
            game_on = False
        elif is_board_full(board):
            result = "draw"
            game_on = False
        elif mark == "X":
            mark = "O"
        else:
            mark = "X"
    display_board(board)
    return result

# Asks for the game mode until the answer is 1 or 2
def get_mode():
    while True:
        print("Select game mode:\n1. Player vs Player\n2. Player vs CPU\nEnter 1 or 2: ")
        choice = input()
        if choice == "1" or choice == "2":
            return choice
        else:
            print("Invalid input. Please enter 1 or 2.")


# Prints the scores for the chosen mode
def show_scoreboard(scores, mode):
    print("\nScoreboard:")
    if mode == "1":
        print(f"Player 1: {scores['X']} wins")
        print(f"Player 2: {scores['O']} wins")
    else:
        print(f"Wins: {scores['X']}")
        print(f"Losses: {scores['O']}")
    print(f"Draws: {scores['draw']}")


# Runs the game and the play-again loop
def main():
    # Each mode keeps its own scores
    scores1 = {"X": 0, "O": 0, "draw": 0}
    scores2 = {"X": 0, "O": 0, "draw": 0}
    playing = True
    while playing:
        mode = get_mode()
        result = play_round(mode)
        print("Result:", result)
        if mode == "1":
            scores = scores1
        else:
            scores = scores2
        scores[result] += 1
        show_scoreboard(scores, mode)
        while True:
            answer = input("Play again? (y/n): ").lower()
            if answer == "y":
                break
            if answer == "n":
                playing = False
                break
            print("Invalid input. Please enter 'y' or 'n'.")


main()
