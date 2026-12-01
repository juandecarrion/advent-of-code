from pathlib import Path
from typing import Any

TEST = False
print(f"{TEST=}")

day = Path(__file__).stem
input_file = f"{day}.test.txt" if TEST else f"{day}.txt"
input_str = open(input_file).read().rstrip()
lines = input_str.split("\n")


count: dict[int, int] = {}

for l in lines:
    number = int(l)
    if number in count:
        count[number] += 1
    else:
        count[number] = 1

most_common = sorted(count, key=count.get, reverse=True)[:3]
less_common = sorted(count, key=count.get, reverse=False)[:3]

p1 = 0
p2 = 0

p1 += most_common[0] * most_common[1] * most_common[2]
p2 += less_common[0] * less_common[1] * less_common[2]


print(p1)
print(p2)
pass
