from lib.perm_edges.position import *
from lib.util.converters import print_faces
from lib.util.generators import *

USE_CHECKERBOARD = True

faces, centers = (None, None)
if USE_CHECKERBOARD:
    faces = gen_checkerboard_NxN(3)
    centers = [3, 4, 5, 0, 1, 2]
else:
    faces = gen_solved_NxN(3)
    centers = [0, 1, 2, 3, 4, 5]

# Ensure that cycles are being generated correctly
rot_outer_seq(faces, "ruldlu'")
print_faces(faces)
cec = find_center_edge_cycles(faces, centers)

ncm = neighbors_coord_map(1, 1)
for c in cec:
    ct = []
    for i, j in c:
        xi, yi = ncm[neighbors[i].index(j)]
        xj, yj = ncm[neighbors[j].index(i)]
        ct.append((i, xi, yi, j, xj, yj))
    print(ct)
    temp1 = faces[ct[-1][0]][ct[-1][1]][ct[-1][2]]
    temp2 = faces[ct[-1][3]][ct[-1][4]][ct[-1][5]]
    for n in range(len(ct)-1, 0, -1):
        faces[ct[n][0]][ct[n][1]][ct[n][2]] = faces[ct[n-1][0]][ct[n-1][1]][ct[n-1][2]]
        faces[ct[n][3]][ct[n][4]][ct[n][5]] = faces[ct[n-1][3]][ct[n-1][4]][ct[n-1][5]]
    faces[ct[0][0]][ct[0][1]][ct[0][2]] = temp1
    faces[ct[0][3]][ct[0][4]][ct[0][5]] = temp2
print_faces(faces)

# Ensure that all edges end up aligned with the correct centers.
# Bad orientation OK; this cycle application isn't consistent with commuter behavior anyway.