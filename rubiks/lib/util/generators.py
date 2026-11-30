def gen_solved_NxN(N):
    faces = []
    for f in range(6):
        faces.append([])
        for _ in range(N):
            faces[-1].append([f]*N)
    return faces

def gen_checkerboard_NxN(N, safe=None, invert=False):
    if safe == None: safe = (N % 2 == 0)
    faces = gen_solved_NxN(N)
    for f in range(6):
        if (not safe) or (f % 3 != 2):
            fc = (f + 3) % 6
            for i in range(N):
                for j in range(N):
                    if (i+j) % 2 == invert:
                        faces[f][i][j] = fc
    return faces