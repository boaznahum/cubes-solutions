"""Finds a real scrambled cube for each picture of the guide's step 2 list, for part3-step2.txt.

    python3 step2_cubes.py 600        # tries the scrambles full:1:0 ... full:1:599; writes step2_cubes.txt

Each cube is a test scramble solved by the guide up to a moment where the list picks that picture (no
picture above it can be used in any hold), held as in the picture. Chosen: the fewest tiles down.
A line of step2_cubes.txt: the picture and the side of its empty place (7a-L), tiles down, the scramble, then all the moves up to that moment.
"""
import multiprocessing
import os
import sys

COUNT = int(sys.argv[1]) if len(sys.argv) > 1 else 600
sys.argv = sys.argv[:1]
import solve as V  # noqa: E402
from solve import HERE, T, m  # noqa: E402

OPTS = {}                                  # "7a-L" (picture, side of the empty place): (alg id, kind, moves, make)
for num_, kind_, _, opts_ in m.STEP2_LIST:
    for c_, mv_, make_ in opts_:
        OPTS[num_ + (c_[-2:] if c_[-2:] in ("-L", "-R") else "")] = (c_, kind_, mv_, make_)
HOLDS = [(y, su) for y in ("", "y", "y2", "y'") for su in ("", "Dw", "Dw2", "Dw'")]


def spots(st, moves):
    """Where the tiles that these moves take somewhere lie, as in the picture's orange outline."""
    a, b = m.where(st), m.where(m.run(moves, st))
    return {frozenset((a[p], a[q])) for p, q in m.EDGE_TILES if a[p] != b[p]}


def like(a, b):
    """0: the same tiles as in the picture; 1: a tile of the picture, others differ; None: no such tile."""
    return 0 if a == b else 1 if a & b else None


def fits(st):
    """{picture and side: [the turns that bring the cube to its picture]} for the cube st: allowed, and it does what
    the list says."""
    n, out = len(T.down(st)), {}
    by = {}
    for cid, seq in T.candidates(st, "2"):
        by.setdefault(cid, set()).add(seq)
    for key, (cid, kind, mv, make) in OPTS.items():
        seqs = by.get(cid, ())
        for y, su in HOLDS:
            pre = T.join(y, su)
            if T.join(pre, mv, T.inv(y)) not in seqs or not m.legal(T.join(pre, mv), st, m.BARS):
                continue
            s1 = m.run(pre, st)
            if (len(T.down(m.run(mv, s1))) < n) == (kind == "up"):
                out.setdefault(key, []).append((pre, like(spots(s1, mv), spots(m.step2_list_cube(mv, make), mv))))
    return out


def blocked(st, fit):
    """Holds where a tile and an empty place look like Picture 1, but another tile lies in a red spot, and
    Picture 1 still works for another tile: (the hold, the turns to that other tile)."""
    mv = OPTS["1-R"][2]
    tile = next(iter(spots(m.step2_list_cube(mv, None), mv)))
    good = [pre for c in ("1-R", "1-L") for pre, same in fit.get(c, ()) if same is not None]
    for y, su in HOLDS if good else ():
        pre = T.join(y, su)
        if not m.legal(pre, st, m.BARS):
            continue
        s1 = m.run(pre, st)
        loc, full = m.where(s1), m.tile_places(s1).values()
        if ("F", "R") not in full and any(frozenset((loc[p], loc[q])) == tile for p, q in m.EDGE_TILES) \
                and not m.legal(mv, s1, m.BARS):
            yield pre, V.tidy(T.join(T.inv(pre), min(good, key=lambda g: len(g.split()))))


def one(i):
    """The (picture and side, tiles down, scramble, moves) met while solving this scramble's step 2."""
    r = V.Rec(T.make("full", 1, i))
    T.hold_by_centres(r)
    V.beginner(r, ["cross", "corners"], T.yellow_ok)
    met = []
    for _ in range(30):
        n = len(T.down(r.st))
        if not n:
            break
        fit = fits(r.st)
        for c, v in fit.items():            # second best: it fits, but a picture above it does too
            met += [(c, (2 + same, n), i, V.tidy(T.join(r.log, pre))) for pre, same in v if same is not None]
        met += [("only 7a", (0, n), i, "")] if any(c[:2] == "7a" for c in fit) and not any(
            c[0] in "123456" for c in fit) else []
        met += [("blocked", (0, n), i, V.tidy(T.join(r.log, pre)) + " ; " + nxt) for pre, nxt in blocked(r.st, fit)]
        for num, *_ in m.STEP2_LIST:
            ok = [(pre, c, same) for c in OPTS if c.split("-")[0] == num for pre, same in fit.get(c, ())]
            if ok:
                met += [(c, (same, n), i, V.tidy(T.join(r.log, pre))) for pre, c, same in ok if same is not None]
                pre, c, _ = min(ok, key=lambda o: (len(o[0].split()), o[:2]))
                r.play(T.join(pre, OPTS[c][2]), "2", [OPTS[c][0]])
                break
        else:
            break
    return met


if __name__ == "__main__":
    best = {}
    with multiprocessing.Pool() as pool:
        for met in pool.imap_unordered(one, range(COUNT), chunksize=5):
            for x in met:
                if x[0] not in best or (x[1], len(x[3]), x) < (best[x[0]][1], len(best[x[0]][3]), best[x[0]]):
                    best[x[0]] = x
    print("cubes where 7a fits and nothing above it does:", "one found" if "only 7a" in best else "none")
    with open(os.path.join(HERE, "step2_cubes.txt"), "w") as f:
        for c in OPTS:
            x = best.get(c)
            print(c, f"{x[1][1]} down, scramble {x[2]}{', other tiles differ' if x[1][0] % 2 else ''}" if x else "NOT FOUND")
            if x and x[1][0] > 1:
                print("    a picture above it fits that cube too: none was found where the list picks", c)
            if x:
                f.write(f"{c} {x[1][1]} full:1:{x[2]} {x[3]}\n")
        if "blocked" in best:              # after the ; the turns from this tile to the one that works
            _, n, i, seq = best["blocked"]
            f.write(f"blocked {n[1]} full:1:{i} {seq}\n")
