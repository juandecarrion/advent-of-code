from pathlib import Path
from typing import Any

TEST = False
print(f"{TEST=}")

day = Path(__file__).stem
input_file = f"{day}.test.txt" if TEST else f"{day}.txt"
input_str = open(input_file).read().rstrip()
lines = input_str.split("\n")

WAYPOINTS = "roygbv"


tcs1 = {
    "obbvb": 16,
    "roygbv": 11,
    "vbgyor": 30,
    "vvvvvv": 35,
}


def dist(current, target):
    if current == target:
        return 6
    c_idx = WAYPOINTS.index(current)
    t_idx = WAYPOINTS.index(target)
    return (t_idx - c_idx) % 6


def part1(s):
    place = 'r'

    _answer = 0
    for target in s:
        _answer += dist(place, target)
        place = target

    return _answer

for program, answer in tcs1.items():
    assert part1(program) == answer

p1 = 0
p2 = 0

p1 += part1(input_str)
p2 += 0


print(p1)
print(p2)
pass
