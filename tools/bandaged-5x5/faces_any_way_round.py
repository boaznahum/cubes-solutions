"""For the step 2 app (apps/bandaged-5x5-step2/PLAN.md): if the six faces are photographed each in any of its 4 orientations, is
there only one way to put the cube together? A face is known by its centre's colour. All 4096 ways are tried on real cubes
(random scramble, step 1 done); a way is possible when every corner, edge middle and edge half is a real piece, each one once.
Read = the colours of the 150 squares, and which two squares are one long tile.
    python3 tools/bandaged-5x5/faces_any_way_round.py [N] [SEED]
Prints how many cubes had one way, and for the others whether the ways differ in where the 8 long tiles of step 2 lie, first by
colours alone, then with the long tiles too. Perfect reading is assumed: it says nothing about bad light. Run from anywhere."""
import itertools
import multiprocessing as mp
import os
import sys
from collections import Counter

N, SEED = int((sys.argv[1:] or [200])[0]), (sys.argv[2:] or ["app"])[0]
sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5"))
import model as M  # noqa: E402
import solve_test as T  # noqa: E402

FACE = [M.FACE_OF[n] for _, n in M.STICKERS]                    # the face each sticker slot is on
AXIS = {f: next(a for a in range(3) if v[a]) for f, v in M.NORMAL.items()}
TURN = {(f, k): [M.SIDX[(M.rot(p, AXIS[f], k), n)] for p, n in M.STICKERS if M.FACE_OF[n] == f] for f in "UDFBRL" for k in range(4)}
OWN = {f: TURN[f, 0] for f in "UDFBRL"}
HOME = [FACE[i] for i in range(M.NS)]                           # a sticker's colour = its home face


def turn_vec(r, v):
    return tuple(sum(r[i][k] * v[k] for k in range(3)) for i in range(3))


REAL = {}                                                       # slot -> {colours read there: home piece}
for h in M.POSITIONS:
    if M.kind(h) in ("corner", "midge", "wing"):
        for r in M.ROTATIONS:
            q = turn_vec(r, h)
            put = {M.SIDX[(q, turn_vec(r, M.STICKERS[s][1]))]: HOME[s] for s in M.PIECE_ST[h]}
            REAL.setdefault(q, {})[tuple(put[i] for i in M.PIECE_ST[q])] = h
SLOTS = [(q, M.PIECE_ST[q], sorted({FACE[i] for i in M.PIECE_ST[q]})) for q in REAL]
BARS = {frozenset(b) for b in M.BARS}


def read(st):
    """What six perfect photos show: colour of each square, and the long tiles as pairs of squares."""
    loc = M.where(st)
    col = [HOME[s] for s in st]
    pairs = {frozenset((i, j)) for a, b in M.BARS for i in M.PIECE_ST[loc[a]] for j in M.PIECE_ST[loc[b]] if FACE[i] == FACE[j]}
    return col, pairs


def ways(col, pairs):
    """Every way to turn the six faces that gives a real cube: [(turns, fits the long tiles too, where the step 2 tiles lie)]"""
    after = {}
    for f in "UDFBRL":
        for k in range(4):
            after[f, k] = dict(zip(TURN[f, k], (col[i] for i in OWN[f])))
    good = {}                                                   # two faces that meet: which turns agree along their edge
    for q, ids, fs in SLOTS:
        if len(fs) == 2:
            a, b = fs
            ok = {(i, j) for i in range(4) for j in range(4)
                  if tuple(after[FACE[s], i if FACE[s] == a else j][s] for s in ids) in REAL[q]}
            good[a, b] = good.get((a, b), ok) & ok
    out = []
    for ks in itertools.product(range(4), repeat=6):
        way = dict(zip("UDFBRL", ks))
        if any((way[a], way[b]) not in ok for (a, b), ok in good.items()):
            continue
        at = {}
        for q, ids, _ in SLOTS:
            h = REAL[q].get(tuple(after[FACE[s], way[FACE[s]]][s] for s in ids))
            if h is None or h in at.values():
                break
            at[q] = h
        else:
            move = {i: j for f in "UDFBRL" for i, j in zip(OWN[f], TURN[f, way[f]])}
            seen = {frozenset(move[i] for i in p) for p in pairs}
            spots = {frozenset(M.STICKERS[i][0] for i in p) for p in seen}
            step2 = {s for s in spots if sorted(M.kind(x) for x in s) == ["wing", "x"]}
            # each long tile's edge piece must be one that has a long tile (it stood next to yellow in the solved cube)
            fits = len(spots) == 16 and len(step2) == 8 and all(
                at[x][1] == 2 for s in spots for x in s if M.kind(x) == ("corner" if "corner" in map(M.kind, s) else M.kind(x)) and x in at
                and not ("corner" in map(M.kind, s) and M.kind(x) == "wing"))
            out.append((ks, fits, frozenset(step2)))
    return out


def job(i):
    run = T.Run(T.make("full", SEED, i))
    T.step1(run)
    col, pairs = read(run.st)
    w = ways(col, pairs)
    assert any(ks == (0,) * 6 and fits for ks, fits, _ in w), "the true way was not found"
    tiles = [x for x in w if x[1]]
    return len(w), len(tiles), len({x[2] for x in tiles})


if __name__ == "__main__":
    with mp.Pool() as p:
        res = p.map(job, range(N), chunksize=2)
    print(N, "cubes; ways by colours alone:", dict(Counter(r[0] for r in res)), "| with the long tiles:", dict(Counter(r[1] for r in res)),
          "| different places for the 8 tiles:", dict(Counter(r[2] for r in res)))
