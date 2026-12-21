"""Side edges (page step 6a; model.py STEP5B): the search that found its two sequences.

1. Search, yellow on top, for commutators [a, b] and [a, B] / [B, a] with B = y z y' (4 or 8 moves),
   from every turn the tiles allow except U / u (blocked once the tiles are home), that move exactly
   3 free edge halves, plus free centres below the top at most (those don't matter yet).
2. Turn each one over to the page's hold (z2: yellow at the bottom, blue still in front; R <-> L,
   U <-> D, r <-> l, u <-> d, M and E the other way round) and keep those that move exactly 3 edge
   halves and are never blocked after any U turn.
3. Print the ones that take a half from the top's front edge (y = 2) to an upper side half
   ((2,1,2) front-right or (-2,1,2) front-left), with the colours a reader sees on that half.

Found 2026-12-20: right `U' f U F' U' f' U F`, left `U f' U' F U f U' F'` (mirror images).
white_edges_search.py reuses search() and turn_over().

Usage (from the repository root): python3 tools/bandaged-5x5/side_edges_search.py
Takes a few minutes.
"""
import contextlib
import io
import os
import re
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5"))
with contextlib.redirect_stdout(io.StringIO()):
    import model as M

IN_TILES = {q for b in M.BARS for q in b}
WING_FREE = [p for p in M.POSITIONS if M.kind(p) == "wing" and p not in IN_TILES]
CEN_FREE = [p for p in M.POSITIONS if M.kind(p) in ("x", "t") and p[1] != 2 and p not in IN_TILES]
ALLOWED = set(WING_FREE) | set(CEN_FREE)
BASE = ["D", "d", "r", "l", "f", "R", "L", "F", "M", "E", "S", "Dw", "Rw", "Lw", "Fw", "Uw"]
MV = [b + s for b in BASE for s in ("", "'", "2")]
inv = M.invert


def run(seq, start=None):
    try:
        return M.run(seq, M.SOLVED if start is None else start, M.BARS, check=True)
    except Exception:
        return None


def search():
    """{seq: ({home: where it went} for the 3 edge halves, number of centres also moved)}, yellow on top."""
    res = {}

    def test(seq):
        st = run(seq)
        if st is None:
            return
        mv = set(M.moved_pieces(st))
        if not mv or not mv <= ALLOWED:
            return
        w = [p for p in mv if M.kind(p) == "wing"]
        if len(w) != 3:
            return
        loc = M.where(st)
        res[seq] = ({p: loc[p] for p in w}, len(mv) - 3)

    for a in MV:
        for y in MV:
            if y[0] == a[0]:
                continue
            test(f"{a} {y} {inv(a)} {inv(y)}")
            for z in MV:
                if z[0] == y[0]:
                    continue
                B = f"{y} {z} {inv(y)}"
                test(f"{a} {B} {inv(a)} {inv(B)}")
                test(f"{B} {a} {inv(B)} {inv(a)}")
    return res


# turning the cube over with z2
NAME = {"R": "L", "L": "R", "U": "D", "D": "U", "F": "F", "B": "B", "r": "l", "l": "r", "u": "d", "d": "u",
        "f": "f", "b": "b", "S": "S"}


def flip_move(m):
    t = re.match(r"([A-Za-z]w?)(['2]?)$", m)
    b, s = t.group(1), t.group(2)
    if b in ("M", "E"):                       # middle layers turn the other way round
        return b + {"": "'", "'": "", "2": "2"}[s]
    if b.endswith("w"):
        return NAME[b[0]] + "w" + s
    return NAME[b] + s


def turn_over(seq):
    return " ".join(flip_move(m) for m in seq.split())


def held(p):
    """A home position (yellow on top) as seen in the z2 hold."""
    return (-p[0], -p[1], p[2])


S0 = M.run(M.HOLD5B)                          # solved, held yellow down


def never_blocked(seq):
    return all(run(pre + seq, S0) is not None for pre in ("", "U ", "U2 ", "U' "))


def moved_held(st):
    return {p for p in M.POSITIONS if any(st[i] != S0[i] for i in M.PIECE_ST[p])}


COLOUR = {(0, 1, 0): "yellow", (0, -1, 0): "white", (0, 0, 1): "blue", (0, 0, -1): "green",
          (1, 0, 0): "red", (-1, 0, 0): "orange"}       # by home face; held: right face orange, left red


def colour(st, pos, n):
    return COLOUR[M.STICKERS[st[M.SIDX[(pos, n)]]][1]]


def main():
    t = time.time()
    res = search()
    print(len(res), "edge-half 3-cycles (yellow on top),", round(time.time() - t), "s")
    out = []
    for seq, (cyc, _nc) in res.items():
        fs = turn_over(seq)
        if not never_blocked(fs):
            continue
        st = run(fs, S0)
        if len(moved_held(st)) != 3:
            continue
        fc = {held(a): held(b) for a, b in cyc.items()}      # held: from -> to
        for a, b in fc.items():
            if b in ((2, 1, 2), (-2, 1, 2)) and a[1] == 2 and a[2] == 2:
                out.append((b, a, fs, fc))
    print(len(out), "take a half from the top's front edge to an upper side half, in the hold:")
    for b, a, fs, fc in sorted(out, key=lambda o: (o[0], o[1], o[2])):
        before = M.run(M.invert(fs), S0, M.BARS, check=True)
        fr, tp = colour(before, a, (0, 0, 1)), colour(before, a, (0, 1, 0))
        third = [p for p in fc if p not in (a, b)][0]
        print(f"to {'front-right' if b[0] > 0 else 'front-left'} from top {'F-right' if a[0] > 0 else 'F-left'}"
              f" (front colour {fr}, top colour {tp}), third half {third}: {fs}")


if __name__ == "__main__":
    main()
