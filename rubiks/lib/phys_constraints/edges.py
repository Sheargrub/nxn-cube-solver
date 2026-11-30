from z3 import *
from lib.util.aliases import *
from lib.util.orientation import *

# Takes in a list of tuples of form (postfix_l, postfix_r)
def get_constraints_edge_pclass(pclass):
    ln = len(pclass)
    if ln != 12 and ln != 24:
        raise ValueError(len(pclass))
    cnst_edges = []
    
    # Pairs only exist on |P|/12 cubies
    for c in range(6):
        for o in range(c+1, 6):
            candidates = [(And(Or(Bool(f"{c}{l}"), Bool(f"{c}{r}")), Or(Bool(f"{o}{l}"), Bool(f"{o}{r}"))), 1) for (l, r) in pclass]
            center_k = [Bool(face_center_alias(c, k)) for k in range(6)]
            center_o = [Bool(face_center_alias(o, k)) for k in range(6)]
            cnst_edges.append(Implies(
                And(*[Implies(center_o[i], Not(center_k[(i+3)%6])) for i in range(6)]),
                PbEq(candidates, math.floor(ln/12.0)),
            ))

    # Pairs are on valid color pairs
    for (l, r) in pclass:
        for c in range(6):
            for o in range(c+1, 6):
                candidates = []
                for i, j, k in R:
                    candidates.append(Implies(
                        And(
                            Or(Bool(f"{c}{l}"), Bool(f"{c}{r}")),
                            Or(Bool(f"{o}{l}"), Bool(f"{o}{r}")),
                        ),
                        And(
                            Or(Bool(corner_alias(c, i, j, k)), Bool(corner_alias(c, j, k, i))),
                            Or(Bool(corner_alias(o, i, j, k)), Bool(corner_alias(o, j, k, i))),
                        ),
                    ))
                cnst_edges.append(Or(*candidates))

    # Pairs have two colors
    for c in range(6):
        for l, r in pclass:
            next = Not(And(Bool(f"{c}{l}"), Bool(f"{c}{r}")))
            cnst_edges.append(next)
    
    return cnst_edges

def get_constraints_edges(N):
    cnst_edges = []
    pclasses = []

    # Centers
    if N % 2 == 1:
        pclass = []
        for k in range(6):
            for i in range(k+1, 6):
                if k % 3 != i % 3:
                    pclass.append((edge_mono_alias("", k, i), edge_mono_alias("", i, k)))
        pclasses.append(pclass)

    # Others
    D = math.floor((N-2) / 2.0)
    for d in range(D):
        pclass = []
        for (k, i, j) in R:
            pclass.append((edge_paired_alias("", k, i, j, d+1), edge_paired_alias("", i, k, j, d+1)))
        pclasses.append(pclass)

    for pclass in pclasses:
        cnst_edges += get_constraints_edge_pclass(pclass)

    return cnst_edges
