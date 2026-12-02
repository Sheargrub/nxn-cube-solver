from z3 import *
from lib.perm_corners.util import *
from lib.rotate import *
from lib.util.converters import print_faces, map_corners_outer

# Precondition: faces must have passed piecewise constraints
def solve_corner_positions(faces, centers, fine=False, noisy=False):
    bot_seq = ""
    top_seq = ""
    faces_outer = map_corners_outer(faces, centers)
    
    if noisy:
        print("Initial corners:")
        print_faces(faces_outer)

    # Solve 3/4 of bottom layer (note: our chosen color mapping fixes (0, 1, 2)!)
    bottom_to_retrieve = [(0, 1, 2), (1, 3, 2), (2, 3, 4)]
    
    for btr in bottom_to_retrieve:
        i = 0
        if set(btr) != get_color_set_from_corner(faces_outer, 0, 1, 2):
            if set(btr) == get_color_set_from_corner(faces_outer, 0, 2, 4):
                bot_seq += rot_outer_ccw(faces_outer, 'b')
            while set(btr) != get_color_set_from_corner(faces_outer, 1, 3, 2):
                if i == 4: bot_seq += rot_outer_seq(faces_outer, 'uurr')
                elif i == 6: raise ValueError(f"Could not find {btr} for bottom row of corners") # Should be structurally unreachable
                else: bot_seq += rot_outer_cw(faces_outer, 'r')
                i += 1
        # conjugate for next target
        bot_seq += rot_outer_ccw(faces_outer, 'd')

    # Finish bottom layer if needed
    final_bottom = (0, 2, 4)
    if set(final_bottom) != get_color_set_from_corner(faces_outer, 0, 1, 2):
        while set(final_bottom) != get_color_set_from_corner(faces_outer, 0, 4, 5):
            bot_seq += rot_outer_cw(faces_outer, 'u')
        bot_seq += rot_outer_seq(faces_outer, "ruur'")
    while set(final_bottom) != get_color_set_from_corner(faces_outer, 0, 2, 4):
        bot_seq += rot_outer_ccw(faces_outer, 'd')

    # Top layer
    SWAP_TOP_FRONT = "l'u'lfuf'l'uluu"
    top_to_retrieve = [(1, 0, 5), (3, 1, 5), (4, 3, 5)]
    top_seq = ""
    for ttr in top_to_retrieve:
        if set(ttr) == get_color_set_from_corner(faces_outer, 1, 0, 5):
            pass
        elif set(ttr) == get_color_set_from_corner(faces_outer, 0, 4, 5):
            top_seq += rot_outer_seq(faces_outer, "u'" + SWAP_TOP_FRONT + "u")
        elif set(ttr) == get_color_set_from_corner(faces_outer, 4, 3, 5):
            top_seq += rot_outer_seq(faces_outer, "r'" + SWAP_TOP_FRONT + "r")
        else: # Swap with (1, 0, 5)
            top_seq += rot_outer_seq(faces_outer, SWAP_TOP_FRONT)
        top_seq += rot_outer_cw(faces_outer, 'u')
    top_seq += rot_outer_cw(faces_outer, 'u')

    if noisy:
        print("Position-solved corners:")
        print_faces(faces_outer)

    if fine: return [bot_seq, top_seq]
    return bot_seq + top_seq