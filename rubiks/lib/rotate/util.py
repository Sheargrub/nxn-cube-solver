import math

def ushift(arrs, j):
    temp = arrs[0][j]
    for i in range(len(arrs)-1):
        arrs[i][j] = arrs[i+1][j]
    arrs[-1][j] = temp
    return temp

def dshift(arrs, j):
    temp = arrs[-1][j]
    for i in reversed(range(len(arrs)-1)):
        arrs[i+1][j] = arrs[i][j]
    arrs[0][j] = temp
    return temp

def rot_cw(arr):
    ln_inf = math.floor(len(arr)/2)
    ln_sup = math.ceil(len(arr)/2)
    for i in range(ln_inf):
        for j in range(ln_sup):
            temp = arr[i][j]
            arr[i][j] = arr[-1-j][i]
            arr[-1-j][i] = arr[-1-i][-1-j]
            arr[-1-i][-1-j] = arr[j][-1-i]
            arr[j][-1-i] = temp

def rot_ccw(arr):
    ln_inf = math.floor(len(arr)/2)
    ln_sup = math.ceil(len(arr)/2)
    for i in range(ln_inf):
        for j in range(ln_sup):
            temp = arr[i][j]
            arr[i][j] = arr[j][-1-i]
            arr[j][-1-i] = arr[-1-i][-1-j]
            arr[-1-i][-1-j] = arr[-1-j][i]
            arr[-1-j][i] = temp

def helper_rot_2x2_lr(faces, fs, side):
    fs.append(len(faces))
    faces.append([[faces[fs[0]][i][j] for j in range(2)] for i in range(2)])
    _0 = lambda x : x == 4
    _1 = lambda x : x != 4
    _s = _0
    if side: _s = _1
    for (a, b) in zip(fs, fs[1:]):
        faces[a][_0(a)][_s(a)] = faces[b][_0(b)][_s(b)]
        faces[a][_1(a)][_s(a)] = faces[b][_1(b)][_s(b)]
    faces.pop()
    fs.pop()
