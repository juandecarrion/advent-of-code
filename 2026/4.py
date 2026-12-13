from pathlib import Path

TEST = False
print(f"{TEST=}")

day = Path(__file__).stem
input_file = f"{day}.test.txt" if TEST else f"{day}.txt"
D = Path(input_file).read_text().strip()


ans1 = 0
ans2 = 0


TC1 = {
    "rgbrgbrgbr": 3,
    "?rv": 2,
    "o??v???y": 5,
    "??bg?v??": 4,
    "??b?????": 1,
    "???": 1,
}


def find_pattern_size(s):
    for chunk_size in range(1, len(s)):
        chunks = [s[i : i + chunk_size] for i in range(0, len(s), chunk_size)]
        pattern = chunks.pop(0)
        matches = True
        for chunk in chunks:
            for i in range(len(chunk)):
                if pattern[i] == "?":
                    pattern = pattern[:i] + chunk[i] + pattern[i + 1 :]
                elif chunk[i] != "?" and chunk[i] != pattern[i]:
                    matches = False
                    break
        if matches:
            return chunk_size
    return len(s)


for tc, expected in TC1.items():
    result = find_pattern_size(tc)
    assert result == expected

for l in D.splitlines():
    ans1 += find_pattern_size(l)

joint_s = "".join(D.splitlines())

ans2 = find_pattern_size(joint_s)

print(ans1)
print(ans2)
