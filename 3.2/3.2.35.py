grid = [list(input()) for _ in range(6)]

def loc(n):
    for i in range(6):
        for j in range(6):
            if grid[i][j] == str(n):
                return i, j

def move(a, b, c, d):
    if a - c == 1:
        return "S"
    if c - a == 1:
        return "N"
    if b - d == 1:
        return "W"
    if d - b == 1:
        return "E"

dir = []
for i in range(9):
    a, b = loc(i)
    c, d = loc(i+1)
    dir.append(move(a, b, c, d))

print("".join(dir))