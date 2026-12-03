from functools import lru_cache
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


@lru_cache(maxsize=None)
def dist(current, target):
    if current == target:
        return 6
    c_idx = WAYPOINTS.index(current)
    t_idx = WAYPOINTS.index(target)
    return (t_idx - c_idx) % 6


def part1(s):
    place = 'r'

    result = 0
    for target in s:
        result += dist(place, target)
        place = target

    return result

for program, distance in tcs1.items():
    assert part1(program) == distance


tcs2 = {
    "rybryb": 32,
    "vrvbvg": 33,
    "groovyyoyo": 55,
    "roygbvroygbvroygbv": 103,
}


def find_next_target(s, place):
    s = list(s)
    max_distance = 0
    next_target = None
    for c in s:
        _distance = dist(place, c)
        if _distance > max_distance:
            next_target = c
            max_distance = _distance
    s.pop(s.index(next_target))
    return "".join(s), next_target




def part2(s):
    place = "r"

    _result = 0
    while len(s):
        s, next_place = find_next_target(s, place)
        _result += dist(place, next_place)
        place = next_place

    return _result


for program, distance in tcs2.items():
    result = part2(program)
    assert result == distance


p1 = 0
p2 = 0

p1 += part1(input_str)
p2 += part2(input_str)


print(p1)
print(p2)
pass
