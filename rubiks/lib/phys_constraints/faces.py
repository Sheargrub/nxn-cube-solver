from z3 import *
from lib.util.aliases import *
from lib.util.orientation import *

# Takes in a list of aliases
def get_constraints_face_pclass(pclass_cbools):
    ln = len(pclass_cbools)
    if ln != 24 and ln != 48:
        raise ValueError(len(pclass_cbools))
    return PbEq([(Bool(b), 1) for b in pclass_cbools], math.floor(ln / 6.0))

def get_constraints_faces(N):
    cnst_faces = []
    # True centers
    for i in range(6):
        for j in range(i+1, 6):
            for c in range(6):
                cnst_faces.append(Not(And(Bool(face_center_alias(c, i)), Bool(face_center_alias(c, j)))))
        for c in range(3):
            cnst_faces.append(Not(Xor(Bool(face_center_alias(c, i)), Bool(face_center_alias(c+3, (i+3)%6)))))

    if N <= 3: return cnst_faces
    D = math.floor((N - 2) / 2.0)
    pclasses = []
    
    # Semicenters
    if N % 2 == 1:
        for d in range(D):
            for c in range(6):
                pclass = []
                for k in range(6):
                    for i in range(6):
                        if i % 3 != k % 3:
                            pclass.append(face_semicenter_alias(c, k, i, d))
                pclasses.append(pclass)

    # Semicorners
    for a in range(D):
        for b in range(D):
            for c in range(6):
                pclass = []
                for (k, i, j) in R:
                    pclass.append(face_semicorner_alias(c, k, i, j, a+1, b+1))
                    if (a != b): pclass.append(face_semicorner_alias(c, k, i, j, b+1, a+1))
                pclasses.append(pclass)

    for pclass in pclasses:
        cnst_faces.append(get_constraints_face_pclass(pclass))

    return cnst_faces