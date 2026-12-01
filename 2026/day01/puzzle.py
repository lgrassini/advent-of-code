import math
from collections import Counter

counts = Counter()
with open("input.txt", encoding="utf-8") as f:
    for line in f:
        counts[line.strip()] += 1

# Part 1: most common
top3 = counts.most_common(3)
result = math.prod(int(key) for key, _ in top3)
print(result)

# Part 2: 3 less common
rarest3 = counts.most_common()[-3:]
result = math.prod(int(key) for key, _ in rarest3)
print(result)

