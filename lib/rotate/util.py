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