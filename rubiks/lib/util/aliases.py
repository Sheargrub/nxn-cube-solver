def corner_alias(c, k, i, j):
    w = pow(2, i) + pow(2, j) + pow(2, k)
    return f"{c}_{k}_c_{w}"

# k: surface face
# i: opposite edge face
# j: nearest corner face
def edge_paired_alias(c, k, i, j, d):
    w = pow(2, k) + pow(2, i)
    u = w + pow(2, j)
    return f"{c}_{k}_e_{w}_{u}_{d}"

def edge_mono_alias(c, k, i):
    w = pow(2, k) + pow(2, i)
    return f"{c}_{k}_e_{w}_c"

def face_center_alias(c, k):
    return f"{c}_{k}_f_c"

def face_semicenter_alias(c, k, i, d):
    w = pow(2, k) + pow(2, i)
    return f"{c}_{k}_f_{w}_{d}"

def face_semicorner_alias(c, k, i, j, a, b):
    w = pow(2, i) + pow(2, j) + pow(2, k)
    return f"{c}_{k}_f_{w}_{a}_{b}"