import math
from lib.util.orientation import *
from lib.rotate import *

def find_coarse_center_edge_cycles(faces, centers):
    if len(faces[0]) % 2 == 0:
        return []
    mid = math.floor(len(faces[0]) / 2)

    # Map edges to convenient format
    edge_map = {}
    edge_unvisited_set = set()
    ncm = neighbors_coord_map(mid, mid)
    for i in range(6):
        for n, j in enumerate(neighbors[i]):
            xi, yi = ncm[n]
            xj, yj = ncm[neighbors[j].index(i)]
            ci = centers[faces[i][xi][yi]]
            cj = centers[faces[j][xj][yj]]

            a, b = min(i, j), max(i, j)
            ca, cb = min(ci, cj), max(ci, cj)
            edge_map[(ca, cb)] = (a, b) # Map from destination to current pos
            edge_unvisited_set.add((a, b))
            edge_unvisited_set.add((ca, cb))
    
    cycles = []
    while len(edge_unvisited_set) > 0:
        cycles.append([])
        cycles[-1].append(edge_unvisited_set.pop())
        while edge_map[cycles[-1][-1]] != cycles[-1][0]:
            edge_unvisited_set.discard(edge_map[cycles[-1][-1]])
            cycles[-1].append(edge_map[cycles[-1][-1]])
        cycles[-1] = cycles[-1][::-1] # Reverse for canonical permutation cycle ordering

    return cycles

def find_center_edge_cycles(faces, centers):
    coarse_cycles = find_coarse_center_edge_cycles(faces, centers)
    for cc in coarse_cycles:
        assert len(cc) % 2 == 1 # n must be odd, i.e. parity must be even

    cycles = []
    for cc in coarse_cycles:
        for i in range(1, len(cc), 2):
            cycles.append((cc[0], cc[i], cc[i+1]))

    return cycles

TOP_SWAP_CW = "l2ul2'uul2ul2'"
TOP_SWAP_CCW = TOP_SWAP_CW.replace("u", "u'")

