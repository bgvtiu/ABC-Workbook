board = [list(input()) for _ in range(8)]

steps = [
    (-2, -1), (-2, 1), (-1, -2), (-1, 2),
    (1, -2), (1, 2), (2, -1), (2, 1),
]

def mark(n, m):
    for x, y in steps:
        nx = n + x
        ny = m + y
        if 0 <= nx < 8 and 0 <= ny < 8 and board[nx][ny] != "N":
            board[nx][ny] = "*"

for i in range(8):
    for j in range(8):
        if board[i][j] == "N":
            mark(i, j)

for row in board:
    print("".join(row))