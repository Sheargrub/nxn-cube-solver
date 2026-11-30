from lib.rotate.util import *

def rot_2x2_cw(faces, target):
    match target.lower():
        case "u" | "up" | "top":
            rot_cw(faces[5])
            temp = faces[0][0]
            faces[0][0] = faces[1][0]
            faces[1][0] = faces[3][0]
            faces[3][0] = faces[4][0]
            faces[4][0] = temp
            return "u"
        case "d" | "down" | "bottom":
            rot_cw(faces[2])
            temp = faces[0][1]
            faces[0][1] = faces[4][1]
            faces[4][1] = faces[3][1]
            faces[3][1] = faces[1][1]
            faces[1][1] = temp
            return "d"
        case "l" | "left":
            rot_cw(faces[0])
            fs = [1, 5, 4, 2]
            helper_rot_2x2_lr(faces, fs, 0)
            return "l"
        case "r" | "right":
            rot_cw(faces[3],)
            fs = [1, 2, 4, 5]
            helper_rot_2x2_lr(faces, fs, 1)
            return "r"
        case "f" | "front":
            rot_cw(faces[1])
            for i in range(2):
                temp = faces[0][1-i][1]
                faces[0][1-i][1] = faces[2][0][1-i]
                faces[2][0][1-i] = faces[3][i][0]
                faces[3][i][0] = faces[5][1][i]
                faces[5][1][i] = temp
            return "f"
        case "b" | "back":
            rot_cw(faces[4])
            for i in range(2):
                temp = faces[0][1-i][0]
                faces[0][1-i][0] = faces[5][0][i]
                faces[5][0][i] = faces[3][i][1]
                faces[3][i][1] = faces[2][1][1-i]
                faces[2][1][1-i] = temp
            return "b"
        case _:
            raise ValueError(f"Invalid target {target}")

def rot_2x2_ccw(faces, target):
    match target.lower():
        case "u" | "up" | "top":
            rot_ccw(faces[5])
            temp = faces[0][0]
            faces[0][0] = faces[4][0]
            faces[4][0] = faces[3][0]
            faces[3][0] = faces[1][0]
            faces[1][0] = temp
            return "u'"
        case "d" | "down" | "bottom":
            rot_ccw(faces[2])
            temp = faces[0][1]
            faces[0][1] = faces[1][1]
            faces[1][1] = faces[3][1]
            faces[3][1] = faces[4][1]
            faces[4][1] = temp
            return "d'"
        case "l" | "left":
            rot_ccw(faces[0])
            fs = [1, 2, 4, 5]
            helper_rot_2x2_lr(faces, fs, 0)
            return "l'"
        case "r" | "right":
            rot_ccw(faces[3])
            fs = [1, 5, 4, 2]
            helper_rot_2x2_lr(faces, fs, 1)
        case "f" | "front":
            rot_ccw(faces[1])
            for i in range(2):
                temp = faces[0][1-i][1]
                faces[0][1-i][1] = faces[5][1][i]
                faces[5][1][i] = faces[3][i][0]
                faces[3][i][0] = faces[2][0][1-i]
                faces[2][0][1-i] = temp
            return "f'"
        case "b" | "back":
            rot_ccw(faces[4])
            for i in range(2):
                temp = faces[0][1-i][0]
                faces[0][1-i][0] = faces[2][1][1-i]
                faces[2][1][1-i] = faces[3][i][1]
                faces[3][i][1] = faces[5][0][i]
                faces[5][0][i] = temp
            return "b'"
        case _:
            raise ValueError(f"Invalid target {target}")

def rot_2x2(faces, target, cw=True):
    if cw:
        return rot_2x2_cw(faces, target)
    else:
        return rot_2x2_ccw(faces, target)

def rot_2x2_seq(faces, seq):
    for i in range(len(seq)):
        cw = (i+1 == len(seq) or seq[i+1] != "'")
        if seq[i] != "'":
            rot_2x2(faces, seq[i], cw)
    return seq

def rot_cube_2x2(faces, target):
    a, b = "", ""
    match target.lower():
        case "u" | "up" | "d'" | "down'":    a, b = "u", "d"
        case "d" | "down" | "u'" | "up":     a, b = "d", "u"
        case "l" | "left" | "r'" | "right'": a, b = "l", "r"
        case "r" | "right" | "l'" | "left'": a, b = "r", "l"
        case "f" | "front" | "b'" | "back'": a, b = "f", "b"
        case "b" | "back" | "f'" | "front'": a, b = "b", "f"
        case _: raise ValueError(f"Invalid target {target}")
    rot_2x2_cw(faces, a)
    rot_2x2_ccw(faces, b)

def rot_cube_2x2_seq(faces, seq):
    for i in range(len(seq)):
        cw = (i+1 == len(seq) or seq[i+1] != "'")
        if seq[i] != "'":
            if cw: rot_cube_2x2(faces, seq[i])
            else: rot_cube_2x2(faces, seq[i]+"'")
    return seq