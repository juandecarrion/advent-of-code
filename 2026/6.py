from pathlib import Path

TEST = 1
print(f"{TEST=}")

day = Path(__file__).stem
input_file = f"{day}.{TEST}.txt" if TEST else f"{day}.txt"
input_str = open(input_file).read().rstrip()
lines = input_str.split("\n")


def main():
    p1 = 0
    p2 = 0

    pass

    print(p1)
    print(p2)
    pass


if __name__ == "__main__":
    main()
