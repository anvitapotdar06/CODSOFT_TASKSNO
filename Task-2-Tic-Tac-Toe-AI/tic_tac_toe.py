
# CODSOFT AI Internship
# Task 2: Tic-Tac-Toe AI using Minimax

# Step 1: Define all winning combinations

WINNING_COMBINATIONS = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6)
]


# Step 2: Display the game board

def display_board(board):

    print("\n")

    for row in range(3):

        start = row * 3
        cells = []

        for i in range(start, start + 3):

            if board[i] == " ":
                cells.append(str(i + 1))
            else:
                cells.append(board[i])

        print(" " + " | ".join(cells))

        if row < 2:
            print("---+---+---")

    print("\n")


# Step 3: Check whether a player has won

def check_winner(board, player):

    for combination in WINNING_COMBINATIONS:

        if all(board[index] == player for index in combination):
            return True

    return False


# Step 4: Implement the Minimax algorithm

def minimax(board, is_ai_turn):

    # AI win
    if check_winner(board, "O"):
        return 1

    # Human win
    if check_winner(board, "X"):
        return -1

    # Draw
    if " " not in board:
        return 0

    # AI tries to maximize the score
    if is_ai_turn:

        best_score = float("-inf")

        for i in range(9):

            if board[i] == " ":

                board[i] = "O"

                score = minimax(board, False)

                # Undo the simulated move
                board[i] = " "

                best_score = max(best_score, score)

        return best_score

    # Human tries to minimize the score
    else:

        best_score = float("inf")

        for i in range(9):

            if board[i] == " ":

                board[i] = "X"

                score = minimax(board, True)

                # Undo the simulated move
                board[i] = " "

                best_score = min(best_score, score)

        return best_score


# Step 5: Find the best move for AI

def find_best_move(board):

    best_score = float("-inf")
    best_move = None

    for i in range(9):

        if board[i] == " ":

            board[i] = "O"

            score = minimax(board, False)

            # Undo the simulated move
            board[i] = " "

            if score > best_score:

                best_score = score
                best_move = i

    return best_move


# Step 6: Get a valid move from the human

def human_move(board):

    while True:

        choice = input("Enter your position (1-9): ").strip()

        if not choice.isdigit():

            print("Invalid input! Please enter a number.")
            continue

        position = int(choice)

        if position < 1 or position > 9:

            print("Please choose a position between 1 and 9.")
            continue

        index = position - 1

        if board[index] != " ":

            print("That position is already occupied. Try again.")
            continue

        board[index] = "X"
        break


# Step 7: Run the game

def play_game():

    board = [" "] * 9

    print("================================")
    print("       TIC-TAC-TOE AI")
    print("================================")

    print("You are X.")
    print("Computer is O.")
    print("Choose a position from 1 to 9.")

    display_board(board)

    while True:

        # Human's turn
        print("Your turn!")

        human_move(board)

        display_board(board)

        if check_winner(board, "X"):

            print("Congratulations! You win!")
            break

        if " " not in board:

            print("The game is a draw!")
            break

        # AI's turn
        print("AI is thinking...")

        move = find_best_move(board)

        board[move] = "O"

        print("AI chooses position:", move + 1)

        display_board(board)

        if check_winner(board, "O"):

            print("AI wins! Better luck next time.")
            break

        if " " not in board:

            print("The game is a draw!")
            break


# Step 8: Start the game

if __name__ == "__main__":
    play_game()


