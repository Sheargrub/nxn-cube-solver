from lib.util.orientation import *

def corner_commutators(i, j, k):
    cycles = []
    r = (i, j, k)
    for a, b, c in R:
        if a in r and (b in r or c in r):
            cycles.append((a, b, c))
    return cycles

# Warning: pulls from R and R_tl; will behave badly if cw ordering isn't respected
def get_color_tuple_from_corner(faces, i, j, k):
    idx = R.index((i, j, k))
    coords = R_tl[idx]
    rxy = [(r, coords[a][0], coords[a][1]) for a, r in enumerate((i, j, k))]
    out = [faces[r][x][y] for r, x, y in rxy]
    return (out[0], out[1], out[2])

def get_color_set_from_corner(faces, i, j, k):
    return set(get_color_tuple_from_corner(faces, i, j, k))