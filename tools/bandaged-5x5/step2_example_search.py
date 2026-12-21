"""Example states (made from solved) for a step 2 move's picture and model check: the tile at the
given cells, the given places empty, the move legal, the yellow layer and every up tile kept,
preferring a result with more tiles up. Usage (from guides/bandaged-5x5):
  python3 ../../tools/bandaged-5x5/step2_example_search.py "<moves>" "<cells>" "<F L,B L>" ["<start>"]
Design tool of the step 2 session (2026-12-21)."""
import itertools
import os
import sys

sys.path.insert(0, ".")
import model as m  # noqa: E402

CELLS = {m.grid_sticker(f, r, c): f"{f}{r}{c}" for f in "UDFBLR" for r in range(1, 6) for c in range(1, 6)}
S1 = [f + s for f in ("l", "r", "f", "d", "Dw") for s in ("", "'", "2")]
W = [a + b for a in ("Rw", "Lw", "Fw") for b in ("", "'", "2")]
MAC = S1 + [f"{w} {y} {m.invert(w)}" for w in W for y in S1[:12]]


def places(s):
    return {v for v in m.tile_places(s).values() if v}


def fr(s):
    return all(m.where(s)[x] == x for x in m._top_frame())


def main():
    mv, cells, empt = sys.argv[1], sys.argv[2], sys.argv[3]
    start = sys.argv[4] if len(sys.argv) > 4 else ""
    empties = [tuple(e.split()) for e in empt.split(",") if e]
    s0 = m.run(start) if start else m.SOLVED
    best = None
    for d in range(0, 3):
        for seq in itertools.product(MAC, repeat=d):
            q = " ".join(seq)
            if q and not m.legal(q, s0, m.BARS):
                continue
            s = m.run(q, s0) if q else s0
            if not fr(s) or cells not in [c for _, c in m.step2_down_cells(s)]:
                continue
            e = m.step2_empties(s)
            if not all(x in e for x in empties) or not m.legal(mv, s, m.BARS):
                continue
            a = m.run(mv, s)
            if not fr(a) or len(places(a)) < len(places(s)):
                continue
            gain = len(places(a)) - len(places(s))
            if best is None or gain > best[0]:
                best = (gain, (start + " " + q).strip(), m.step2_down_cells(s), m.step2_down_cells(a))
                if gain > 0:
                    print(best)
                    return
    print(best)


if __name__ == "__main__":
    main()
