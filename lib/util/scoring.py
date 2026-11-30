from z3 import Int, Solver, CheckSatResult, Z3_L_TRUE

def optimize_score(S: Solver, score_name="score", noisy=False):
    best = -1
    S.push()
    while S.check() == CheckSatResult(Z3_L_TRUE):
        best = S.model()[Int(score_name)].as_long()
        if noisy: print(f"Best with score {best}: {str(S.model()).replace("\n", "")}")
        S.pop(); S.push()
        S.add(Int(score_name) < best)
    if best != -1:
        S.pop()
        S.add(Int(score_name) == best)
        if noisy: print(f"Hit limit at score {best}")
    elif noisy:
        print("Unsat; no viable model to optimize on")
