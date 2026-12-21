import sys, io, contextlib, random
sys.path.insert(0, 'guides/bandaged-5x5')
with contextlib.redirect_stdout(io.StringIO()):
    import model as M
S0 = M.run(M.HOLD5B)
UF_R, UF_L, UR_F, UL_F, UB_R, UB_L = (1,2,2), (-1,2,2), (2,2,1), (-2,2,1), (1,2,-2), (-1,2,-2)
TOP = [p for p in M.POSITIONS if M.kind(p) == "wing" and p[1] == 2]
A_R = ("F R' F' r' F R F' r", UR_F, UF_R)    # right edge's front half -> front edge's right half
A_L = ("F' L F l F' L' F l'", UL_F, UF_L)    # mirror
def piece(st, p): return st[M.PIECE_ST[p][0]]            # a sticker id names the piece
def ref(st):
    for u in ("", "U", "U2", "U'"):
        r = M.run(u, S0) if u else S0
        if piece(r, (0,2,2)) == piece(st, (0,2,2)): return r
def solved_top(st):
    r = ref(st); return all(st[i] == r[i] for p in TOP for i in M.PIECE_ST[p])
def step(st, rng):
    for u in ("", "U", "U2", "U'"):
        s = M.run(u, st) if u else st
        r = ref(s)
        for seq, src, tgt in (A_R, A_L):
            if s[M.PIECE_ST[src][0]] == r[M.PIECE_ST[tgt][0]] and any(s[i] != r[i] for i in M.PIECE_ST[tgt]):
                return M.run(seq, s, M.BARS, check=True), "case"
    # no case: kick, with a wrong front-right half
    for u in ("", "U", "U2", "U'"):
        s = M.run(u, st) if u else st
        r = ref(s)
        if any(s[i] != r[i] for i in M.PIECE_ST[UF_R]):
            return M.run(A_R[0], s, M.BARS, check=True), "kick"
    for u in ("", "U", "U2", "U'"):
        s = M.run(u, st) if u else st
        r = ref(s)
        if any(s[i] != r[i] for i in M.PIECE_ST[UF_L]):
            return M.run(A_L[0], s, M.BARS, check=True), "kick"
    return None, "stuck"
rng = random.Random(1)
allc = [A_R[0], A_L[0]]
stats = []
for t in range(40):
    st = S0
    for _ in range(25):
        u = rng.choice(["", "U", "U2", "U'"]); m = rng.choice(allc); m = M.invert(m) if rng.random() < .5 else m
        st = M.run(f"{u} {m}".strip(), st, M.BARS, check=True)
    n = kicks = 0
    while not solved_top(st) and n < 60:
        st, how = step(st, rng); n += 1; kicks += how == "kick"
        if st is None: print("stuck"); break
    stats.append((n, kicks, st is not None and solved_top(st)))
print(stats)
