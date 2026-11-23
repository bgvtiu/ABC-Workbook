board = [list(input()) for _ in range(8)]

def mark(n, m):
    for x in range(8):
        for y in range(8):
            if (x == n or y == m) and board[x][y] != "R":
                board[x][y] = "*"

for i in range(8):
    for j in range(8):
        if board[i][j] == "R":
            mark(i, j)

for row in board:
    print("".join(row))