from collections import Counter
from math import prod

with open("input.txt", "r") as input:
    ids = [int(n) for n in input.read().splitlines()]

counts = Counter(ids)

print(counts.most_common()[::-1][:3])
print(prod([n for n, k in counts.most_common()[::-1][:3]]))