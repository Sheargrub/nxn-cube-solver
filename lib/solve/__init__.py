from z3 import *
from copy import deepcopy
from lib.rotate import rot_cube_seq
from lib.rotate.optimize import optimize_sequence
from lib.util.converters import *
from lib.util.scoring import optimize_score
from lib.piecewise import get_piecewise_constraints
from lib.perm_corners.position import solve_corner_positions
from lib.perm_edges.position import solve_edge_positions
import lib.perm_corners.rotation as c_rotate
import lib.perm_edges.rotation as e_rotate

# fineness=2 -> splits high-level steps into lists of subsequences
# fineness=1 -> outputs full sequences for each high-level step
# fineness=0 -> outputs a single sequence for the whole cube
# unsafe_skip_pw=True -> Skips piecewise constraint checks, saving lots of time. 
#   L> WARNING: ONLY USE THIS ON KNOWN VALID CUBES!
#   L> Only works on cubes with odd widths.
def generate_solution(faces, fineness=0, noisy=False, unsafe_skip_pw=False):
    assert len(faces) == 6, f"Expected 6 faces, got {len(faces)}"
    assert fineness in [0, 1, 2, True, False], f"Fineness should be set to 0, 1, or 2"
    n = len(faces[0])
    assert n % 2 == 1 or not unsafe_skip_pw, f"unsafe_skip_pw=True invalid: Cannot infer centers over a cube with even n={n}"
    for f in range(6):
        assert len(faces[f]) == n, f"Inconsistent face heights: {n} on 0; {len(faces[f])} on {f}"
        for i in range(n):
            assert len(faces[f][i]) == n, f"Face {f} has height {n}, but its row {i} has length {len(faces[f][i])}"
    faces = deepcopy(faces)
    steps = []; seq = ""
    S = None; centers = None

    def update_by_fineness(new_seq, ext_steps, ext_seq):
        if fineness: ext_steps.append(new_seq)
        else: ext_seq += new_seq
        if fineness == 2: [rot_cube_seq(faces, seq) for seq in new_seq]
        else: rot_cube_seq(faces, new_seq)
        return (ext_steps, ext_seq)

    def raise_partial_error(error, ext_steps, ext_seq):
        if ext_steps == [] and ext_seq == "": raise RuntimeError(error)
        if fineness: raise RuntimeError((error, "A partial solution was able to be recovered:", ext_steps))
        raise RuntimeError((error, "A partial solution was able to be recovered:", ext_seq))

    try:
        if not unsafe_skip_pw:
            # Piecewise constraints: add constraints iteratively for informative output
            pw_steps = ["color uniqueness", "corner constraints", "edge constraints", "face constraints"]
            pw_errors = [
                "Ensure that every cubie has at most one of each color among its facelets."
                "Ensure that your corners are aligned in a way that allows for a solution."
                "Ensure that all edge permutation classes have an even proportion of cubie colorings."
                "Ensure that all face permutation classes have an even proportion of facelet colorings."
            ]
            if noisy: print("Solving piecewise constraints...")
            S = Solver()
            S.add(state_matr_to_constraints(faces))
            for i in range(4):
                print(f"> Solving for {pw_steps[i]}...")
                map = [0, 0, 0, 0]; map[i] = 1
                S.add(get_piecewise_constraints(n, map))
                if not S.check():
                    raise RuntimeError(f"Piecewise constraint violation. {pw_errors[i]}")
            centers = get_centers_from_model(S.model())
        else:
            centers = infer_centers(faces)
            if noisy:
                print("Skipping piecewise constraints.")
                print("> WARNING: This is only reasonable if your cube coloring was generated via a shuffle!")
        
        # Solve for corner positions
        if noisy: print("Solving corner positions...")
        
        corner_pos_seq = solve_corner_positions(faces, centers, fine=(fineness==2))
        (steps, seq) = update_by_fineness(corner_pos_seq, steps, seq)

        # Solve for corner rotation
        if noisy: print("Solving corner rotations...")
        S = Solver()
        S.add(c_rotate.generate_global_constraints())
        S.add(c_rotate.generate_local_constraints(faces, centers))
        optimize_score(S)
        if not S.check():
            raise RuntimeError("Corner rotation parity violation. You many need to flip one or more corners.")

        pre_seq = c_rotate.extract_targets(S.model())
        corner_rot_seq = c_rotate.solve_rotations(*pre_seq, fine=(fineness==2))
        (steps, seq) = update_by_fineness(corner_rot_seq, steps, seq)

        # Finished with the 2x2 cube
        if (n == 2):
            if fineness: return steps
            else: return optimize_sequence(seq)
        
        # Solve for edge positions
        if noisy: print("Solving edge positions...")
        edge_pos_seq = None
        try: edge_pos_seq = solve_edge_positions(faces, centers, fine=(fineness==2))
        except: raise RuntimeError("Edge position parity violation. You many need to swap two edges.")
        (steps, seq) = update_by_fineness(edge_pos_seq, steps, seq)

        # Solve for edge rotations
        if noisy: print("Solving edge rotations...")
        S = Solver()
        S.add(e_rotate.generate_global_constraints(n))
        S.add(e_rotate.generate_local_constraints(faces, centers))
        optimize_score(S)
        if not S.check():
            raise RuntimeError("Edge rotation parity violation. You many need to rotate an edge.")

        pre_seq = e_rotate.extract_targets(S.model())
        edge_rot_seq = e_rotate.solve_rotations(pre_seq, n, fine=(fineness==2))
        (steps, seq) = update_by_fineness(edge_rot_seq, steps, seq)

    except Exception as e:
        raise_partial_error(getattr(e, 'message', repr(e)), steps, seq)

    # Done!
    if noisy: print("Done!")
    if fineness: return steps
    else: return optimize_sequence(seq)