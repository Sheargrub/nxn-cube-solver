from z3 import *
from lib.perm_corners.util import *
from lib.rotate import *
from lib.util.converters import print_faces, map_corners_outer

# Precondition: faces must have passed piecewise constraints
def solve_corner_positions(faces, centers, fine=False, noisy=False):
    bot_seq = ""
    top_seq = ""
    faces_2x2 = map_corners_outer(faces, centers)
    
    if noisy:
        print("Initial corners:")
        print_faces(faces_2x2)

    # Solve 3/4 of bottom layer
    bottom_to_retrieve = [(0, 1, 2), (1, 3, 2), (2, 3, 4)]

    if set(bottom_to_retrieve[0]) == get_color_set_from_corner(faces_2x2, 0, 1, 2):
        bot_seq += rot_cube_cw(faces_2x2, 'd')
    for btr in bottom_to_retrieve:
        if set(btr) != get_color_set_from_corner(faces_2x2, 1, 3, 2):
            if set(btr) == get_color_set_from_corner(faces_2x2, 0, 2, 4): # Move target to right face if necessary
                bot_seq += rot_cube_cw(faces_2x2, 'b')
            found = False
            for i in range(7): # Shuffle through top and right faces
                found = found or set(btr) == get_color_set_from_corner(faces_2x2, 1, 3, 2)
                if not found:
                    if i == 6: raise ValueError(f"Could not find {btr} for bottom row of corners") # Should be structurally unreachable
                    elif i == 4: bot_seq += rot_cube_seq(faces_2x2, 'uurr')
                    else: bot_seq += rot_cube_cw(faces_2x2, 'r')
        # conjugate for next target
        bot_seq += rot_cube_ccw(faces_2x2, 'd')
    done = False
    for _ in range(4): # finish reorienting
        done = done or set((0, 1, 2)) == get_color_set_from_corner(faces_2x2, 0, 1, 2)
        if not done: bot_seq += rot_cube_ccw(faces_2x2, 'd')

    if noisy:
        print("3/4 solve on bottom layer:")
        print_faces(faces_2x2)
    
    # Finish bottom layer if needed
    final_bottom = (0, 2, 4)
    if set(final_bottom) != get_color_set_from_corner(faces_2x2, *final_bottom):
        i = 0
        for i in range(5):
            if set(final_bottom) != get_color_set_from_corner(faces_2x2, 1, 5, 3):
                assert i != 4, "Could not find last bottom corner"
                bot_seq += rot_cube_ccw(faces_2x2, 'u')
        bot_seq += rot_cube_seq(faces_2x2, "l'ull")

    if noisy:
        print("Solve on bottom layer:")
        print_faces(faces_2x2)

    # Top layer
    SWAP_TOP_FRONT = "l'u'lfuf'l'uluu"
    top_to_retrieve = [(1, 0, 5), (3, 1, 5), (4, 3, 5)]
    top_seq = ""
    for ttr in top_to_retrieve:
        if set(ttr) == get_color_set_from_corner(faces_2x2, 1, 0, 5):
            pass
        elif set(ttr) == get_color_set_from_corner(faces_2x2, 0, 4, 5): # Can only be true on the first loop
            top_seq += rot_cube_seq(faces_2x2, "u'")
        elif set(ttr) == get_color_set_from_corner(faces_2x2, 4, 3, 5): # Cannot be true on the last loop
            top_seq += rot_cube_seq(faces_2x2, "r'" + SWAP_TOP_FRONT + "r")
        else: # set(ttr) == get_color_set_from_corner(faces_2x2, 1, 5, 3)
            top_seq += rot_cube_seq(faces_2x2, SWAP_TOP_FRONT)
        top_seq += rot_cube_cw(faces_2x2, 'u')
    top_seq += rot_cube_cw(faces_2x2, 'u')

    if noisy:
        print("Position-solved corners:")
        print_faces(faces_2x2)

    if fine: return [bot_seq, top_seq]
    return bot_seq + top_seq