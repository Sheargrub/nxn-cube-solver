from lib.piecewise.uniqueness import get_constraints_uniqueness
from lib.piecewise.corners import get_constraints_corners
from lib.piecewise.edges import get_constraints_edges
from lib.piecewise.faces import get_constraints_faces


def get_piecewise_constraints(N, debug_filter_map=(1,1,1,1)):
    constraints = []
    subsets = [get_constraints_uniqueness, get_constraints_corners, get_constraints_edges, get_constraints_faces]
    for i in range(4):
        if debug_filter_map[i]:
            constraints += subsets[i](N)
    return constraints