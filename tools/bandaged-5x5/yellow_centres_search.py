"""Yellow centres (page step 4; model.py STEP5A): the search that found its sequences.

All tiles home, yellow on top: only U and u alone are blocked. A centre on top can't be reached
with U, so the moves are commutators [a, B] and [B, a] with B = y z y' (8 moves), or [a, y] (4),
built from every turn the tiles allow except U / u, that move exactly 3 X-centres or 3 T-centres
and nothing else. Then, for the page's fixed top targets (X: (1,2,1) or (-1,2,1); T: (0,2,1),
made non-yellow by turning Uw first), it prints the best sequence for each source spot, preferring
no back-face moves and few middle-layer moves (Boaz: the source is brought to the front).

Found 2026-12-20: nothing of 6 moves or fewer avoids U / u; the page's four cases come from here:
X front row 4 right `D' r D f' D' r' D f`, X on white `f2 Dw' r Dw f2 Dw' r' Dw`,
T front row 4 middle `D M' D' f D M D' f'`, T on white `D2 Lw2 f2 Lw2 D2 Lw2 f2 Lw2`.
The other front spots are a front turn plus one of these (Boaz's idea), not separate searches.

Usage (from the repository root): python3 tools/bandaged-5x5/yellow_centres_search.py
Takes a few minutes.
"""
import collections
import contextlib
import io
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5"))
with contextlib.redirect_stdout(io.StringIO()):
    import model as M

BASE = ["D", "d", "r", "l", "f", "b", "R", "L", "F", "B", "M", "E", "S", "Dw", "Rw", "Lw", "Fw", "Bw"]
MV = [b + s for b in BASE for s in ("", "'", "2")]
inv = M.invert
TARGET = {"x": [(1, 2, 1), (-1, 2, 1)], "t": [(0, 2, 1)]}


def run(seq):
    try:
        return M.run(seq, M.SOLVED, M.BARS, check=True)
    except Exception:
        return None


def centre_cycle(seq):
    """(kind, {home: where it went}) if seq moves exactly 3 centres of one kind, else None."""
    st = run(seq)
    if st is None:
        return None
    mv = M.moved_pieces(st)
    if len(mv) != 3:
        return None
    ks = {M.kind(p) for p in mv}
    if len(ks) != 1 or next(iter(ks)) not in ("x", "t"):
        return None
    loc = M.where(st)
    return next(iter(ks)), {p: loc[p] for p in mv}


def search():
    res = {}
    for a in MV:
        for y in MV:
            if y[0] == a[0]:
                continue
            for seq in (f"{a} {y} {inv(a)} {inv(y)}",):
                c = centre_cycle(seq)
                if c:
                    res[seq] = c
            for z in MV:
                if z[0] == y[0]:
                    continue
                B = f"{y} {z} {inv(y)}"
                for seq in (f"{a} {B} {inv(a)} {inv(B)}", f"{B} {a} {inv(B)} {inv(a)}"):
                    c = centre_cycle(seq)
                    if c:
                        res[seq] = c
    return res


def face(p):
    x, y, z = p
    return "U" if y == 2 else "D" if y == -2 else "F" if z == 2 else "B" if z == -2 else "R" if x == 2 else "L"


def main():
    t = time.time()
    res = search()
    print(len(res), "centre 3-cycles avoiding U / u,", round(time.time() - t), "s")
    out = collections.defaultdict(list)
    for seq, (k, cyc) in res.items():
        if any(m[0] in "Bb" for m in seq.split()):
            continue                                   # no back-face moves
        ups = [p for p in cyc if p[1] == 2]
        if len(ups) != 1 or ups[0] not in TARGET[k]:
            continue                                   # exactly one top spot, the fixed target
        tgt = ups[0]
        src = [p for p, q in cyc.items() if q == tgt][0]
        out[(k, tgt, src)].append((seq, cyc[tgt]))
    for (k, tgt, src) in sorted(out):
        best = sorted(out[(k, tgt, src)], key=lambda s: (sum(m[0] in "MES" for m in s[0].split()), len(s[0].split()), s[0]))
        seq, third = best[0]
        print(f"{k} target {tgt} from {src} ({face(src)}), {len(best)} found: {seq}   third piece goes to {third} ({face(third)})")


if __name__ == "__main__":
    main()
