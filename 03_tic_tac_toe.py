
import random

board = [" "] * 9

def display():
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("--+---+--")

def winner(p):
    wins = [(0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)]
    return any(all(board[i] == p for i in w) for w in wins)

while True:
    display()
    pos = int(input("Enter position (1-9): ")) - 1

    if pos not in range(9) or board[pos] != " ":
        print("Invalid position!")
        continue

    board[pos] = "X"

    if winner("X"):
        display()
        print("Congratulations !! You Win")
        break

    if " " not in board:
        display()
        print("Draw!")
        break

    pos = random.choice([i for i in range(9) if board[i] == " "])
    board[pos] = "O"
    print("Computer's move:")

    if winner("O"):
        display()
        print("Computer Wins!")
        break

    if " " not in board:
        display()
        print("Draw!")
        break
