from lib.util.generators import *
from lib.rotate import *

faces = gen_solved_NxN(3)
ref = gen_solved_NxN(3)
rot, d = ("f", 0)

for rot in ["f", "b", "u", "d", "l", "r"]:
    for d in range(2):
        for i in range(4): rot_cube(faces, rot, d, 0)
        assert faces == ref