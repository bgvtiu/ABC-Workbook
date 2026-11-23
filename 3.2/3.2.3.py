n = int(input())
k = [[int(input()), input().split()] for _ in range(n)]
q = int(input())
names = [input() for _ in range(q)]

for i in range(q):
    ctr = 0
    for j in range(n):
        if names[i] in k[j][1]:
            ctr += 1

    if ctr == n: print("ALL")
    elif ctr == 0: print("NONE")
    else: print("SOME")