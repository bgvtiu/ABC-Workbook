n, m = [int(x) for x in input().split()]
a = [int(x) for x in input().split()]
b = [int(x) for x in input().split()]

afreq = {}
for c in a:
    if c not in afreq:
        afreq[c] = 0
    afreq[c] += 1

bfreq = {}
for c in b:
    if c not in bfreq:
        bfreq[c] = 0
    bfreq[c] += 1

discard = 0

for c in afreq.keys():
    if c in bfreq:
        discard += abs(afreq[c] - bfreq[c])
    else:
        discard += afreq[c]
        
    
for c in bfreq.keys():
    if c not in afreq:
        discard += bfreq[c]
    else:
        continue

print(discard)