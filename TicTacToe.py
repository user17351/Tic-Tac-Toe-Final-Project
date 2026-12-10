"""A simple player-versus-computer Tic Tac Toe game for the terminal."""
# AI DEVELOPMENT LOG
#
# Copilot Prompt 1:
# Please generate a basic Tic Tac Toe game that uses the terminal to play. The program must take the player input and respond with legal and sensible moves.
# Copilot Prompt 2:
# Now, add the ability for player one (the user) to choose x or o, and then have the program play as player two, in a user versus computer gameplay. The computer logic for choosing moves must be as simple as possible while still maintaining the ability to win
# Copilot Prompt 3:
# please make the computer moves sllightly more random, with it still blocking imminent wins, but being less predictable when the move cannot result in a loss
# Copilot Prompt 4:
# add the ability for the player to select "play again" or not at the end of each match
# Copilot Prompt 5:
# please explain, in detail, how this program works, specifically the variables and functions
# One problem or bug I encountered:
# Mismatched variable name causing "undefined" error upon user input
# How I fixed it:
# Deciphered which variable was intended to be assigned the value, and renamed it
# One change I made myself without Copilot:
# Renamed variables, cleaned up terminology, and modified the user interface generation slightly
# One feature of my project that I am most proud of:
# The computer logic for making moves. It is nice and simple, while not being super predictable and easy to beat
# What does your program do?
# This program is a computer versus user game of Tic Tac Toe. The user selects an icon to play as, and then plays agains the program. Once a game has finished, either as a win, loss, or tie, the user can choose to play again or end the game.
# Explain two important functions in your program.
# 1: get_computer_move uses basic IF and FOR logic to check if any squares return a win, if so, it plays that move, if not, then it checks if the player would win. If so, it returns that square, blocking the player. If not, it checks for safe squares, ones that are unlikly to result in a loss and randomly picks from those. If none exists, it simply chooses a random available square. 
# 2: display_board creates a temporary list called "cells" to display the empty, X, and O squares whenever called.
# What was one problem you encountered while building the project?
# The variable name error described above, as well as issues getting the logic in get_computer_move to be unpredictable but not totally random. Finding the balance between not to easy to beat but not impossible took a lot of time.
# What did Copilot help you with the most?
# Generating a base to start with. I had it generate the base, then once I had tinked with that to my liking, I had it add features one at a time, modifying each to my liking and fixing bugs before moving on to the next one.
import random


WINNING_LINES = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)


def display_board(board):
    """Print the board, using numbers to show available squares."""
    cells = [mark if mark != " " else str(index + 1) for index, mark in enumerate(board)]
    print()
    for row in range(3):
        start = row * 3
        print(" " + " | ".join(cells[start : start + 3]))
        if row < 2:
            print("---+---+---")
    print()


def get_move(board, player):
    """Read a legal square selection, keeping the turn after invalid input."""
    while True:
        choice = input(f"You ({player}), choose a square (1-9): ").strip()
        if not choice.isdigit() or not 1 <= int(choice) <= 9:
            print("Please enter a number from 1 to 9.")
            continue

        position = int(choice) - 1
        if board[position] != " ":
            print("That square is already taken. Choose an empty square.")
            continue
        return position


def get_computer_move(board, computer, player):
    """Win or block if possible; otherwise choose randomly among safe moves."""
    for mark in (computer, player):
        for position, square in enumerate(board):
            if square == " ":
                board[position] = mark
                wins = get_winner(board) == mark
                board[position] = " "
                if wins:
                    return position

    available = [position for position, square in enumerate(board) if square == " "]
    safe_moves = []
    for position in available:
        board[position] = computer
        allows_player_win = False
        for reply, square in enumerate(board):
            if square == " ":
                board[reply] = player
                allows_player_win = get_winner(board) == player
                board[reply] = " "
                if allows_player_win:
                    break
        board[position] = " "
        if not allows_player_win:
            safe_moves.append(position)

    return random.choice(safe_moves or available)


def get_winner(board):
    """Return the winning mark, or None if there is no winner yet."""
    for first, second, third in WINNING_LINES:
        if board[first] != " " and board[first] == board[second] == board[third]:
            return board[first]
    return None


def play_match():
    """Run one complete game."""
    board = [" "] * 9
    print("Welcome to Tic Tac Toe!")
    while True:
        player_icon = input("Choose your mark (X or O): ").strip().upper()
        if player_icon in ("X", "O"):
            break
        print("Please choose X or O.")
    computer = "O" if player_icon == "X" else "X"
    print(f"You are {player_icon}; the computer is {computer}. You go first.")
    print("Choose a square by entering its number:")
    display_board(board)

    player_turn = True
    while True:
        if player_turn:
            position = get_move(board, player_icon)
            board[position] = player_icon
        else:
            position = get_computer_move(board, computer, player_icon)
            board[position] = computer
            print(f"Computer ({computer}) chooses square {position + 1}.")
        display_board(board)

        winner = get_winner(board)
        if winner == player_icon:
            print("You win!")
            return
        if winner == computer:
            print("Computer wins!")
            return
        if " " not in board:
            print("It's a draw!")
            return
        player_turn = not player_turn


def play():
    """Run matches until the player chooses to stop."""
    while True:
        play_match()
        while True:
            answer = input("Play again? (y/n): ").strip().lower()
            if answer in ("y", "yes"):
                break
            if answer in ("n", "no"):
                print("Thanks for playing!")
                return
            print("Please answer yes or no.")


if __name__ == "__main__":
    play()