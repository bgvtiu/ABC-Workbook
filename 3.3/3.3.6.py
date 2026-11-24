n = int(input())

players = set()
for _ in range(n):
    p = input().split()[1]

    if p not in players:
        players.add(p)

print(len(players))