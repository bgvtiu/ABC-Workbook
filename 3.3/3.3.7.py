n = int(input())

players = {}
logins = []
id = 0
for _ in range(n):
    p = input().split()[1]

    if p not in players:
        players[p] = id
        id += 1

    logins.append(players[p])

print(*logins)