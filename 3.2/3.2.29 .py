board = [list(input()) for _ in range(8)]

rook = [
    (0,1), (0, -1), (-1, 0), (1, 0)
]
bishop = [
    (-1, 1), (1, 1), (-1, -1), (1, -1)
]
king = [
    (-1, 1), (0, 1), (1,1), (-1, 0), 
    (1, 0), (-1,-1), (0,-1), (1,-1)
]
knight = [
    (-2, -1), (-2, 1), (-1, -2), (-1, 2),
    (1, -2), (1, 2), (2, -1), (2, 1),
]

queen = [
    (-1, 1), (0, 1), (1,1), (-1, 0), 
    (1, 0), (-1,-1), (0,-1), (1,-1)
]

def mark(n, m, l):
    for x, y in l:
        nx = n + x
        ny = m + y
        while 0 <= nx < 8 and 0 <= ny < 8 and board[nx][ny] in ".*":
            board[nx][ny] = "*"
            nx += x
            ny += y     

def mark2(n, m, l):
    for x, y in l:
        nx = n + x
        ny = m + y
        if 0 <= nx < 8 and 0 <= ny < 8 and board[nx][ny] in ".*":
            board[nx][ny] = "*"
            nx += x
            ny += y     

for i in range(8):
    for j in range(8):
        if board[i][j] == "R":
            mark(i, j, rook)
        elif board[i][j] == "B":
            mark(i,j, bishop)
        elif board[i][j] == "N":
            mark2(i, j, knight)
        elif board[i][j] == "K":
            mark2(i,j, king)
        elif board[i][j] == "Q":
            mark(i,j, queen)

for row in board:
    print("".join(row))
