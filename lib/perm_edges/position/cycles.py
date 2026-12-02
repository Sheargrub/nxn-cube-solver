def evenize_cycles(cycles):
    c_even = []
    c_odd = []
    for c in cycles:
        if len(c) % 2 == 1: # even cycle parity = odd magnitude
            c_even.append(c)
        else: c_odd.append(c)
    assert (len(c_odd) % 2 == 0) # if we can pair off all odd-length cycles, we can convert them into even cycles

    c_odd = [(c_odd[a], c_odd[a+1]) for a in range(0, len(c_odd), 2)]
    for c1, c2 in c_odd:
        # For longer cycles, split into an even component and a two-cycle component
        if len(c1) > 2:
            lhs = c1[0:-1]; rhs = (c1[0], c1[-1])
            c_even.append(lhs)
            c1 = rhs
        if len(c2) > 2:
            lhs = c2[0:-1]; rhs = (c2[0], c2[-1])
            c_even.append(lhs)
            c2 = rhs
            
        # Convert two two-cycles into two three-cycles
        c_even.append((c2[0], c2[1], c1[1]))
        c_even.append((c1[0], c1[1], c2[0]))
    
    return c_even

# Identity over a composition of cycles.
def cycle_compos_id(cycles):
    id = {}; i = 0
    for e in [x for c in cycles for x in c]:
        if str(e) not in id.keys():
            id[str(e)] = i
            i += 1
    for c in cycles:
        temp = id[str(c[-1])]
        for i in range(len(c)-1, 0, -1):
            id[str(c[i])] = id[str(c[i-1])]
        id[str(c[0])] = temp
    return id

# Equality between two permutations represented as compositions of cycles.
def cycle_compos_eq(lhs, rhs):
    return cycle_compos_id(lhs) == cycle_compos_id(rhs)