import math
from lib.util.orientation import *
from lib.rotate import *

def find_center_edge_cycles(faces, centers):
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