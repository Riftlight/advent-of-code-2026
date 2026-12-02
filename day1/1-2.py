from collections import defaultdict
from datagetter import get_day

data: str = get_day(1)

freqs = defaultdict(int)

for line in data.splitlines():
    freqs[int(line)] += 1

top_3 = sorted(freqs, key=lambda k: freqs[k])[:3]

res = 1
for n in top_3:
    res *= n

print(res)