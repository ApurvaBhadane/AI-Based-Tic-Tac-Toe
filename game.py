
# AI-Based Tic-Tac-Toe using Minimax

HUMAN = "X"
COMPUTER = "O"
board = [" "] * 9


def display_board():
    print()
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if i < 6:
            print("---+---+---")
    print()


def check_winner(player):
    winning_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for combination in winning_combinations:
        if all(board[i] == player for i in combination):
            return True

    return False


def get_available_moves():
    return [i for i in range(9) if board[i] == " "]


def minimax(is_maximizing):
    if check_winner(COMPUTER):
        return 1

    if check_winner(HUMAN):
        return -1

    available_moves = get_available_moves()

    if not available_moves:
        return 0

    if is_maximizing:
        best_score = -float("inf")

        for move in available_moves:
            board[move] = COMPUTER
            score = minimax(False)
            board[move] = " "
            best_score = max(score, best_score)

        return best_score

    else:
        best_score = float("inf")

        for move in available_moves:
            board[move] = HUMAN
            score = minimax(True)
            board[move] = " "
            best_score = min(score, best_score)

        return best_score


def computer_move():
    best_score = -float("inf")
    best_move = None

    for move in get_available_moves():
        board[move] = COMPUTER
        score = minimax(False)
        board[move] = " "

        if score > best_score:
            best_score = score
            best_move = move

    if best_move is not None:
        board[best_move] = COMPUTER
        print(f"Computer selected position: {best_move + 1}")


def player_move():
    while True:
        try:
            position = int(input("Enter your position (1-9): "))

            if position < 1 or position > 9:
                print("Please enter a number between 1 and 9.")
                continue

            index = position - 1

            if board[index] != " ":
                print("Position already occupied! Try again.")
                continue

            board[index] = HUMAN
            break

        except ValueError:
            print("Invalid input! Please enter a number.")


def play_game():
    print("\nWelcome to AI Tic-Tac-Toe!")
    print("You are X | Computer is O")
    display_board()

    while True:
        player_move()
        display_board()

        if check_winner(HUMAN):
            print("Congratulations! You won!")
            break

        if not get_available_moves():
            print("Game Draw!")
            break

        print("Computer's turn...")
        computer_move()
        display_board()

        if check_winner(COMPUTER):
            print("Computer wins! Better luck next time.")
            break

        if not get_available_moves():
            print("Game Draw!")
            break


if __name__ == "__main__":
    play_game()
