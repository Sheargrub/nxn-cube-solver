from z3 import *
from lib.util.aliases import *
from lib.util.orientation import *

def single_surface_uniqueness(aliases):
    cnst_uniqueness = []
    for a in aliases:
        antialiases = []
        for b in aliases:
            if b != a:
                antialiases.append(Not(Bool(b)))
        cnst_uniqueness.append(Implies(Bool(a), And(*antialiases)))
    cnst_uniqueness.append(Or(*list([Bool(a) for a in aliases])))
    return cnst_uniqueness

def get_constraints_uniqueness(N):
    cnst_uniqueness = []
    D = math.floor((N-2) / 2.0)

    # Cornered
    for (k, i, j) in R:
        aliases = [corner_alias(c, k, i, j) for c in range(6)]
        cnst_uniqueness += single_surface_uniqueness(aliases)
        if N > 3:
            for a in range(D):
                cw_edge_aliases = [edge_paired_alias(c, k, i, j, a+1) for c in range(6)]
                ccw_edge_aliases = [edge_paired_alias(c, i, k, j, a+1) for c in range(6)]
                cnst_uniqueness += single_surface_uniqueness(cw_edge_aliases)
                cnst_uniqueness += single_surface_uniqueness(ccw_edge_aliases)
                for b in range(D):
                    face_aliases = [face_semicorner_alias(c, k, i, j, a+1, b+1) for c in range(6)]
                    cnst_uniqueness += single_surface_uniqueness(face_aliases)

    # Centered
    if N % 2 == 1:
        for (k, i, _) in R:
            aliases = [edge_mono_alias(c, k, i) for c in range(6)]
            cnst_uniqueness += single_surface_uniqueness(aliases)
            for d in range(D):
                aliases = [face_semicenter_alias(c, k, i, d+1) for c in range(6)]
                cnst_uniqueness += single_surface_uniqueness(aliases)

    # Even for even N, we want to infer true centers
    for k in range(6):
        aliases = [face_center_alias(c, k) for c in range(6)]
        cnst_uniqueness += single_surface_uniqueness(aliases)

    return cnst_uniqueness
