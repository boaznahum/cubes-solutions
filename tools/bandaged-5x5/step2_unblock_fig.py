"""Step 2, phase 1: a picture of the unblock move l Dw l' (bandaged 5x5), for previews.

    python3 tools/bandaged-5x5/step2_unblock_fig.py [out_dir]     # writes unblock-l.svg

Finds a random cube (same mixes as step2_phase1_test.py) where two tiles lie flat in the l column
with their ends at the front edge (one on yellow, one on white) and their pair (front-left /
back-right) is not fully empty, so they can't go up by an easy move; l Dw l' stands them up under
the right and left faces' places, and f2 puts both up. Only the yellow layer and the two tiles
are in colour. Not on the page; uses guides/bandaged-5x5/figures.py's drawing functions.
"""
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "guides", "bandaged-5x5"))
sys.path.insert(0, HERE)
import figures as F  # noqa: E402
from step2_phase1_test import random_cube  # noqa: E402

M = F.M


def find(seed=5):
    rng = random.Random(seed)
    for _ in range(20000):
        st = random_cube(rng, 25)
        loc, tp = M.where(st), M.tile_places(st)
        tiles = [(p, q) for p, q in M.EDGE_TILES if tp[M.tile_place(p)] is None
                 and (loc[p], loc[q]) in (((-1, 2, 2), (-1, 2, 1)), ((-1, -2, 2), (-1, -2, 1)))]
        e = M.step2_empties(st)
        if len(tiles) != 2 or (("F", "L") in e and ("B", "R") in e):
            continue
        if not M.legal("l Dw l' f2", st, M.BARS):
            continue
        up = [h for h, v in tp.items() if v is not None]
        mid = M.run("l Dw l'", st)
        end = M.run("f2", mid)
        if M._step2_keeps(st, mid, up) and M._step2_keeps(st, end, up) and \
                all(M.tile_places(end)[M.tile_place(p)] for p, q in tiles):
            return st, mid, end, tiles
    raise SystemExit("no example found")


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    st, mid, end, tiles = find()
    homes = {x for t in tiles for x in t}
    show = lambda hp: hp in F.YELLOW_LAYER or hp in homes  # noqa: E731
    F.OUT = out
    w, h, s, c, top = 680, 330, 13, 13, 40
    f = F.Fig(w, h, "Before: two tiles in the front's left inner column (orange outline): one flat on "
              "yellow, one flat on white, both with their end at the front edge. l Dw l'. Middle: both "
              "stand in the bottom two rows, one on the right face and one on the left face (hidden). "
              "f2. After: both up. Grey: doesn't matter here.")
    f.text(w / 2, 22, "l Dw l': flat tiles in the l column become standing tiles", 15, True)
    xs = [100, 340, 580]
    for cx, st_ in zip(xs, (st, mid, end)):
        loc = M.where(st_)
        F.unit(f, st_, cx, top, track=[loc[x] for x in homes], show=show, s=s, c=c)
    for i, txt in enumerate(("l Dw l'", "f2")):
        x0 = (xs[i] + xs[i + 1]) / 2
        f.text(x0, 108, txt, 16, True, mono=True)
        f.arrow(x0 - 38, 126, x0 + 38)
    f.save("unblock-l.svg")


if __name__ == "__main__":
    main()
