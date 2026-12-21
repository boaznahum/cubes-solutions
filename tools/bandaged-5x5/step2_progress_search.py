"""Step 2 phase 1 (bandaged 5x5): for stuck real cubes, search the shortest sequence that puts at least
one more tile up, from where phase 1 gets stuck, without breaking yellow or bringing an up tile down (no other condition).

    python3 tools/bandaged-5x5/step2_progress_search.py 23 40 67    # cube numbers (solve_test seed 1)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from step2_stuck_real import M, after_step1  # noqa: E402

MOVES = [m + s for m in ("Dw", "l", "r", "f", "b", "F", "d", "D", "E", "Rw", "Lw", "Fw", "Bw", "M", "S", "U")
         for s in ("", "'", "2")]


def progress(st, depth=5):
    tp0 = M.tile_places(st)
    up = [h for h, v in tp0.items() if v is not None]
    n0 = len(up)
    frontier, seen = [("", st)], {st}
    for _ in range(depth):
        new = []
        for seq, s in frontier:
            last = seq.split()[-1].rstrip("'2") if seq else ""
            for m in MOVES:
                if m.rstrip("'2") == last or not M.allowed(s, m, M.BARS):
                    continue
                e = M.apply(s, m)
                if e in seen:
                    continue
                seen.add(e)
                sq = (seq + " " + m).strip()
                new.append((sq, e))
                tp = M.tile_places(e)
                if sum(v is not None for v in tp.values()) > n0 and M._step2_keeps(st, e, up):
                    return sq
        frontier = new
    return None


if __name__ == "__main__":
    for a in sys.argv[1:]:
        end, moves, status = M.step2_phase1(after_step1(1, int(a)))
        print(a, status, progress(end) if status == "stuck" else "-", flush=True)


# Macro search: moves that never break yellow on their own (Dw, inner layers, E) and F-conjugates
# (F X F'), so a short macro sequence reaches further than single turns.
MACROS = [m + s for m in ("Dw", "l", "r", "f", "b", "E") for s in ("", "'", "2")]
MACROS += [f"{a} {x} {M.invert(a)}" for a in ("F", "F'", "F2")
           for x in [m + s for m in ("d", "l", "r", "Dw") for s in ("", "'", "2")]]


def progress_macro(st, depth=3):
    tp0 = M.tile_places(st)
    up = [h for h, v in tp0.items() if v is not None]
    n0 = len(up)
    frontier, seen = [("", st)], {st}
    for _ in range(depth):
        new = []
        for seq, s in frontier:
            for m in MACROS:
                if not M.legal(m, s, M.BARS):
                    continue
                e = M.run(m, s)
                if e in seen:
                    continue
                seen.add(e)
                sq = (seq + " | " + m) if seq else m
                new.append((sq, e))
                tp = M.tile_places(e)
                if sum(v is not None for v in tp.values()) > n0 and M._step2_keeps(st, e, up):
                    return sq
        frontier = new
    return None
