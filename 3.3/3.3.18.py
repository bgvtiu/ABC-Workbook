from string import ascii_lowercase

n = int(input())
line = ""
for _ in range(n):
    line = (f"{line}{input()}")

freq = {}
for l in ascii_lowercase:
    if line.count(l) not in freq:
        freq[line.count(l)] = []

    freq[line.count(l)].append(l) 

for k in sorted(list(freq.keys())):
    print(f"{k}: {" ".join(freq[k])}")