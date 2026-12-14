from pathlib import Path

TEST = 0
print(f"{TEST=}")


def trim_graph(old_graph):
    new_graph = {}
    to_keep = set()
    for k, v in old_graph.items():
        if len(v) == 4:
            to_keep.add(k)
    for k, v in old_graph.items():
        if k in to_keep:
            new_graph[k] = [n for n in v if n in to_keep]

    return new_graph


def get_corners(graph):
    result = []
    for k, v in graph.items():
        if len(v) == 2:
            result.append(k)

    return result


def get_sides(graph):
    result = []
    for k, v in graph.items():
        if len(v) == 3:
            result.append(k)

    return result


def get_value(m, graph, pos):
    adjacent_pos = []
    directions = [
        [0, 1],
        [1, 0],
        [0, -1],
        [-1, 0],
    ]
    for d in directions:
        adjacent_pos.append((pos[0] + d[0], pos[1] + d[1]))
    for ap in adjacent_pos:
        if ap in m:
            for apv in graph[m[ap]]:
                if apv not in m.values():
                    return apv
    return None


def get_map(graph, corners, option):
    sides = get_sides(graph)
    m = {
        (0, 0): option[0],
        (0, 1): option[1],
    }
    directions = [
        [0, 1],
        [1, 0],
        [0, -1],
        [-1, 0],
    ]

    pos = (0, 1)
    sides.remove(option[1])
    for d in directions:
        found = True
        while found:
            found = False
            next_candidates = graph[m[pos]]
            for nc in next_candidates:
                if nc in sides:
                    sides.remove(nc)
                    pos = (
                        pos[0] + d[0],
                        pos[1] + d[1],
                    )
                    m[pos] = nc
                    found = True
        next_candidates = graph[m[pos]]
        for nc in next_candidates:
            if nc in corners:
                pos = (
                    pos[0] + d[0],
                    pos[1] + d[1],
                )
                m[pos] = nc

    new_graph = {}
    for k, v in graph.items():
        if k not in m.values():
            new_v = [n for n in v if n not in m.values()]
            new_graph[k] = new_v

    corners = get_corners(new_graph)

    sides = get_sides(new_graph)

    start_pos = (1, 1)
    v = get_value(m, graph, start_pos)
    m[start_pos] = v

    start_pos = (1, 2)
    v = get_value(m, graph, start_pos)
    m[start_pos] = v

    pass

    return m


def main():
    day = Path(__file__).stem
    input_file = f"{day}.{TEST}.txt" if TEST else f"{day}.txt"
    input_str = open(input_file).read().rstrip()
    lines = input_str.split("\n")

    p1 = 0
    p2 = 0

    graph = {}

    for l in lines:
        left, right = l.split("-")
        for r in right.split(","):
            left = int(left)
            r = int(r)
            graph.setdefault(left, []).append(r)
            graph.setdefault(r, []).append(left)

    nnodes = {}
    for left, right in graph.items():
        nnodes[left] = len(right)

    p1graph = graph
    while len(p1graph) > 1:
        p1graph = trim_graph(p1graph)

    corners = get_corners(graph)

    options = []
    for c in corners:
        options.append([c, graph[c][0]])
        options.append([c, graph[c][1]])

    for o in options:
        m = get_map(graph, corners, o)

    p1 += list(p1graph.keys())[0]

    print(p1)
    print(p2)
    pass


if __name__ == "__main__":
    main()
