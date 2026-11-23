board = [list(input()) for _ in range(8)]

ksteps = [
    (1, 1), (1, -1), (-1, 1), (-1, -1),
    (0, 1), (0, -1), (1, 0), (-1, 0),
]
nsteps = [
    (-2, -1), (-2, 1), (-1, -2), (-1, 2),
    (1, -2), (1, 2), (2, -1), (2, 1),
]

def mark(n, m, l):
    for x, y in l:
        nx = n + x
        ny = m + y
        if 0 <= nx < 8 and 0 <= ny < 8 and board[nx][ny] == ".":
            board[nx][ny] = "*"

for i in range(8):
    for j in range(8):
        if board[i][j] == "K":
            mark(i, j, ksteps)
        if board[i][j] == "N":
            mark(i, j, nsteps)

for row in board:
    print("".join(row))