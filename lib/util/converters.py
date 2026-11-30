from z3 import *
from lib.util.aliases import *
from lib.util.orientation import *

def state_matr_to_constraints(faces):
    N = len(faces[0])
    D = math.floor((N - 2) / 2.0)
    constraints = []

    # corners
    for r, (k, i, j) in enumerate(R):
        (x, y) = R_tl[r][0]
        c = faces[k][x][y]
        alias = corner_alias(c, k, i, j)
        constraints.append(Bool(alias))

    # centers
    if N % 2 == 1:
        mid = math.floor(N / 2.0)
        for k in range(6): # true center
            c = faces[k][mid][mid]
            alias = face_center_alias(c, k)
            constraints.append(Bool(alias))
        for (k, i, _) in R: # edge center, then face semicenters as appropriate
            x = mid
            x_dfac = 0 # dfactor
            y = mid
            y_dfac = 0 # dfactor
            if neighbors[k][0] == i or neighbors[k][0] == j: # top
                x = 0
                x_dfac = 1
            elif neighbors[k][1] == i or neighbors[k][1] == j: # right
                y = -1
                y_dfac = -1
            elif neighbors[k][2] == i or neighbors[k][2] == j: # bottom
                x = -1
                x_dfac = -1
            elif neighbors[k][3] == i or neighbors[k][3] == j: # left
                y = 0
                y_dfac = 1
            c = faces[k][x][y]
            alias = edge_mono_alias(c, k, i)
            constraints.append(Bool(alias))
            if N > 3: # face semicenters
                x_off = 0
                y_off = 0
                for d in range(D):
                    x_off += x_dfac
                    y_off += y_dfac
                    c = faces[k][x+x_off][y+y_off]
                    alias = face_semicenter_alias(c, k, i, d+1)
                    constraints.append(Bool(alias))

    # other corner-aligned cubies
    if N > 3:
        for r, (k, i, j) in enumerate(R):
            x, y = R_tl[r][0]
            x_dfac, y_dfac = (0, 0)
            match (x, y):
                case (0, 0): x_dfac = 1
                case (-1, 0): y_dfac = 1
                case (-1, -1): x_dfac = -1
                case (0, -1): y_dfac = -1
                case _: raise ValueError("Illegal R_tl value")
            for a in range(D+1):
                for b in range(D+1):
                    x_off = a*x_dfac - b*y_dfac
                    y_off = b*x_dfac + a*y_dfac
                    c = faces[k][x+x_off][y+y_off]
                    alias = ""
                    if a != 0 and b != 0: # face semicorners
                        alias = face_semicorner_alias(c, k, i, j, a, b)
                    elif a != 0: # major axis aligned paired edges
                        alias = edge_paired_alias(c, k, i, j, a)
                    elif b != 0: # minor axis aligned paired edges
                        alias = edge_paired_alias(c, k, j, i, b)
                    if alias != "":
                        constraints.append(Bool(alias))

    return constraints

# ----------------------------------------------------

def faces_to_string(faces):
    N = len(faces[0])
    space = " " * (3 + 3*(N-1))
    out = ""
    for i in range(N):
        out += f"{space}{faces[5][i]}{space}{faces[5][N-i-1][::-1]}\n"
    for i in range(N):
        for k in [0, 1, 3, 4, 0]:
            out += str(faces[k][i])
        out += "\n"
    for i in range(N):
        out += f"{space}{faces[2][i]}{space}{faces[2][N-i-1][::-1]}\n"
    return out

def print_faces(faces):
    print(faces_to_string(faces))

# ----------------------------------------------------

def get_centers_from_model(m):
    centers = []
    for k in range(6):
        for c in range(6):
            if is_true(m[Bool(face_center_alias(c, k))]):
                centers.append(c)
    return centers

# map corners onto faces_2x2 with convenient color bindings
def map_corners_2x2(faces, centers):
    faces_2x2 = [[[0, 0], [0, 0]].copy() for _ in range(6)]
    for k in range(6):
        for i in [0, -1]:
            for j in [0, -1]:
                faces_2x2[k][i][j] = centers[faces[k][i][j]]
    return faces_2x2