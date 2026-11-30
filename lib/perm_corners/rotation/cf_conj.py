def cf_conj(i): # corner-face conjugate: ensure the correct face is upright over the corners
    match i:
        case 0: return "fb'"
        case 1: return "rl'"
        case 2: return "ffbb"
        case 3: return "bf'"
        case 4: return "lr'"
        case 5: return ""
        case _: raise ValueError(f"Invalid face {i}")

def cf_aconj(i): # corner-face anticonjugate
    match i:
        case 0: return "bf'"
        case 1: return "lr'"
        case 2: return "ffbb"
        case 3: return "fb'"
        case 4: return "rl'"
        case 5: return ""
        case _: raise ValueError(f"Invalid face {i}")