n = int(input())

players = {}
logins = []
for _ in range(n):
    p = input().split()
    players[p[1]] = p[-1][:-1]

id = 0
for k, v in players.items():
    if v == "in":
        logins.append(id)
    id += 1

print(*logins)