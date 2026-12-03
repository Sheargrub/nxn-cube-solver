# Call this from a Jupyter notebook as needed.
# Intended to catch variance in result generation
# when optimization errors aren't immediately reproducible.
from lib import *
from copy import deepcopy
from IPython.display import clear_output

def stress_test(seq_in, n=3, unsafe_skip_pw=True):
    fineness = 1
    noisy = True

    solved = gen_solved_NxN(n)
    ref = gen_solved_NxN(n)
    rotate_cube(ref, seq_in)

    for i in range(100):
        print(f"{i}/100")
        faces = deepcopy(ref)
        s = generate_solution(faces, fineness, noisy, unsafe_skip_pw)
        seq = ""
        for step in s: seq += step
        optimize_sequence(seq)
        rotate_cube(faces, seq)
        assert faces == solved, s
        clear_output(wait=True)