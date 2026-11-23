r, c = [int(x) for x in input().split()]
board = [input() for _ in range(r)]

def pos(p):
    for i in range(r):
        for j in range(c):
            if board[i][j] == p:
                return(i, j)

a = pos("A")
b = pos("B")

print(abs(a[0]-b[0]) + abs(a[1]-b[1]))