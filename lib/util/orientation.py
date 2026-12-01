R_basis = [(0, 1, 2), (0, 4, 5), (0, 5, 1), (0, 2, 4), (3, 2, 1), (3, 1, 5), (3, 5, 4), (3, 4, 2)]
R = []
for r in R_basis:
    R.append(r)
    R.append((r[1], r[2], r[0]))
    R.append((r[2], r[0], r[1]))

# Provide coordinate mappings for R to allow translation to/from face matrices
R_tl_basis = [
    ((-1, -1), (-1, 0), (0, 0)),
    ((0, 0), (0, -1), (0, 0)),
    ((0, -1), (-1, 0), (0, 0)),
    ((-1, 0), (-1, 0), (-1, -1)),
    ((-1, 0), (0, -1), (-1, -1)),
    ((0, 0), (0, -1), (-1, -1)),
    ((0, -1), (0, -1), (0, 0)),
    ((-1, -1), (-1, 0), (-1, -1)),
]
R_tl = []
for r in R_tl_basis:
    R_tl.append(r)
    R_tl.append((r[1], r[2], r[0]))
    R_tl.append((r[2], r[0], r[1]))

# A more straightforward layout graph is also useful for interpreting edges
# (up, right, down, left)
neighbors = [
    [5, 1, 2, 4],
    [5, 3, 2, 0],
    [1, 3, 4, 0],
    [5, 4, 2, 1],
    [5, 0, 2, 3],
    [4, 3, 1, 0],
]

neighbors_coord_map = lambda x, y : [(0, y), (x, -1), (-1, y), (x, 0)] # top, right, bottom, left
