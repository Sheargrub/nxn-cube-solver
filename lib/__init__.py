from lib import solve, rotate
from lib.util import converters, generators

def generate_solution(faces, fineness=0, noisy=False, unsafe_skip_pw=False):
    return solve.generate_solution(faces, fineness, noisy, unsafe_skip_pw)

def rotate_cube(faces, seq):
    return rotate.rot_cube_seq(faces, seq)

def faces_to_string(faces):
    return converters.faces_to_string(faces)

def print_faces(faces):
    converters.print_faces(faces)

def gen_solved_NxN(n):
    return generators.gen_solved_NxN(n)

def gen_checkerboard_NxN(n):
    return generators.gen_checkerboard_NxN(n)

def optimize_sequence(seq):
    return rotate.optimize.optimize_sequence(seq)