# Precondition: all edge identifiers should arrive sorted
def center_edge_three_cycle_to_seq(cycle, n):
    D = math.floor(n/2)
    conj = ""; comm = TOP_SWAP_CW; aconj = ""

    # Determine the face with the most members.
    # Note: if each face has only one member, then the top face must have a member.
    max_shared = 0
    max_face = 0
    for f in range(6):
        shared = 0
        for r in cycle:
            if f in r: shared += 1
        if shared > max_shared:
            max_shared = 2
            max_face = f

    # Move max_face upright
    match max_face:
        case 0:
            conj = conj + "fa"
            aconj = "fa'" + aconj
        case 1: 
            conj = conj + "ra"
            aconj = "ra'" + aconj
        case 2:
            conj = conj + "fafa"
            aconj = "fa'fa'" + aconj
        case 3:
            conj = conj + "ba"
            aconj = "ba'" + aconj
        case 4: # Alignment relative to the top differs from other faces!
            conj = conj + "lauu"
            aconj = "u'u'la'" + aconj

    if max_shared == 3:
        filled = [0, 0, 0, 0] # top, right, bottom, left
        pos = [-1, -1, -1]
        for (i, r) in enumerate(cycle):
            other = r[not r.index(max_face)] # boolean/int hack, gets alternate face
            pos[i] = neighbors[max_face].index(other) # determine permutation direction
            filled[pos[i]] = 1 # determine conjugate
        unfilled = filled.index(0)
        match unfilled:
            case 0: # top
                conj = conj + "uu"
                aconj = "u'u'" + aconj
            case 1: # right
                conj = conj + "u'"
                aconj = "u" + aconj
            case 2: # bottom
                pass
            case 3: # left
                conj = conj + "u"
                aconj = "u'" + aconj
        if pos[1]-pos[0] != 1 and pos[2]-pos[1] != 1: # ccw
            comm = TOP_SWAP_CCW

    elif max_shared == 2:
        # Align top
        filled = [0, 0, 0, 0] # top, right, bottom, left
        pos = [-1, -1, -1]
        for (i, r) in enumerate(cycle):
            if max_face in r:
                other = r[not r.index(max_face)] # boolean/int hack, gets alternate face
                pos[i] = neighbors[max_face].index(other) # determine permutation direction
                filled[pos[i]] = 1 # determine conjugate

        back_top_full = None
        match filled: # top, right, bottom, left
            case [1, 0, 1, 0]:
                back_top_full = False
                if pos in [[0, 2, -1], [-1, 0, 2], [2, -1, 0]]:
                    comm = TOP_SWAP_CCW
                conj = conj + "u'"
                aconj = "u" + aconj
            case [0, 1, 0, 1]:
                back_top_full = False
                if pos in [[1, 3, -1], [-1, 1, 3], [3, -1, 1]]:
                    comm = TOP_SWAP_CCW
            case [1, 1, 0, 0]:
                back_top_full = True
                if pos in [[0, -1, 1], [1, 0, -1], [-1, 1, 0]]:
                    comm = TOP_SWAP_CCW
                conj = conj + "u'"
                aconj = "u" + aconj
            case [0, 1, 1, 0]:
                back_top_full = True
                if pos in [[1, -1, 2], [2, 1, -1], [-1, 2, 1]]:
                    comm = TOP_SWAP_CCW
                conj = conj + "uu"
                aconj = "u'u'" + aconj
            case [0, 0, 1, 1]:
                back_top_full = True
                if pos in [[2, -1, 3], [3, 2, -1], [-1, 3, 2]]:
                    comm = TOP_SWAP_CCW
                conj = conj + "u"
                aconj = "u'" + aconj
            case [0, 0, 1, 1]:
                back_top_full = True
                if pos in [[3, -1, 0], [0, 3, -1], [-1, 0, 3]]:
                    comm = TOP_SWAP_CCW
                # already aligned
        
        # align stranded cubie
        stranded = cycle[pos.index[-1]]
        bottom_face = (max_face + 3) % 6
        if bottom_face in stranded:
            neighbors_inv_map = [0, 3, 2, 1] # Across 0/3 and 1/4, left and right are reversed.
            if max_face % 6 == 2: neighbor_inv_map = [2, 1, 0, 3]  # For 2/5, top and bottom are reversed.
            other = stranded[not stranded.index(bottom_face)]
            pos = neighbors_inv_map[neighbors[bottom_face].index(other)]
            match pos: # Align to back top first
                case 0:
                    pass
                case 1:
                    conj = conj + "b"
                    aconj = "b'" + aconj
                case 2:
                    conj = conj + "bb"
                    aconj = "b'b'" + aconj
                case 3:
                    conj = conj + "b'"
                    aconj = "b" + aconj
            if back_top_full:
                conj = conj + "b'rr"
                aconj = "r'r'b" + aconj
            else:
                conj = conj + f"r{D}r{D}"
                aconj = f"r{D}'r{D}'" + aconj

    elif max_shared == 1: # every face and every layer must have an edge
        # Goal: top layer left, middle layer up, bottom layer right
        while max_face not in cycle[0]:
            cycle = (cycle[2], cycle[0], cycle[1])
        middle = 1; bottom = 2
        if (max_face + 3) % 6 not in cycle[2]:
            comm = TOP_SWAP_CCW
            middle = 2; bottom = 1

        # Align layer edges to top-left, front-left, and bottom-right, respectively
        match cycle[0]:
            case (0, 5):
                pass
            case (1, 5):
                conj = conj + "u'"
                aconj = "u" + aconj
            case (3, 5):
                conj = conj + "uu"
                aconj = "u'u'" + aconj
            case (4, 5):
                conj = conj + "u"
                aconj = "u'" + aconj
        match cycle[middle]:
            case (0, 1):
                pass
            case (1, 3):
                conj = conj + f"u{D}"
                aconj = f"u{D}'" + aconj
            case (3, 4):
                conj = conj + f"u{D}u{D}"
                aconj = f"u{D}'u{D}'" + aconj
            case (0, 4):
                conj = conj + f"u{D}'"
                aconj = f"u{D}" + aconj
        match cycle[bottom]:
            case (0, 2):
                conj = conj + "bb"
                aconj = "b'b'" + conj
            case (1, 2):
                conj = conj + "b"
                aconj = "b'" + conj
            case (2, 3):
                pass
            case (2, 4):
                conj = conj + "b'"
                aconj = "b" + conj

        # Finalize positions
        conj = conj + f"rrfr{D}"
        aconj = f"f{D}'f'r'r'" + aconj

    return conj + comm + aconj