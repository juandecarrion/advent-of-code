from itertools import permutations, chain
from pathlib import Path

TEST = True
print(f"{TEST=}")

day = Path(__file__).stem
input_file = f"{day}.test.txt" if TEST else f"{day}.txt"
D = Path(input_file).read_text().strip()
O = D.split()

ans1 = 0
ans2 = 0

S = [9] if TEST else [2, 3, 9]

P = list(
    chain.from_iterable(
        permutations(O, r) for r in range(1, 3 + 1)
    )
)

TC1 = [
    (0, "[9]", 9),
    (9, "[9]", 99),
    (9, "[*9]", 81),
    (9, "[/2]", 4),
    (81, "[/2]", 40),
    (81, "[1->9]", 89),
    (123, "[oct]", 173),
    (173, "[oct]", 255),
    (123, "[bksp]", 12),
    (1, "[bksp]", 0),
    (0, "[bksp]", 0),
]


def apply_op(value, op):
    result = value
    if op == "[oct]":
        result = int(f"{value:o}")
    elif op == "[bksp]":
        if value > 0:
            result = str(value)[:-1]
            result = int(result) if result.isdigit() else 0
    elif op[1] == "*":
        factor = int(str(op)[2:-1])
        result = factor * result
    elif op[1] == "/":
        factor = int(str(op)[2:-1])
        result = value // factor
    elif op[2] == "-" and op[3] == ">":
        result = int(str(value).replace(op[1], op[4]))
    else:
        result = "" if value == "0" else str(value)
        result += op[1]
        result = int(result)
    return result


for tc in TC1:
    value, op, expected = tc
    try:
        result = apply_op(value, op)
        assert result == expected
    except AssertionError:
        pass

print(ans1)
print(ans2)
