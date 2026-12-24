"""Walk the page's step 2 list as a reader does, on Boaz's cube of 2026-12-22: at each state, for each picture top to
bottom, which hold (colour in front) and Dw turn makes the cube look like it, and which tile sits in a red outline
(M.step2_blockers, the outlines as drawn). To write reader instructions from, not for the page.
    python3 tools/bandaged-5x5/step2_reader_walk.py
Design tool; run from anywhere."""
import os
import sys

sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_photo_cube as P  # noqa: E402  (chdirs to the guide folder)
M, T = P.M, P.T

TILES = ["B12 B22 green", "B44 B54 orange", "L14 L24 orange", "F14 F24 red", "F12 F22 blue",
         "R12 R22 red", "R14 R24 green", "U21 U22 blue"]
NAMES = {"F": "blue", "R": "red", "B": "green", "L": "orange"}
FRONT = {"": "blue", "y": "red", "y2": "green", "y'": "orange"}


def cells(s, t):
    """The two cells of the face a tile lies on, as the cube is held."""
    at = {M.where(s)[x] for x in t}
    for f in "UDFBRL":
        c = [f"{f}{r}{k}" for r in range(1, 6) for k in range(1, 6) if M.grid_sticker(f, r, k)[0] in at]
        if len(c) == 2:
            return " ".join(c)


def drawn(num, cid, moves, make):
    """The red outlines of this picture, as pairs of positions."""
    before = M.step2_list_cube(moves, make)
    after = M.run(moves, before)
    own = [x for t in M.EDGE_TILES if M.where(before)[t[0]] != M.where(after)[t[0]] for x in t]
    return {frozenset(p) for p in M.step2_blockers(before, moves, own_tile=own)}


RED = {cid: drawn(num, cid, mv, mk) for num, _, _, algs in M.STEP2_LIST for cid, mv, mk in algs}
st, n = P.build(TILES), 0
while len(T.down(st)) and n < 8:
    n += 1
    print(f"\n=== look {n}: {8 - len(T.down(st))} up; down:",
          [f"{NAMES[M.tile_place(t[0])[0]]} at {cells(M.run('y2', st), t)} (green in front)" for t in M.EDGE_TILES
           if M.tile_places(st)[M.tile_place(t[0])] is None])
    done = False
    for num, kd, title, algs in M.STEP2_LIST:
        for cid, mv, _ in algs:
            for y in FRONT:
                for d in ("", "Dw", "Dw'", "Dw2"):
                    s = M.run(f"{y} {d}".strip(), st) if y or d else st
                    c = T.BY_ID[cid]["conditions"]
                    if d and not c["setup"] or not T.holds(s, c["check"]):
                        continue
                    inred = [f"{NAMES[M.tile_place(t[0])[0]]} at {cells(s, t)}" for t in M.EDGE_TILES
                             if frozenset(M.where(s)[x] for x in t) in RED[cid]]
                    ok = M.legal(mv, s, M.BARS)
                    print(f"  P{num} {cid:20} {FRONT[y]:6} in front, {d or 'no Dw':5} {mv:18} "
                          f"{'FREE' if ok else 'blocked'}; in a red outline: {inred or '-'}")
                    if ok and not done:
                        done, nxt = True, M.run(f"{mv} {T.inv(y)}".strip(), s)
                        print("      ^ the reader does this one")
        if done:
            break
    st = nxt
print("\ntiles up:", 8 - len(T.down(st)), "yellow kept:", T.yellow_ok(st))
