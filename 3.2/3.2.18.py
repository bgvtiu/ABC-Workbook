board = [list(input()) for _ in range(8)]

steps = [
    (1, 1), (1, -1), (-1, 1), (-1, -1),
    (0, 1), (0, -1), (1, 0), (-1, 0),
]

def mark(n, m):
    for x, y in steps:
        nx = n + x
        ny = m + y
        if 0 <= nx < 8 and 0 <= ny < 8 and board[nx][ny] != "K":
            board[nx][ny] = "*"

for i in range(8):
    for j in range(8):
        if board[i][j] == "K":
            mark(i, j)

for row in board:
    print("".join(row))