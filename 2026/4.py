from pathlib import Path

TEST = 1
print(f"{TEST=}")

day = Path(__file__).stem
input_file = f"{day}.{TEST}.txt" if TEST else f"{day}.txt"
input_str = open(input_file).read().rstrip()
lines = input_str.split("\n")


def split_into_chunks(s, chunk_size):
    return list(s[0 + i:chunk_size + i] for i in range(0, len(s), chunk_size))


def calc_p1(s):
    min_chunk_size = 1

    works = False

    while min_chunk_size < len(s):
        chunks = split_into_chunks(s, min_chunk_size)
        pass
        min_chunk_size += 1
    

def main():
    p1 = 0
    p2 = 0

    tc1 = {
        "rgbrgbrgbr": 3,
        "?rv": 2,
        "o??v???y": 5,
        "??bg?v??": 4,
        "??b?????": 1,
        "???": 1,
    }

    for s, expected_result in tc1.items():
        result = calc_p1(s)
        assert result == expected_result

    print(p1)
    print(p2)
    pass


if __name__ == "__main__":
    main()
