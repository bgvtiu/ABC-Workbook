r, c, t = [int(x) for x in input().split()]
grid = [input().split() for _ in range(r)]
teams = [[] for _ in range(t)]

count = 0
for i in range(r):
    for j in range(c):
        teams[count].append(grid[i][j])
        count += 1

        if count == t:
            count = 0

for row in teams:
    print(" ".join(row))