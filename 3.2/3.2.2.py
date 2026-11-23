q = int(input())
f = [[int(x) for x in input().split()] for _ in range(q)]
n = int(input())
h = [int(x) for x in input().split()]

for i in range(q):
    ctr = 0
    for j in range(f[i][0]-1, f[i][1]):
        if h[j] <= f[i][2]:
            ctr += 1

    print(ctr)