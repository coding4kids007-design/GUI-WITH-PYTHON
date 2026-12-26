
# Tic Tac Toe Game with GUI using Tkinter

# Importing necessary libraries
import random
import tkinter
from tkinter import *
from functools import partial
from tkinter import messagebox
from copy import deepcopy

# Sign variable to decide the turn
sign = 0

# Create an empty board
board = [[" " for x in range(3)] for y in range(3)]

# Check whether X or O has won
def winner(b, l):
    return (
        (b[0][0] == l and b[0][1] == l and b[0][2] == l) or
        (b[1][0] == l and b[1][1] == l and b[1][2] == l) or
        (b[2][0] == l and b[2][1] == l and b[2][2] == l) or
        (b[0][0] == l and b[1][0] == l and b[2][0] == l) or
        (b[0][1] == l and b[1][1] == l and b[2][1] == l) or
        (b[0][2] == l and b[1][2] == l and b[2][2] == l) or
        (b[0][0] == l and b[1][1] == l and b[2][2] == l) or
        (b[0][2] == l and b[1][1] == l and b[2][0] == l)
    )

# Check whether a cell is empty
def isfree(i, j):
    return board[i][j] == " "

# Check whether the board is full
def isfull():
    for row in board:
        if " " in row:
            return False
    return True

# Decide the next move of computer
def pc():
    possiblemove = []

    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                possiblemove.append([i, j])

    if possiblemove == []:
        return None

    # Check winning and blocking moves
    for let in ["O", "X"]:
        for i in possiblemove:
            boardcopy = deepcopy(board)
            boardcopy[i[0]][i[1]] = let

            if winner(boardcopy, let):
                return i

    # Select a corner
    corner = []

    for i in possiblemove:
        if i in [[0, 0], [0, 2], [2, 0], [2, 2]]:
            corner.append(i)

    if len(corner) > 0:
        move = random.randint(0, len(corner) - 1)
        return corner[move]

    # Select an edge
    edge = []

    for i in possiblemove:
        if i in [[0, 1], [1, 0], [1, 2], [2, 1]]:
            edge.append(i)

    if len(edge) > 0:
        move = random.randint(0, len(edge) - 1)
        return edge[move]

    # Select the center
    return [1, 1]

# Create the game board GUI
def create_board(game_board, l1, l2):
    global button

    button = []

    for i in range(3):
        button.append([])

        for j in range(3):
            get_t = partial(get_text, i, j, game_board, l1, l2)

            button[i].append(
                Button(
                    game_board,
                    bd=5,
                    command=get_t,
                    height=4,
                    width=8
                )
            )

            button[i][j].grid(row=i, column=j)

    game_board.mainloop()

# Configure text while playing with another player
def get_text(i, j, gb, l1, l2):
    global sign

    if board[i][j] == " ":

        if sign % 2 == 0:
            l1.config(state=DISABLED)
            l2.config(state=ACTIVE)
            board[i][j] = "X"

        else:
            l2.config(state=DISABLED)
            l1.config(state=ACTIVE)
            board[i][j] = "O"

        sign += 1

        button[i][j].config(text=board[i][j])

        if winner(board, "X"):
            gb.destroy()
            messagebox.showinfo("Winner", "Player 1 won the match")

        elif winner(board, "O"):
            gb.destroy()
            messagebox.showinfo("Winner", "Player 2 won the match")

        elif isfull():
            gb.destroy()
            messagebox.showinfo("Tie Game", "Tie Game")

# Configure text while playing with computer
def get_text_pc(i, j, gb, l1, l2):
    global sign

    if board[i][j] == " ":

        if sign % 2 == 0:
            l1.config(state=DISABLED)
            l2.config(state=ACTIVE)
            board[i][j] = "X"

        else:
            l2.config(state=DISABLED)
            l1.config(state=ACTIVE)
            board[i][j] = "O"

        sign += 1

        button[i][j].config(text=board[i][j])

        if winner(board, "X"):
            gb.destroy()
            messagebox.showinfo("Winner", "Player won the match")

        elif winner(board, "O"):
            gb.destroy()
            messagebox.showinfo("Winner", "Computer won the match")

        elif isfull():
            gb.destroy()
            messagebox.showinfo("Tie Game", "Tie Game")

        else:
            # Computer makes its move
            if sign % 2 != 0:
                move = pc()

                if move is not None:
                    button[move[0]][move[1]].config(state=DISABLED)
                    get_text_pc(move[0], move[1], gb, l1, l2)

# Initialize game board for playing with computer
def withpc(game_board):
    game_board.destroy()

    game_board = Tk()
    game_board.title("Tic Tac Toe")

    l1 = Button(game_board, text="Player : X", width=10)
    l1.grid(row=1, column=1)

    l2 = Button(
        game_board,
        text="Computer : O",
        width=10,
        state=DISABLED
    )
    l2.grid(row=2, column=1)

    create_board_pc(game_board, l1, l2)

# Initialize game board for two players
def withplayer(game_board):
    game_board.destroy()

    game_board = Tk()
    game_board.title("Tic Tac Toe")

    l1 = Button(game_board, text="Player 1 : X", width=10)
    l1.grid(row=1, column=1)

    l2 = Button(
        game_board,
        text="Player 2 : O",
        width=10,
        state=DISABLED
    )
    l2.grid(row=2, column=1)

    create_board_pl(game_board, l1, l2)

# Create GUI for playing with computer
def create_board_pc(game_board, l1, l2):
    global button

    button = []

    for i in range(3):
        button.append([])

        for j in range(3):
            get_t = partial(get_text_pc, i, j, game_board, l1, l2)

            button[i].append(
                Button(
                    game_board,
                    bd=5,
                    command=get_t,
                    height=4,
                    width=8
                )
            )

            button[i][j].grid(row=i, column=j)

    game_board.mainloop()

# Create GUI for playing with another player
def create_board_pl(game_board, l1, l2):
    global button

    button = []

    for i in range(3):
        button.append([])

        for j in range(3):
            get_t = partial(get_text, i, j, game_board, l1, l2)

            button[i].append(
                Button(
                    game_board,
                    bd=5,
                    command=get_t,
                    height=4,
                    width=8
                )
            )

            button[i][j].grid(row=i, column=j)

    game_board.mainloop()

# Main function
def play():
    global board, sign

    board = [[" " for x in range(3)] for y in range(3)]
    sign = 0

    menu = Tk()
    menu.geometry("250x250")
    menu.title("Tic Tac Toe")

    wpc = partial(withpc, menu)
    wpl = partial(withplayer, menu)

    head = Button(
        menu,
        text="-----Welcome to tic-tac-toe-----",
        activeforeground="red",
        activebackground="yellow",
        bg="red",
        fg="yellow",
        width=500,
        font="summer",
        bd=5
    )

    B1 = Button(
        menu,
        text="Single Player",
        command=wpc,
        activeforeground="red",
        activebackground="yellow",
        bg="red",
        fg="yellow",
        width=500,
        font="summer",
        bd=5
    )

    B2 = Button(
        menu,
        text="Multi Player",
        command=wpl,
        activeforeground="red",
        activebackground="yellow",
        bg="red",
        fg="yellow",
        width=500,
        font="summer",
        bd=5
    )

    B3 = Button(
        menu,
        text="Exit",
        command=menu.quit,
        activeforeground="red",
        activebackground="yellow",
        bg="red",
        fg="yellow",
        width=500,
        font="summer",
        bd=5
    )

    head.pack(side="top")
    B1.pack(side="top")
    B2.pack(side="top")
    B3.pack(side="top")

    menu.mainloop()

# Call main function
if __name__ == "__main__":
    play()
