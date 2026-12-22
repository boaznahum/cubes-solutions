"""The cases of the guide's step 6 (6a, 6b, 6c), and a real scrambled cube for each, for parts 7 to 9 of the video.

    python3 step6_cubes.py 300        # tries the scrambles full:1:0 ... ; writes step6_cubes.txt

Each cube is a test scramble after steps 1 to 5 and turned over, with the parts of step 6 before the case done, held
as in the guide's picture, where the case works at once. Also "6a-out" (no edge half on top fits, but a side edge
has a wrong half), "6b-parity" (two halves left swapped) and the line "fix", its solution from u to the end of 6b.
A line of step6_cubes.txt: the case, pieces missing before it, the scramble, all the moves up to that moment.
"""
import multiprocessing
import os
import sys

if __name__ == "__main__":
    COUNT = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    sys.argv = sys.argv[:1]
import solve as V  # noqa: E402  (puts the guide on the path)
from solve import m  # noqa: E402

S0 = m.run(m.HOLD5B)
YS, US = ["", "y", "y2", "y'"], ["", "U", "U2", "U'"]


def cases():
    """{id: (where the piece is, where it goes, moves, what is in colour in the guide's picture)}"""
    out = {f"6a-{n}": (src, tgt, seq, "step5") for n, src, tgt, seq in m.STEP5B}
    name = lambda n: n.replace("'", "m")  # noqa: E731
    for n, seq, way, src, tgt in m.STEP5C:
        out[f"6b-{name(n)}"] = m.SLOT5C[src], m.SLOT5C[tgt], m.step5c_moves(seq, way), "step6a"
    for n, setup, seq, way, src, tgt in m.STEP5C_LAST:
        out[f"6b-{name(n)}"] = m.SLOT5C[src], m.SLOT5C[tgt], m.step5c_moves(seq, way, setup), "step6a"
    for n, tgt, src, seq in m.STEP5D:
        n = n.replace(" row ", "").replace(" mirror", "m")
        out[f"6c-{n}"] = m.SPOT5D[src], m.SPOT5D[tgt], seq, "step6b"
    return out


CASES = cases()
OVER = [m.run(y, S0) if y else S0 for y in YS]         # solved, turned over, in the four holds
WHERE = [m.where(s) for s in OVER]
CENTRE = [m.PIECE_ST[p][0] for p in m.POSITIONS if m.kind(p) == "centre"]


def hold(st):
    """The solved cube held as st is (from the centres): (state, {piece: its home place})."""
    k = next(k for k, s in enumerate(OVER) if all(s[i] == st[i] for i in CENTRE))
    return OVER[k], WHERE[k]


def piece_at(st, pos):
    return m.STICKERS[st[m.PIECE_ST[pos][0]]][0]


def face_colour(st, pos):
    return m.STICKERS[st[m.PIECE_ST[pos][0]]][1]


def fits(st, cid):
    """The piece at the case's start belongs at its goal, and the goal has not got it yet."""
    src, tgt, _, _ = CASES[cid]
    if cid.startswith("6c"):
        want = face_colour(hold(st)[0], tgt)
        return face_colour(st, src) == want != face_colour(st, tgt)
    return hold(st)[1][piece_at(st, src)] == tgt


def one(i):

    T = V.T
    r = V.Rec(T.make("full", 1, i))
    T.hold_by_centres(r)
    V.beginner(r, ["cross", "corners"], T.yellow_ok)
    T.step2(r)
    T.step3(r)
    T.step5a(r)
    r.turn(m.HOLD5B)
    V.beginner(r, ["solve"], lambda st: m.frame_ok(m.run(m.HOLD5B, st)), True)
    met = []

    def bad(st, places):
        home = hold(st)[0]
        return sum(any(st[k] != home[k] for k in m.PIECE_ST[p]) for p in places)
    side = [(x, 1, z) for x in (-2, 2) for z in (-2, 2)]
    ends = {"F": ("FR", "FL"), "B": ("BR", "BL")}

    def look(part, st, log):
        for y in YS:
            s1 = m.run(y, st) if y else st
            now = V.tidy(T.join(log, y))
            if part == "6a" and bad(s1, side) and not any(fits(m.run(T.join(a, b), s1), c) for a in YS for b in US
                                                          for c in ("6a-right", "6a-left")):
                if bad(s1, [(2, 1, 2)]):
                    met.append(("6a-out", bad(s1, side), i, now))
            for cid, (src, tgt, seq, _) in CASES.items():
                if cid[:2] != part or not fits(s1, cid):
                    continue
                if part == "6a":
                    n = bad(s1, side)
                elif part == "6b":
                    n = bad(s1, m.SLOT5C.values())
                    if "S" in cid:         # part 2: one move sequence from the end of 6b
                        if bad(m.run(seq, s1), m.SLOT5C.values()):
                            continue
                else:
                    n = sum(face_colour(s1, p) != face_colour(hold(s1)[0], p) for k, p in m.SPOT5D.items() if k[0] == "F")
                m.run(seq, s1, m.BARS, check=True)
                met.append((cid, n, i, now))

    def follow(part, f):
        play = r.play

        def spy(seq, *a, **k):
            look(part, r.st, r.log)
            play(seq, *a, **k)
        r.play = spy
        f(r)
        r.play = play
    follow("6a", T.step5b)
    before, r.log = r.log, ""
    st = r.st
    follow("6b", lambda q: T.step5c(q))
    toks = r.log.split()
    if "u" in toks:                        # parity: cut the solve at the u
        head = toks[:toks.index("u")]
        s1 = m.run(" ".join(head), st)
        n = bad(s1, m.SLOT5C.values())
        met = [x for x in met if x[0][:2] != "6b" or "S" not in x[0]]
        met.append(("6b-parity", n, i, V.tidy(T.join(before, " ".join(head)))))
        met.append(("fix", n, i, V.tidy(" ".join(toks[toks.index("u") + 1:]))))
    met = [(c, n, i, s if s.startswith(before[:8]) or c in ("fix", "6b-parity") else V.tidy(T.join(before, s)))
           for c, n, i, s in met]
    r.log = V.tidy(T.join(before, r.log))
    follow("6c", T.step5d)
    return met


if __name__ == "__main__":
    best = {}
    with multiprocessing.Pool() as pool:
        for met in pool.imap_unordered(one, range(COUNT), chunksize=5):
            fix = {x[2]: x for x in met if x[0] == "fix"}
            for x in met:
                if x[0] == "fix":
                    continue
                size = len(fix[x[2]][3].split()) if x[0] == "6b-parity" else 0
                key = (x[1] < 2, x[1], size, len(x[3]), x[2])
                if x[0] not in best or key < best[x[0]][0]:
                    best[x[0]] = key, x
                    if size:
                        best["fix"] = key, fix[x[2]]
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "step6_cubes.txt"), "w") as f:
        for name in [*CASES, "6a-out", "6b-parity", "fix"]:
            if name not in best:
                print(name, "not found")
                continue
            _, n, i, seq = best[name][1]
            print(name, f"{n} missing, scramble {i}")
            f.write(f"{name} {n} full:1:{i} {seq}\n")
