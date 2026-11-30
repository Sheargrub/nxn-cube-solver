from lib.util.orientation import *

# Sanity check: every value in R_tl_basis should be one
counts = [0] * 24
for r in range(len(R_tl_basis)):
    for i in range(len(R_tl_basis[0])):
        a = 4*R_basis[r][i] - 2*R_tl_basis[r][i][1] - R_tl_basis[r][i][0]
        counts[a] += 1
        if counts[a] > 1: print(f"violation at {r} {R_basis[r]}, element {i}")
valid_list = [c == 1 for c in counts]
assert(all(valid_list))