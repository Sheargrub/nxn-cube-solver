from z3 import *
from lib.util.aliases import *
from lib.util.orientation import *

def corner_there_exists(c, o):
    cnst_corners = []
    for (x, y, z) in R:
        cnst_corners.append(And(
            Bool(corner_alias(c, x, y, z)),
            Bool(corner_alias(o, y, z, x)),
        ))
    return Or(*cnst_corners)

def corner_there_exists_strict(c, o, p):
    cnst_corners = []
    for (x, y, z) in R:
        cnst_corners.append(And(
            Bool(corner_alias(c, x, y, z)),
            Bool(corner_alias(o, y, z, x)),
            Bool(corner_alias(p, z, x, y)),
        ))
    return Or(*cnst_corners)

def get_constraints_corners(N=2): # Parameter technically has no purpose but is included for API convenience
    cnst_corners = []
    for (i, j, k) in R:
        for (m, n, o) in R: # Uniqueness of colors
            if set((i, j, k)) != set((m, n, o)): # Small optimization
                col_triads = [(a, b, c) for a in range(6) for b in range(6) for c in range(6) if a != b and b != c and c != a]
                for a, b, c in col_triads:
                    cnst_corners.append(Implies(
                        And(
                            Bool(corner_alias(a, i, j, k)),
                            Bool(corner_alias(b, j, k, i)),
                            Bool(corner_alias(c, k, i, j)),
                        ),
                        And(
                            Not(And(
                                Bool(corner_alias(a, m, n, o)),
                                Bool(corner_alias(b, n, o, m)),
                                Bool(corner_alias(c, o, m, n)),
                            )),
                            Not(And(
                                Bool(corner_alias(c, m, n, o)),
                                Bool(corner_alias(b, n, o, m)),
                                Bool(corner_alias(a, o, m, n)),
                            )),
                        ),
                    ))
        for c in range(6):
            cnst_corners.append(Implies( # Distinctness of colors
                Bool(corner_alias(c, i, j, k)),
                And(
                    Not(Bool(corner_alias(c, j, k, i))),
                    Not(Bool(corner_alias(c, k, i, j)))
                )
            ))
            for o in [x for x in range(6) if x != c]:
                cnst_corners.append(Implies(
                    And(
                        Bool(corner_alias(c, i, j, k)),
                        Bool(corner_alias(o, j, k, i))
                    ),
                    corner_there_exists(o, c)
                ))
                for p in [x for x in range(6) if x != c]:
                    cnst_corners.append(Implies(
                        And(
                            Bool(face_center_alias(c, i)),
                            Bool(face_center_alias(o, j)),
                            Bool(face_center_alias(p, k))
                        ),
                        corner_there_exists_strict(c, o, p)
                    ))
    return cnst_corners