import sys, io, contextlib, pickle, re
sys.path.insert(0, 'guides/bandaged-5x5')
with contextlib.redirect_stdout(io.StringIO()):
    import model as M
comm = pickle.load(open('tools/bandaged-5x5/archive/design/s5b_comm.pkl', 'rb'))
# the cube turned over with z2: yellow at the bottom, blue still in front
NAME = {"R": "L", "L": "R", "U": "D", "D": "U", "F": "F", "B": "B", "r": "l", "l": "r", "u": "d", "d": "u",
        "f": "f", "b": "b", "S": "S"}
def flip_move(m):
    t = re.match(r"([A-Za-z]w?)(['2]?)$", m); b, s = t.group(1), t.group(2)
    if b in ("M", "E"):                      # middle layers turn the other way round
        return b + {"": "'", "'": "", "2": "2"}[s]
    if b.endswith("w"): return NAME[b[0]] + "w" + s
    return NAME[b] + s
flipseq = lambda seq: " ".join(flip_move(m) for m in seq.split())
fp = lambda p: (-p[0], -p[1], p[2])
S0 = M.run("z2")
def moved(st):
    return {p for p in M.POSITIONS if any(st[i] != S0[i] for i in M.PIECE_ST[p])}
out = []
for seq, (cyc, nc) in comm.items():
    fs = flipseq(seq)
    try:
        st = M.run(fs, S0, M.BARS, check=True)
        for pre in ("U", "U2", "U'"):
            M.run(pre + " " + fs, S0, M.BARS, check=True)
    except Exception:
        continue
    mv = moved(st)
    if len(mv) != 3: continue
    fc = {fp(a): fp(b) for a, b in cyc.items()}          # home -> where it goes, in the held view
    # a 3-cycle: source -> target, where target is an upper half of a side edge (y=1)
    for a, b in fc.items():
        if b[1] == 1 and a[1] == 2:
            others = [x for x in fc if x not in (a,)]
            out.append((b, a, fs, sorted(fc.items())))
print(len(out))
front_src = [o for o in out if o[1][2] == 2 and o[0] in ((2, 1, 2), (-2, 1, 2))]
for t, s, fs, c in sorted(front_src, key=lambda o: (o[0], o[1], o[2])):
    print("target", t, "from", s, ":", fs, " cycle", c)

print("\n--- which ones take a piece whose FRONT sticker matches the front centre (3x3-beginner style) ---")
FRONT_C = S0[M.SIDX[((0, 0, 2), (0, 0, 1))]]
def colour(st, pos, n):
    return M.STICKERS[st[M.SIDX[(pos, n)]]][1]
fcol = colour(S0, (0, 0, 2), (0, 0, 1)); rcol = colour(S0, (2, 0, 0), (1, 0, 0)); lcol = colour(S0, (-2, 0, 0), (-1, 0, 0))
print("front", fcol, "right", rcol, "left", lcol)
for t, s, fs, c in sorted(front_src, key=lambda o: (o[0], o[1], o[2])):
    before = M.run(M.invert(fs), S0, M.BARS, check=True)
    fr = colour(before, s, (0, 0, 1)); tp = colour(before, s, (0, 1, 0))
    buf = [a for a, b in c if a not in (s, t)][0]
    print(f"target {'FR' if t[0] > 0 else 'FL'} from {'UF-right' if s[0] > 0 else 'UF-left'}: front {fr} top {tp}  buffer {buf}  {fs}")
