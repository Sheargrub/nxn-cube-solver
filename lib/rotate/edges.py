rot_edge_cycles = {
    'f': [
        [(0, 1), (1, 5), (1, 3), (1, 2)],
        [(0, 5), (3, 5), (2, 3), (0, 2)],
        [(0, 4), (4, 5), (3, 4), (2, 4)],
    ],
    'b': [
        [(0, 4), (2, 4), (3, 4), (4, 5)],
        [(0, 5), (0, 2), (2, 3), (3, 5)],
        [(0, 1), (1, 2), (1, 3), (1, 5)],
    ],
    'l': [
        [(0, 4), (0, 5), (0, 1), (0, 2)],
        [(4, 5), (1, 5), (1, 2), (2, 4)],
        [(3, 4), (3, 5), (1, 3), (2, 3)],
    ],
    'r': [
        [(3, 4), (2, 3), (1, 3), (3, 5)],
        [(4, 5), (2, 4), (1, 2), (1, 5)],
        [(0, 4), (0, 2), (0, 1), (0, 5)],
    ],
    'u': [
        [(4, 5), (3, 5), (1, 5), (0, 5)],
        [(0, 1), (0, 4), (3, 4), (1, 3)],
        [(2, 4), (2, 3), (1, 2), (0, 2)],
    ],
    'd': [
        [(0, 2), (1, 2), (2, 3), (2, 4)],
        [(0, 1), (1, 3), (3, 4), (0, 4)],
        [(0, 5), (1, 5), (3, 5), (4, 5)],
    ],
}

def rot_edge(e, dir, cw=True):
    assert len(e) == 2, "len(e) != 2"
    assert e[0] < e[1], "e[0] >= e[1]"
    assert all([0 <= x <= 5 for x in e]), f"Edge {e} contains invalid face value"

    cycle = None
    for c in rot_edge_cycles[dir]:
        if e in c: cycle = c
    if cycle == None:
        raise ValueError(f"Could not map {e} to {dir}")
    idx = cycle.index(e)
    if cw: idx += 1
    else: idx += 3
    return cycle[idx % 4]

def rot_edges(es, dir, cw=True):
    return [rot_edge(e, dir, cw) for e in es]