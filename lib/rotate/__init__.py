from lib.rotate.util import *

def rot_cube_cw(faces, target, d):
    assert d >= 0, f"Got negative d={d}"
    assert d <= len(faces[0])/2, f"Got d={d}, which is too large for size{len[faces[0]]}"
    n = len(faces[0])
    match target.lower():
        case "u" | "up" | "top":
            if d == 0: rot_cw(faces[5])
            temp = faces[0][d]
            faces[0][d] = faces[1][d]
            faces[1][d] = faces[3][d]
            faces[3][d] = faces[4][d]
            faces[4][d] = temp
            return "u"
        case "d" | "down" | "bottom":
            if d == 0: rot_cw(faces[2])
            temp = faces[0][-1-d]
            faces[0][-1-d] = faces[4][-1-d]
            faces[4][-1-d] = faces[3][-1-d]
            faces[3][-1-d] = faces[1][-1-d]
            faces[1][-1-d] = temp
            return "d"
        case "l" | "left":
            if d == 0: rot_cw(faces[0])
            for i in range(n):
                temp = faces[1][i][d]
                faces[1][i][d] = faces[5][i][d]
                faces[5][i][d] = faces[4][-1-i][-1-d]
                faces[4][-1-i][-1-d] = faces[2][i][d]
                faces[2][i][d] = temp
            return "l"
        case "r" | "right":
            if d == 0: rot_cw(faces[3])
            for i in range(n):
                temp = faces[1][i][-1-d]
                faces[1][i][-1-d] = faces[2][i][-1-d]
                faces[2][i][-1-d] = faces[4][-1-i][d]
                faces[4][-1-i][d] = faces[5][i][-1-d]
                faces[5][i][-1-d] = temp
            return "r"
        case "f" | "front":
            if d == 0: rot_cw(faces[1])
            for i in range(n):
                temp = faces[0][-1-i][-1-d]
                faces[0][-1-i][-1-d] = faces[2][d][-1-i]
                faces[2][d][-1-i] = faces[3][i][d]
                faces[3][i][d] = faces[5][-1-d][i]
                faces[5][-1-d][i] = temp
            return "f"
        case "b" | "back":
            if d == 0: rot_cw(faces[4])
            for i in range(n):
                temp = faces[0][-1-i][d]
                faces[0][-1-i][d] = faces[5][d][i]
                faces[5][d][i] = faces[3][i][-1-d]
                faces[3][i][-1-d] = faces[2][-1-d][-1-i]
                faces[2][-1-d][-1-i] = temp
            return "b"
        case _:
            raise ValueError(f"Invalid target {target}")

def rot_cube_ccw(faces, target, d):
    assert d >= 0, f"Got negative d={d}"
    assert d <= len(faces[0])/2, f"Got d={d}, which is too large for size{len[faces[0]]}"
    n = len(faces[0])
    match target.lower():
        case "u" | "up" | "top":
            if d == 0: rot_ccw(faces[5])
            temp = faces[0][d]
            faces[0][d] = faces[4][d]
            faces[4][d] = faces[3][d]
            faces[3][d] = faces[1][d]
            faces[1][d] = temp
            return "u'"
        case "d" | "down" | "bottom":
            if d == 0: rot_ccw(faces[2])
            temp = faces[0][-1-d]
            faces[0][-1-d] = faces[1][-1-d]
            faces[1][-1-d] = faces[3][-1-d]
            faces[3][-1-d] = faces[4][-1-d]
            faces[4][-1-d] = temp
            return "d'"
        case "l" | "left":
            if d == 0: rot_ccw(faces[0])
            for i in range(n):
                temp = faces[1][i][d]
                faces[1][i][d] = faces[2][i][d]
                faces[2][i][d] = faces[4][-1-i][-1-d]
                faces[4][-1-i][-1-d] = faces[5][i][d]
                faces[5][i][d] = temp
            return "l'"
        case "r" | "right":
            if d == 0: rot_ccw(faces[3])
            for i in range(n):
                temp = faces[1][i][-1-d]
                faces[1][i][-1-d] = faces[5][i][-1-d]
                faces[5][i][-1-d] = faces[4][-1-i][d]
                faces[4][-1-i][d] = faces[2][i][-1-d]
                faces[2][i][-1-d] = temp
            return "r'"
        case "f" | "front":
            if d == 0: rot_ccw(faces[1])
            for i in range(n):
                temp = faces[0][-1-i][-1-d]
                faces[0][-1-i][-1-d] = faces[5][-1-d][i]
                faces[5][-1-d][i] = faces[3][i][d]
                faces[3][i][d] = faces[2][d][-1-i]
                faces[2][d][-1-i] = temp
            return "f'"
        case "b" | "back":
            if d == 0: rot_ccw(faces[4])
            for i in range(n):
                temp = faces[0][-1-i][d]
                faces[0][-1-i][d] = faces[2][-1-d][-1-i]
                faces[2][-1-d][-1-i] = faces[3][i][-1-d]
                faces[3][i][-1-d] = faces[5][d][i]
                faces[5][d][i] = temp
            return "b'"
        case _:
            raise ValueError(f"Invalid target {target}")

