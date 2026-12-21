import sys, io, contextlib, pickle, random
sys.path.insert(0, 'guides/bandaged-5x5')
with contextlib.redirect_stdout(io.StringIO()):
    import model as M
# 5a cases: (kind, source position, top target position, moves). Hold: yellow on top.
CASES = [
    ("x", (1, -1, 2), (1, 2, 1), "D' r D f' D' r' D f"),      # row 4 of the front, right
    ("x", (-1, -1, 2), (-1, 2, 1), "D l' D' f D l D' f'"),    # row 4 of the front, left
    ("x", (-1, -2, 1), (1, 2, 1), "f2 Dw' r Dw f2 Dw' r' Dw"),  # white, nearest the front-left corner
    ("t", (0, -1, 2), (0, 2, 1), "D M' D' f D M D' f'"),       # row 4 of the front, middle
    ("t", (1, 0, 2), (0, 2, 1), "Dw M2 Dw' r' Dw M2 Dw' r"),   # row 3 of the front, right
    ("t", (-1, 0, 2), (0, 2, 1), "Dw' M2 Dw l Dw' M2 Dw l'"),  # row 3 of the front, left
    ("t", (0, -2, 1), (0, 2, 1), "D2 Lw2 f2 Lw2 D2 Lw2 f2 Lw2"),  # white, nearest the front
]
FRAME_BARS = M.BARS
# 1) each is a pure 3-cycle, never blocked, from solved and with the top two layers turned
for k, src, tgt, seq in CASES:
    for pre in ["", "Uw", "Uw2", "Uw'"]:
        st0 = M.run(pre) if pre else M.SOLVED
        st = M.run(seq, st0, M.BARS, check=True)
        diff = {p for p in M.POSITIONS if any(st[i] != st0[i] for i in M.PIECE_ST[p])}
        assert len(diff) == 3 and all(M.kind(p) == k for p in diff), (seq, pre, diff)
    st = M.run(seq)
    loc = M.where(st)
    assert loc[src] == tgt, (seq, loc[src])
print("ok  each 5a sequence: a 3-cycle of", "centres, never blocked, the top two layers turned or not")
pk = pickle.load(open('tools/bandaged-5x5/archive/design/s5comm2.pkl', 'rb'))
mix_pool = list(pk)
def colour_at(st, pos):
    # the home position of the piece now at pos -> its face
    i = M.SIDX[(pos, tuple(1 if pos[a] == 2 and a == ax else -1 if pos[a] == -2 and a == ax else 0 for a in range(3) for ax in [ [b for b in range(3) if abs(pos[b]) == 2][0] ] ))]
    return M.STICKERS[st[i]][0]
def home_face_y(st, pos):
    """True if the piece now at pos has its home on the top face."""
    loc_inv = {v: k for k, v in M.where(st).items()}
    return loc_inv[pos][1] == 2
UXS = [(x, 2, z) for x in (-1, 1) for z in (-1, 1)]
UTS = [(0, 2, 1), (0, 2, -1), (1, 2, 0), (-1, 2, 0)]
def yellow_done(st):
    return all(home_face_y(st, p) for p in UXS + UTS)
rng = random.Random(5)
YS = ["", "y", "y2", "y'"]
UWS = ["", "Uw", "Uw2", "Uw'"]
moves_total = []
for trial in range(60):
    st = M.SOLVED
    for _ in range(40):
        st = M.run(rng.choice(mix_pool), st)
    for _ in range(rng.randrange(4)):
        st = M.run("d", st)
    n = 0
    while not yellow_done(st):
        done = False
        for y in YS:
            sy = M.run(y, st) if y else st
            for k, src, tgt, seq in CASES:
                if not home_face_y(sy, src):
                    continue
                for uw in UWS:
                    su = M.run(uw, sy) if uw else sy
                    if home_face_y(su, tgt):
                        continue
                    st = M.run(seq, su, M.BARS, check=True)
                    st = M.run(M.invert(y), st) if y else st
                    n += 1; done = True
                    break
                if done: break
            if done: break
        assert done, "stuck"
        assert n < 40
    # final: one Uw turn lines the sides up again
    for uw in UWS:
        su = M.run(uw, st) if uw else st
        loc = M.where(su)
        if all(loc[p] == p and loc[q] == q for p, q in M.BARS) and all(loc[p] == p for p in M.POSITIONS if M.kind(p) in ("corner", "midge")):
            st = su; break
    else:
        raise AssertionError("frame not lined up")
    assert yellow_done(st)
    moves_total.append(n)
print(f"ok  5a solves the yellow centres of 60 mixes: {min(moves_total)}-{max(moves_total)} cases each, then one Uw turn; tiles and 3x3 home")
