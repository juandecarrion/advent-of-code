from pathlib import Path

TEST = 0
print(f"{TEST=}")

day = Path(__file__).stem
input_file = f"{day}.{TEST}.txt" if TEST else f"{day}.txt"
input_str = open(input_file).read().rstrip()
lines = input_str.split("\n")

p1 = 0
p2 = 0


def to_grid(_lines):
    result = {}
    for x in range(len(_lines)):
        for y in range(len(_lines[x])):
            result[(x, y)] = _lines[x][y]
    return result


grid = to_grid(lines)

for x in range(len(lines)):
    for y in range(len(lines[x])):
        if grid[x, y] == "#":
            offset = 1
            while x + offset < len(lines) and y + offset < len(lines[x]):
                if (True and
                        grid[x + offset, y] == "#" and
                        grid[x, y + offset] == "#" and
                        grid[x + offset, y + offset] == "#"):
                    p1 += 1
                    p2 += 1
                offset += 1

for x in range(len(lines)):
    for y in range(len(lines[x])):
        if grid[x, y] == "#":
            offset = 1
            while (True and
                   x + offset < len(lines) and
                   y + offset < len(lines[x])
            ):
                if (True and
                        grid[x + offset, y] == "#" and
                        grid[x, y + offset] == "#" and
                        grid[x + offset, y + offset] == "#"):
                    p2 += 1
                offset += 1

print(p1)
print(p2)
pass

"""
#.#.#
.#.#.
..#..
.....
#...#
"""

"""
#.#.#........
#...#........
..#..........
.............
#...#........
"""

"""
#.....#......
.............
.............
.............
#...#........
"""
