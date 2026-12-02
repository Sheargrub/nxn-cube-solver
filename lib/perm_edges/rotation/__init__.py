import math
from z3 import *
from lib.util.converters import *
from lib.util.generators import *
from lib.util.orientation import *
from lib.rotate import *
from lib.rotate.edges import *

ZERO_MOD_TWO = set([0, 2, 4, 6, 8, 10, 12])
ZERO_MOD_TWO_SHORT = set([0, 2, 4])

# where d is distance from each center edge
def get_edge_misalignments(faces, d=0, centers=None):
    n = len(faces[0])
    if centers == None: centers = infer_centers(faces)
    assert d <= (n-2)/2, f"d={d} too large for size {n}"

    misalignments = {}
    D1 = math.ceil(n/2) - 1 # Either center or left of center
    D2 = math.floor(n/2) # Either center or right of center
    ncm1 = neighbors_coord_map(D1-d, D1-d)
    ncm2 = neighbors_coord_map(D2+d, D2+d)
    for f, opp in [e for c in rot_edge_cycles['u'] for e in c]:
        neighbor_idx = neighbors[f].index(opp)
        (i, j) = ncm1[neighbor_idx]
        if n % 2 == 1 and d == 0:
            misalignments[f"{f},{opp}"] = (faces[f][i][j] != centers[f])
        else:
            misalignments[f"{f},{opp},-"] = (faces[f][i][j] != centers[f])
            (i, j) = ncm2[neighbor_idx]
            misalignments[f"{f},{opp},+"] = (faces[f][i][j] != centers[f])

    return misalignments

def generate_global_constraints(n):
    D1 = math.ceil(n/2) - 1 # Either center or left of center
    D2 = math.floor(n/2) # Either center or right of center
    score_sum = 0
    constraints = []

    # Handle center edges
    if n % 2 == 1:
        thetas = []

        # Rotations on a given cubie are even
        for f, opp in [e for c in rot_edge_cycles['u'] for e in c]:
            thetas.append(Bool(f"t{f}{opp}"))
            paired_adj = [i for i in range(6) if i%3 != f%3 and i%3 != opp%3]
            rots = [Bool(f"t{f}{opp}")]
            for adj in paired_adj:
                # corners and edges use different ordering rules, and edge pairs are id'd by corner
                if (f, opp, adj) in R: rots.append(Bool(f"m{f}{opp}{adj}"))
                else: rots.append(Bool(f"m{f}{adj}{opp}"))
                if (opp, f, adj) in R: rots.append(Bool(f"m{opp}{f}{adj}"))
                else: rots.append(Bool(f"m{opp}{adj}{f}")) 
            orl = []
            for u in [0, 2, 4]:
                orl.append(PbEq([(r, 1) for r in rots], u))
            constraints.append(Or(*orl))
            
        # Number of true theta even
        orl = []
        for u in range(0, len(thetas)+1, 2):
            orl.append(PbEq([(t, 1) for t in thetas], u))
        constraints.append(Or(*orl))

        # Scorer
        for i, j, k in R:
            score_sum += If(Bool(f"m{i}{j}{k}"), 1, 0)
            score_sum += If(Bool(f"m{i}{k}{j}"), 1, 0)
        
    # Handle paired edges
    if n > 3:
        (D1, D2) # make sure these don't get flagged as unused by ides
        raise RuntimeError("n > 3 not yet implemented")

    constraints.append(Int("score") == score_sum)
    return constraints

def generate_local_constraints(faces, centers=None):
    if centers == None: centers = infer_centers(faces)
    constraints = []
    for d in range(math.ceil((len(faces[0])-2)/2)):
        misaligned = get_edge_misalignments(faces)
        for key in misaligned:
            loc = key.split(',')
            assert len(loc) in (2, 4), f"Unexpected key split {loc}"
            if len(loc) == 4:
                raise RuntimeError("n > 3 not yet implemented")
            if misaligned[key]:
                constraints.append(Bool(f"t{loc[0]}{loc[1]}"))
            else:
                constraints.append(Not(Bool(f"t{loc[0]}{loc[1]}")))
    return constraints

# TODO: not scaffolded for larger cubes
def extract_targets(model):
    targets = []
    for (i, j, k) in R:
        if is_true(model[Bool(f"m{i}{j}{k}")]): 
            lhs = (min(i, j), max(i, j))
            rhs = (min(i, k), max(i, k))
            targets.append((lhs, rhs, i)) # Including the shared face skips an inference step later
    return targets

# TODO: not scaffolded for larger cubes
def solve_rotations(targets, n, fine=False):
    steps = []
    seq = ""
    for (lhs, rhs, i) in targets:
        assert i in lhs and i in rhs, f"{lhs} and {rhs} do not share {i}"
        conj = ""; aconj = ""
        D = math.floor(n/2)

        # Make top face upright
        match i:
            case 0:
                lhs, rhs = rot_edges((lhs, rhs), "f")
                conj = conj + "fa"
                aconj = "fa'" + aconj
            case 1:
                lhs, rhs = rot_edges((lhs, rhs), "r")
                conj = conj + "ra"
                aconj = "ra'" + aconj
            case 2:
                lhs, rhs = rot_edges(rot_edges((lhs, rhs), "r"), "r")
                conj = conj + "rara"
                aconj = "ra'ra'" + aconj
            case 3:
                lhs, rhs = rot_edges((lhs, rhs), "b")
                conj = conj + "ba"
                aconj = "ba'" + aconj
            case 4:
                lhs, rhs = rot_edges((lhs, rhs), "l")
                conj = conj + "la"
                aconj = "la'" + aconj
            case 5:
                pass

        # Move targets onto (0, 5) and (1, 5)
        i = 0
        while set(((0, 5), (1, 5))) != set((lhs, rhs)):
            lhs, rhs = rot_edges((lhs, rhs), "u")
            conj = conj + "ua"
            aconj = "ua'" + aconj
            if i >= 4:
                raise ValueError(f"Edge rotation targets {lhs} and {rhs} are not diagonally adjacent")

        # Assemble complete step
        step = conj + f"fu{D}rru{D}u{D}r'u'u'ru{D}u{D}r'r'u{D}'ru'u'r'f'" + aconj
        steps.append(step)
        seq += step
        
    if fine: return steps
    return seq