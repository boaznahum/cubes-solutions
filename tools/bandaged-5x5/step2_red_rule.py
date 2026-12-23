"""What does a red outline of step 2 mean to a reader? (Boaz stuck on 2026-12-22: his standing tile covers one small red
square of Picture 2, his tile on yellow crosses a red outline of Picture 4; neither blocks.) On real cubes along the
list, for each picture that fits: "exact" = a tile fills a whole red outline; "touch" = a tile covers any red cell.
Compares both with what really blocks (model.legal), and counts how often a reader who takes "touch" as blocked finds
no picture at all.
    python3 tools/bandaged-5x5/step2_red_rule.py [seconds]
    python3 tools/bandaged-5x5/step2_red_rule.py draw OUTDIR     # his cube under the outlines of Pictures 2 and 4
Design tool; run from anywhere."""
import multiprocessing as mp
import os
import random
import sys
import time
from collections import Counter

ARGS, sys.argv = sys.argv[1:], sys.argv[:1]
if ARGS[:1] == ["draw"]:
    ARGS[1] = os.path.abspath(ARGS[1])
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_list_search as S  # noqa: E402
M, T = S.m, S.T


def outlines(cid, moves, make):
    before = M.step2_list_cube(moves, make)
    after = M.run(moves, before)
    own = [x for t in M.EDGE_TILES if M.where(before)[t[0]] != M.where(after)[t[0]] for x in t]
    orange = {frozenset(M.where(before)[x] for x in t) for t in M.EDGE_TILES if t[0] in own}
    return [tuple(p) for p in M.step2_blockers(before, moves, own_tile=own)], orange


PICS = [(num, cid, mv) + outlines(cid, mv, mk) for num, _, _, algs in M.STEP2_LIST for cid, mv, mk in algs]


def red_cells(pairs):
    """The (position, face) cells the page draws red: every face either end of the tile is on."""
    out = set()
    for w, x in pairs:
        for ax in range(3):
            for sg in (-1, 1):
                n = tuple(sg if i == ax else 0 for i in range(3))
                out |= {(p, n) for p in (w, x) if p[ax] == 2 * sg}
    return out


def fits(st):
    """(picture, blocked, exact, touch) for each hold and Dw turn in which the cube looks like a picture."""
    for num, cid, mv, pairs, orange in PICS:
        c, ps, cells = T.BY_ID[cid]["conditions"], {frozenset(p) for p in pairs}, red_cells(pairs)
        for y in ("", "y", "y2", "y'"):
            for d in ("", "Dw", "Dw'", "Dw2") if c["setup"] else ("",):
                s = M.run(f"{y} {d}".strip(), st) if y or d else st
                if not T.holds(s, c["check"]):
                    continue
                loc, tp = M.where(s), M.tile_places(s)
                down = [t for t in M.EDGE_TILES if tp[M.tile_place(t[0])] is None]
                tiles = [(loc[p], loc[q]) for p, q in M.EDGE_TILES]
                exact = any(frozenset(t) in ps for t in tiles)
                # the tiles the picture outlines orange are what it is about: not held against the red
                touch = any((p, n) in cells for t in down if frozenset((loc[t[0]], loc[t[1]])) not in orange
                            for p in (loc[t[0]], loc[t[1]])
                            for n in [tuple(sg if i == ax else 0 for i in range(3)) for ax in range(3) for sg in (-1, 1)])
                yield num, cid, not M.legal(mv, s, M.BARS), exact, touch


def one(i):
    st, rng, rows, lost = S.start(2212, i), random.Random(i), [], 0
    for _ in range(40):
        if not T.down(st):
            break
        r = list(fits(st))
        rows += [x[2:] + (x[1],) for x in r]
        lost += all(x[4] for x in r)
        by = {}
        for cid, seq in T.candidates(st, "2"):
            by.setdefault(cid, []).append(seq)
        for cid in S.page_order():
            ok = [q for q in by.get(cid, ()) if M.legal(q, st, M.BARS)]
            if ok:
                st = M.run(rng.choice(ok), st)
                break
        else:
            break
    return rows, lost


if __name__ == "__main__" and ARGS[:1] == ["draw"]:
    import figures as G
    import step2_photo_cube as P
    home = P.build(["B12 B22 green", "B44 B54 orange", "L14 L24 orange", "F14 F24 red", "F12 F22 blue",
                    "R12 R22 red", "R14 R24 green", "U21 U22 blue"])
    long_ = {x for t in M.EDGE_TILES for x in t}
    f = G.Fig(640, 960, "Boaz's cube under the red outlines of Pictures 2 and 4")
    blk = {cid: pairs for _, cid, _, pairs, _ in PICS}
    for y, s, cid, head, sub in [
            (0, M.run("y", home), "s2-yellow-R", "Picture 2 on your cube (red in front)",
             "Orange covers one small red square"),
            (480, M.run("y' Dw", home), "s2-standing-L", "Picture 4 on your cube (orange in front)",
             "Blue crosses a red outline on top")]:
        f.text(320, y + 30, head, 25, True)
        f.text(320, y + 58, sub, 19, cls="muted")
        G.cube(f, s, 320, y + 245, 30, show=lambda hp: hp in G.YELLOW_LAYER or hp in long_, blk=blk[cid])
    G.OUT = ARGS[1]
    f.save("red.svg")
elif __name__ == "__main__":
    t0, rows, lost, n = time.time(), [], 0, 0
    with mp.Pool() as p:
        for r, l in p.imap_unordered(one, range(100000)):
            rows, lost, n = rows + r, lost + (l > 0), n + 1
            if time.time() - t0 > float((ARGS or ["40"])[0]):
                p.terminate()
                break
    print(f"{n} cubes, {len(rows)} times a cube looks like a picture")
    print("exact rule wrong:", sum(b != e for b, e, _, _ in rows), " touch rule wrong:", sum(b != t for b, _, t, _ in rows))
    print("  exact rule wrong at:", dict(Counter((c, "blocks, no outline" if b else "outline, free")
                                                 for b, e, _, c in rows if b != e)))
    print("cubes where a 'touch' reader at some point finds no picture:", lost)
