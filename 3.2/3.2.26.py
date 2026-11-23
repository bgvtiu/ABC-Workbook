board = [list(input()) for _ in range(8)]

def mark(n, m):
    for x in range(8):
        for y in range(8):
            if (x == n or y == m or abs(x-n) == abs(y-m)) and board[x][y] != "Q":
                board[x][y] = "*"

for i in range(8):
    for j in range(8):
        if board[i][j] == "Q":
            mark(i, j)

for row in board:
    print("".join(row))