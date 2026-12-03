from z3 import *
from lib.util.converters import *
from lib.util.generators import *
from lib.util.orientation import *
from lib.rotate import *
from lib.perm_corners.util import *
from lib.perm_corners.rotation.cf_conj import cf_conj, cf_aconj

ZERO_MOD_THREE = set([0, 3, 6, 9, 12, 15, 18])

def generate_global_constraints():
    constraints = []
    score = 0
    for (i, j, k) in R_basis: # Domain on theta
        constraints.append(And(
            0 <= Int(f"t{i}{j}{k}"),
            2 >= Int(f"t{i}{j}{k}")
        ))
    for (a, b, c) in R: # Domain on commutators
        score = score + If((Int(f"m{a}{b}{c}") != 0), 1, 0)
        constraints.append(And(
            0 <= Int(f"m{a}{b}{c}"),
            2 >= Int(f"m{a}{b}{c}")
        ))
    constraints.append( 0 <= Int("score")) # Domain on score (max: 8 corners x 3 commutators each = 24)
    constraints.append(24 >= Int("score")) # Not strictly necessary, but protects Z3 from bad behavior in unsat cases
    constraints.append((score) == Int("score")) # Score over commutators
    for (i, j, k) in R_basis: # Domain on sums of rotations
        or_list = []
        for x in ZERO_MOD_THREE:
            or_list.append(Int(f"x{i}{j}{k}") == x)
        constraints.append(Or(*or_list))
    for (i, j, k) in R_basis: # Assign sums of rotations
        sum = Int(f"t{i}{j}{k}")
        m_list = corner_commutators(i, j, k)
        for (a, b, c) in m_list:
            sum = sum + Int(f"m{a}{b}{c}")
        constraints.append(Int(f"x{i}{j}{k}") == sum)
    return constraints

# Precondition: provided faces is position-solved over corners
def generate_local_constraints(faces, centers):
    faces_2x2 = map_corners_outer(faces, centers)
    constraints = []
    for (i, j, k) in R_basis:
        theta = Int(f"t{i}{j}{k}")
        colors = get_color_tuple_from_corner(faces_2x2, i, j, k)
        if colors == (i, j, k):
            constraints.append(theta == 0)
        elif colors == (k, i, j):
            constraints.append(theta == 1)
        elif colors == (j, k, i):
            constraints.append(theta == 2)
        else:
            raise ValueError(f"Unexpected color value {colors} at {(i, j, k)}")
    return constraints

def extract_targets(model):
    cw = []
    ccw = []
    for (i, j, k) in R:
        rot = model[Int(f"m{i}{j}{k}")].as_long()
        if rot == 1: cw.append((i, j, k))
        if rot == 2: ccw.append((i, j, k))
    return (cw, ccw)

def solve_rotations(cw, ccw, fine=False):
    steps = []
    seq = ""
    for (i, j, k) in cw:
        faces = gen_solved_NxN(2) # Mostly for reference as we rotate the cube
        aconj = ""
        seq += rot_cube_seq(faces, cf_conj(i))
        a = 0
        while set((i, j, k)) != set(get_color_tuple_from_corner(faces, 4, 3, 5)):
            assert a < 4, "cf_conj failed"; a += 1
            seq += rot_cube_seq(faces, "u")
            aconj += "u'"
        seq += "rur'uruur'uu" # Commutator: three CW corner rotations over the top face, excluding front-left
        seq += aconj + cf_aconj(i)
        if fine:
            steps.append(seq)
            seq = ""
    for (i, j, k) in ccw:
        faces = gen_solved_NxN(2) # Mostly for reference as we rotate the cube
        aconj = ""
        seq += rot_cube_seq(faces, cf_conj(i))
        a = 0
        while set((i, j, k)) != set(get_color_tuple_from_corner(faces, 0, 4, 5)):
            assert a < 4, "cf_conj failed"; a += 1
            seq += rot_cube_seq(faces, "u")
            aconj += "u'"
        seq += "l'u'lu'l'u'u'lu'u'" # Commutator: three CCW corner rotations over the top face, excluding front-right
        seq += aconj + cf_aconj(i)
        if fine:
            steps.append(seq)
            seq = ""
    if fine: return steps
    return seq