from z3 import *
from lib.perm_corners.util import *
from lib.rotate import *
from lib.util.converters import print_faces, map_corners_2x2

# Precondition: faces must have passed physical constraints
def solve_corner_positions(faces, centers, noisy=False):
    bot_seq = ""
    top_seq = ""
    faces_2x2 = map_corners_2x2(faces, centers)
    
    if noisy:
        print("Initial corners:")
        print_faces(faces_2x2)

    # Solve 3/4 of bottom layer (note: our chosen color mapping fixes (0, 1, 2)!)
    bottom_to_retrieve = [(0, 1, 2), (1, 3, 2), (2, 3, 4)]
    
    for btr in bottom_to_retrieve:
        i = 0
        if set(btr) != get_color_set_from_corner(faces_2x2, 0, 1, 2):
            if set(btr) == get_color_set_from_corner(faces_2x2, 0, 2, 4):
                bot_seq += rot_2x2_ccw(faces_2x2, 'b')
            while set(btr) != get_color_set_from_corner(faces_2x2, 1, 3, 2):
                if i == 4: bot_seq += rot_2x2_seq(faces_2x2, 'uurr')
                elif i == 6: raise ValueError(f"Could not find {btr} for bottom row of corners") # Should be structurally unreachable
                else: bot_seq += rot_2x2_cw(faces_2x2, 'r')
                i += 1
        # conjugate for next target
        bot_seq += rot_2x2_ccw(faces_2x2, 'd')

    # Finish bottom layer if needed
    final_bottom = (0, 2, 4)
    if set(final_bottom) != get_color_set_from_corner(faces_2x2, 1, 3, 2):
        while set(final_bottom) != get_color_set_from_corner(faces_2x2, 0, 4, 5):
            bot_seq += rot_2x2_cw(faces_2x2, 'u')
        bot_seq += rot_2x2_seq(faces_2x2, "r'urr")
    bot_seq += rot_2x2_seq(faces_2x2, 'dd')

    # Top layer
    SWAP_TOP_FRONT = "l'u'lfuf'l'uluu"
    top_to_retrieve = [(1, 0, 5), (3, 1, 5), (4, 3, 5)]
    top_seq = ""
    for ttr in top_to_retrieve:
        if set(ttr) == get_color_set_from_corner(faces_2x2, 1, 0, 5):
            pass
        elif set(ttr) == get_color_set_from_corner(faces_2x2, 0, 4, 5):
            top_seq += rot_2x2_seq(faces_2x2, "u'" + SWAP_TOP_FRONT + "u")
        elif set(ttr) == get_color_set_from_corner(faces_2x2, 4, 3, 5):
            top_seq += rot_2x2_seq(faces_2x2, "r'" + SWAP_TOP_FRONT + "r")
        else: # Swap with (1, 0, 5)
            top_seq += rot_2x2_seq(faces_2x2, SWAP_TOP_FRONT)
        top_seq += rot_2x2_cw(faces_2x2, 'u')
    top_seq += rot_2x2_cw(faces_2x2, 'u')

    if noisy:
        print("Position-solved corners:")
        print_faces(faces_2x2)

    return bot_seq + top_seq