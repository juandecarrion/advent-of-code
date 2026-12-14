from pathlib import Path

TEST = False
print(f"{TEST=}")

day = Path(__file__).stem
input_file = f"{day}.test.txt" if TEST else f"{day}.txt"
D = Path(input_file).read_text().strip()
G = [list(row) for row in D.splitlines()]
R = len(G)
C = len(G[0])


P = []
for r in range(R):
    for c in range(C):
        if G[r][c] == "#":
            P.append((r, c))
PS = set(P)

ans1 = 0
ans2 = 0

for p0 in P:
    for p1 in P:
        r0, c0 = p0
        r1, c1 = p1

        dr = r1 - r0
        dc = c1 - c0

        r2, c2 = r1 + dc, c1 - dr
        r3, c3 = r2 - dr, c2 - dc

        if r0 <= r1 and c0 < c1 and (r2, c2) in PS and (r3, c3) in PS:
            if r0 == r1:
                ans1 += 1
            ans2 += 1


print(ans1)
print(ans2)
