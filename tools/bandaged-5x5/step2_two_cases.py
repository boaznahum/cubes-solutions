"""Step 2, the two cases drawn (Boaz, 2026-12-22): case A, the slot opposite the destination (straight across the cube, on
the opposite face) is free too, so the move is simple; case B, it is occupied, so the move must preserve it.
Only the destination is cyan and only the tile that goes up is orange. The opposite slot is information, not part of the
move ("mark somehow the opposite free slot, but without confusing that it's a part of the movement"): it is marked only on
the floating back face, with a thin dashed line and the word "free", or with its tile, a thin full line and the word "occupied".
    python3 tools/bandaged-5x5/step2_two_cases.py OUTDIR     # OUTDIR/img/opp-{A,B}{1,2}{R,L}.svg (flat pictures), and
                                                             # OUTDIR/two.html: pictures and text for the chat (page-shot.js)
Preview tool; run from anywhere."""
import itertools
import os
import sys

OUT = os.path.abspath(sys.argv[1])
sys.argv = [sys.argv[0], "none"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_five_places as F  # noqa: E402  (chdirs to the guide folder)
import figures as G  # noqa: E402
M, T = F.M, F.T
G.OUT = os.path.join(OUT, "img")
G.SHADOW_D = 4.2
SLOT = {M.tile_place(t[0]): t for t in M.EDGE_TILES}      # ("F", "R") -> (edge half position, X-centre position)
S = 17
PLACE = {("A", 1): "W2", ("A", 2): "S2", ("B", 1): "W", ("B", 2): "S",
         ("C", 1): "W2", ("C", 2): "S2"}        # 1 flat on white, 2 standing; C: A's moves in B (the opposite tile comes down)


def state(case, num, k):
    """The moves and a cube for the picture: 7 tiles up in case B, 6 in case A (the opposite slot free too)."""
    see, mv = F.PLACES[PLACE[case, num]][k]
    keep = F.PLACES[PLACE["B", num]][k][1]                # the longer moves leave the opposite slot as it is
    if case in "BC":                                      # the same cube: only the opposite slot's tile is up
        return see, mv, M.run(T.inv(keep))
    opp = "LR"[k]                                         # its letter as seen from the back
    best = None
    for (s, m), d in itertools.product([x for v in F.PLACES.values() for x in v], ("", "Dw", "Dw'", "Dw2")):
        q = " ".join(x for x in ("y2", T.inv(m), "y2", d, T.inv(keep)) if x)
        if s[0] != f"empty F {opp}" or not M.legal(q, M.SOLVED, M.BARS):
            continue
        st = M.run(q)
        up, loc = M.tile_places(st), M.where(st)
        if not (T.holds(st, see + [f"empty B {opp}"]) and M.legal(mv, st, M.BARS) and T.yellow_ok(st)
                and sum(1 for v in up.values() if v) == 6 and T.yellow_ok(M.run(mv, st))):
            continue
        lost = SLOT[("B", opp)]
        seen = sum(1 for x in lost if 2 in loc[x] or loc[x][2] == -2)          # the other loose tile, best out of sight
        if best is None or seen < best[0]:
            best = (seen, st)
    assert best, (case, num, k)
    return see, mv, best[1]


def fig(case, num, k, name=None):
    see, mv, st = state(case, num, k)
    after = M.run(mv, st)
    assert M.tile_places(after) and T.holds(st, see)
    dest, opp = SLOT[("F", "RL"[k])], SLOT[("B", "LR"[k])]
    at = {M.grid_sticker(c[0], int(c[1]), int(c[2]))[0] for s in see if s.startswith("tile") for c in s.split()[1:]}
    who = lambda cells, s: [t for t in M.EDGE_TILES if {M.where(s)[x] for x in t} == set(cells)]  # noqa: E731
    tile = who(at, st)[0]
    behind = who(opp, st)
    assert bool(behind) == (case != "A") and set(dest) == {M.where(after)[x] for x in tile}
    if case == "B":
        assert who(opp, after) == behind                 # preserved
    show = lambda hp: hp in G.YELLOW_LAYER or hp in tile or any(hp in t for t in behind)  # noqa: E731
    f = G.Fig(0, 0, f"The tile (orange outline) goes to the free slot in front (cyan outline). The opposite slot, on the back, is "
                    f"{'occupied' if behind else 'free'}. {mv}. After.")
    only = ("back", "bottom") if num == 1 else ("back",)
    G.cube(f, st, 0, 0, S, track=[M.where(st)[x] for x in tile], show=show, shadows=True, only=only, target=[dest])
    f.p.insert(0, "<style>.look{fill:none;stroke:#1f1f1c;stroke-dasharray:3 2.5}.lookb{fill:none;stroke:#1f1f1c}.lookh{fill:none;stroke:#fff}</style>")
    n = len(f.p)
    G._pair_marks(f, [("whole",) + tuple(opp)], 0, 0, S, True, (("lookh", 3.6), ("lookb" if behind else "look", 1.6)), 0.93, 0.43)
    f.p[n:] = f.p[n:][-2:]                                # on the floating back face only
    x, y = G.proj((2.5, -2.5, -2.5 - G.SHADOW_D), 0, 0, S)
    right = G.proj((2.5, 0, -2.5), 0, 0, S)[0] + 8        # clear of the cube
    f.text(right, y + 20, "opposite slot:", 12, cls="muted", anchor="start")
    f.text(right, y + 36, "occupied" if behind else "free", 15, True, anchor="start")
    ax = G._bbox(f.p)[2] + 14
    long = max(96, 11.5 * len(mv) + 16)
    f.text(ax + long / 2, -20, mv, 18, True, mono=True)
    f.arrow(ax, -6, ax + long)
    G.cube(f, after, ax + long + 64, 0, 13, track=[M.where(after)[x] for x in tile], show=show, front=False)
    x0, y0, x1, y1 = G._bbox(f.p)
    f.w, f.h = x1 - x0 + 16, y1 - y0 + 20
    f.p = [f'<g transform="translate({8 - x0:.0f},{12 - y0:.0f})">'] + f.p + ["</g>"]
    f.save(name or f"opp-{case}{num}{'RL'[k]}.svg")


TEXT = """<!DOCTYPE html><meta charset="utf-8"><style>body{margin:0;padding:16px;background:#fbfaf6;color:#1d1d1b;font:17px/1.45 system-ui,sans-serif}
h2{font-size:1.25rem;margin:0 0 6px}h2~h2{margin-top:26px}p{margin:0 0 8px}img{width:100%;background:#fff;border:1px solid #dcd9cf;border-radius:8px;padding:8px;box-sizing:border-box}
</style>
<h2>Case A: the opposite slot is free</h2><p>Nothing to preserve, so the move is simple.</p><img src="img/opp-A1R.svg">
<h2>Case B: the opposite slot is occupied</h2><p>These moves preserve the tile there.</p><img src="img/opp-B1R.svg">
"""

if __name__ == "__main__":
    os.makedirs(G.OUT, exist_ok=True)
    for c, i, side in itertools.product("AB", (1, 2), (0, 1)):
        fig(c, i, side)
    open(os.path.join(OUT, "two.html"), "w").write(TEXT)
