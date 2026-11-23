board = [list(input()) for _ in range(8)]

def mark(row, col, x, y, block):
    while 0 <= row < 8 and 0 <= col < 8 and board[row][col] != block:
        if board[row][col] == ".":
            board[row][col] = "*"
        row += x
        col += y

for i in range(8):
    for j in range(8):
        if board[i][j] == "R":
            mark(i, j, 1, 0, "B")
            mark(i, j, -1, 0, "B")
            mark(i, j, 0, 1, "B")
            mark(i, j, 0, -1, "B")

        if board[i][j] == "B":
            mark(i, j, 1, 1, "R")
            mark(i, j, -1, -1, "R")
            mark(i, j, -1, 1, "R")
            mark(i, j, 1, -1, "R")

for row in board:
    print("".join(row))