def rot_cube(faces, target, d, cw=True):
    if cw:
        return rot_cube_cw(faces, target, d)
    else:
        return rot_cube_ccw(faces, target, d)

def rot_cube_all(faces, target, cw=True):
    if not cw: target = target + "'"
    a, b = "", ""
    Da = math.ceil(len(faces[0])/2)
    Db = math.floor(len(faces[0])/2)
    match target.lower():
        case "u" | "up" | "d'" | "down'":    a, b = "u", "d"
        case "d" | "down" | "u'" | "up":     a, b = "d", "u"
        case "l" | "left" | "r'" | "right'": a, b = "l", "r"
        case "r" | "right" | "l'" | "left'": a, b = "r", "l"
        case "f" | "front" | "b'" | "back'": a, b = "f", "b"
        case "b" | "back" | "f'" | "front'": a, b = "b", "f"
        case _: raise ValueError(f"Invalid target {target}")

    seq = ""
    for d in range(Da):
        rot_cube_cw(faces, a, d)
        seq += f"{a}{Da}"
    for d in range(Db):
        rot_cube_ccw(faces, b, d)
        seq += f"{b}{Db}'"
    return seq

def rot_cube_seq(faces, seq):
    # use sliding window
    i = 0; j = 1
    while i < len(seq):
        if j == len(seq) or (seq[j] != "'" and seq[j] != 'a' and not seq[j].isdigit()):
            assert seq[i] in ["u", "d", "l", "r", "f", "b"], f"Got unexpected rotation directive: {seq[i]}"
            assert "'" not in seq[i:j-1], f"Got non-trailing inverse sign in: {seq[i:j]}"
            d = 0; cw = 0; a = False
            cw = (len(seq[i:j]) == 1 or seq[j-1] != "'")
            if cw:
                assert len(seq[i:j]) == 1 or seq[i+1:j].isdigit() or seq[i+1:j] == "a"
                if len(seq[i:j]) > 1: 
                    if seq[i+1:j] == "a": a = True
                    else: d = int(seq[i+1:j])
            else:
                assert len(seq[i:j]) == 2 or seq[i+1:j-1].isdigit() or seq[i+1:j-1] == "a"
                if len(seq[i:j]) > 2:
                    if seq[i+1:j-1] == "a": a = True
                    else: d = int(seq[i+1:j-1])
            if a: rot_cube_all(faces, seq[i], cw)
            else: rot_cube(faces, seq[i], d, cw)
            i = j
        j += 1
    return seq

# The outer (formerly 2x2) series are legacy interfaces.
# They will work fine on larger cubes,
# but should really only be used for corner solutions.
def rot_outer_cw(faces, target):
    return rot_cube_cw(faces, target, 0)

def rot_outer_ccw(faces, target):
    return rot_cube_ccw(faces, target, 0)

def rot_outer(faces, target, cw=True):
    if cw:
        return rot_outer_cw(faces, target)
    else:
        return rot_outer_ccw(faces, target)

def rot_outer_seq(faces, seq):
    for i in range(len(seq)):
        cw = (i+1 == len(seq) or seq[i+1] != "'")
        if seq[i] != "'":
            rot_outer(faces, seq[i], cw)
    return seq

def rot_outer_all(faces, target):
    a, b = "", ""
    match target.lower():
        case "u" | "up" | "d'" | "down'":    a, b = "u", "d"
        case "d" | "down" | "u'" | "up":     a, b = "d", "u"
        case "l" | "left" | "r'" | "right'": a, b = "l", "r"
        case "r" | "right" | "l'" | "left'": a, b = "r", "l"
        case "f" | "front" | "b'" | "back'": a, b = "f", "b"
        case "b" | "back" | "f'" | "front'": a, b = "b", "f"
        case _: raise ValueError(f"Invalid target {target}")
    rot_outer_cw(faces, a)
    rot_outer_ccw(faces, b)

def rot_outer_all_seq(faces, seq):
    for i in range(len(seq)):
        cw = (i+1 == len(seq) or seq[i+1] != "'")
        if seq[i] != "'":
            if cw: rot_outer_all(faces, seq[i])
            else: rot_outer_all(faces, seq[i]+"'")
    return seq