from string import ascii_lowercase

n = int(input())
line = ""
for _ in range(n):
    line = (f"{line}{input()}")

ctr = []
for l in ascii_lowercase:
    ctr.append(line.count(l))

ctr.sort()
if ctr[0] != ctr[-1]:
    ctr[0] += 1
    ctr[-1] -= 1

beauty = 1
for c in ctr:
    beauty *= c + 1

print(beauty)