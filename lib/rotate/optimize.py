# Simple check for obvious redundant patterns
def optimize_sequence(seq):
    # Normalize full-cube rotations
    seq = seq.replace("ba'", "fa")
    seq = seq.replace("ba", "fa'")
    seq = seq.replace("da'", "ua")
    seq = seq.replace("da", "ua'")
    seq = seq.replace("la'", "ra")
    seq = seq.replace("la", "ra'")

    # Vectorize
    i, j = (0, 1)
    seq_in = []
    while i < len(seq):
        if j == len(seq) or (not seq[j].isdigit() and seq[j] != "'" and seq[j] != "a"):
            seq_in.append(seq[i:j])
            i = j
        j += 1

    # Optimize
    seq_out = []
    reopt = True # Need to rerun the optimization after each round to catch any new patterns
    while reopt:
        reopt = False
        i = 0
        while i < len(seq_in):
            adv = [i+j < len(seq_in) for j in range(4)] # Safety check shorthand
            if adv[1] and (seq_in[i] + "'" == seq_in[i+1] or seq_in[i] == seq_in[i+1] + "'"):
                i += 2 # Skip paired complements
                reopt = True
            elif adv[3] and all([seq_in[i+j] == seq_in[i+j+1] for j in range(3)]):
                i += 4 # Skip 4-cycles
                reopt = True
            elif adv[2] and all([seq_in[i+j] == seq_in[i+j+1] for j in range(2)]):
                # Simplify 3-cycles
                if seq_in[i][-1] == "'":
                    seq_out.append(seq_in[i][0:-1])
                else: seq_out.append(seq_in[i] + "'")
                i += 3
                reopt = True
            else:
                seq_out.append(seq_in[i])
                i += 1
        if reopt:
            seq_in = seq_out
            seq_out = []

    # Devectorize
    out = ""
    for step in seq_out:
        out += step
    return out    