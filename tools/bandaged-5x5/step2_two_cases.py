"""Step 2, the two cases drawn (Boaz, 2026-12-22: "I want to look on the image and see that there are two slots free",
"I know which one the move takes"). Case A: both slots of the front are free; case B: the opposite slot is occupied.
A free slot is a dark hole; the one the tile goes to also has the cyan outline and the arrow; an occupied slot shows its tile.
    python3 tools/bandaged-5x5/step2_two_cases.py OUTDIR          # OUTDIR/img/two-{A,B}{1,2}{R,L}.svg (flat pictures)
and OUTDIR/two.html (page-shot.js makes a picture of it). Then look: IMG_DIR=OUTDIR/img NODE_PATH=$(npm root -g) node tools/bandaged-5x5/shot.js OUTDIR two-A1R ...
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
SLOT = {M.tile_place(t[0]): t for t in M.EDGE_TILES}      # ("F", "R") -> (edge half position, X-centre position)
S = 17


def state(place, k, both):
    """A cube with the tile as in the picture; both: the opposite slot free too, its tile out of sight."""
    see, mv = F.PLACES[place][k]
    opp = ("F", "LR"[k])
    if not both:
        return see, mv, M.run(T.inv(mv))
    ds = ("", "Dw", "Dw'", "Dw2")
    ways = [m for v in F.PLACES.values() for s, m in v if s[0] == f"empty F {opp[1]}"]
    for a, d, e in itertools.product(ways, ds, ds):
        q = " ".join(x for x in (T.inv(a), d, T.inv(mv)) if x)
        if e or not M.legal(q, M.SOLVED, M.BARS):
            continue
        st = M.run(q)
        up = M.tile_places(st)
        loc = M.where(st)
        lost = SLOT[opp]
        seen = any(p[0] == 2 or p[1] == 2 or p[2] == 2 for p in (loc[lost[0]], loc[lost[1]]))
        if T.holds(st, see + [f"empty F {opp[1]}"]) and M.legal(mv, st, M.BARS) and T.yellow_ok(st) \
                and sum(1 for v in up.values() if v) == 6 and not seen:
            return see, mv, st
    raise SystemExit(f"no cube found for {place} {k}")


def holes(f, slots, ox, oy, s):
    """Free slots as dark holes, on every face where they show."""
    if not getattr(f, "hole_style", False):
        f.p.insert(0, "<style>.hole{fill:#1b1b1e;stroke:#fff;stroke-dasharray:4 3}.occ{fill:none;stroke:#fff}</style>")
        f.hole_style = True
    G._pair_marks(f, slots, ox, oy, s, False, (("hole", 1.8),), 0.93, 0.43)


def fig(name, place, k, both):
    see, mv, st = state(place, k, both)
    after = M.run(mv, st)
    dest, opp = SLOT[("F", "RL"[k])], SLOT[("F", "LR"[k])]
    cells = [w for s in see if s.startswith("tile") for w in s.split()[1:]]
    at = {M.grid_sticker(c[0], int(c[1]), int(c[2]))[0] for c in cells}
    tile = next(t for t in M.EDGE_TILES if {M.where(st)[x] for x in t} == at)
    in_opp = [t for t in M.EDGE_TILES if {M.where(st)[x] for x in t} == set(opp)]
    show = lambda hp: hp in G.YELLOW_LAYER or hp in tile or any(hp in t for t in in_opp)  # noqa: E731
    words = "both front slots are free" if both else "one front slot is free, the opposite one is occupied"
    f = G.Fig(0, 0, f"Before: {words}; the tile (orange outline) goes to the slot with the cyan outline. {mv}. After.")
    G.SHADOW_D = 4.2
    flat = place == "W"
    G.cube(f, st, 0, 0, S, show=show, shadows=flat, only=("bottom",) if flat else None)
    holes(f, [dest] + ([opp] if both else []), 0, 0, S)
    if not both:                                     # the occupied slot: its tile stands out
        G._pair_marks(f, [opp], 0, 0, S, False, (("occ", 3.4),), 0.93, 0.43)
    f.p.append("")                                   # cube() puts its style first: this empty part takes the shift
    n = len(f.p)
    G.cube(f, st, 0, 0, S, track=[M.where(st)[x] for x in tile], show=show, shadows=flat, only=("bottom",) if flat else None,
           target=[dest], front=False)
    f.p[n:] = [x for x in f.p[n:] if 'fill="none"' in x or 'class="tgt' in x]      # the outlines only
    f.text(0, -5 * S - 12, "2 slots free" if both else "1 free, 1 occupied", 17, True)
    p0 = min((M.where(st)[x] for x in tile), key=lambda p: (-p[2], -p[1]))
    p1 = dest[1]
    G.arrow3d(f, (p0[0], p0[1] + 0.2, 2.5), (p1[0], p1[1] - 0.3, 2.5), 0, 0, S, bend=(-14, 14)[k] if not flat else 0)
    ax = G._bbox(f.p)[2] + 12
    long = max(96, 11.5 * len(mv) + 16)
    f.text(ax + long / 2, -20, mv, 18, True, mono=True)
    f.arrow(ax, -6, ax + long)
    ox = ax + long + 72
    G.cube(f, after, ox, 0, 15, show=show, front=False)
    if both:
        holes(f, [opp], ox, 0, 15)
    n = len(f.p)
    G.cube(f, after, ox, 0, 15, track=[M.where(after)[x] for x in tile], show=show, front=False)
    f.p[n:] = [x for x in f.p[n:] if 'fill="none"' in x]
    f.text(ox, -5 * 15 - 11, "1 slot still free" if both else "both occupied", 15, True)
    x0, y0, x1, y1 = G._bbox(f.p)
    f.w, f.h = x1 - x0 + 16, y1 - y0 + 20
    f.p = [f'<g transform="translate({8 - x0:.0f},{12 - y0:.0f})">'] + f.p + ["</g>"]
    f.save(name + ".svg")


TEXT = """<!DOCTYPE html><meta charset="utf-8"><style>body{margin:0;padding:16px;background:#fbfaf6;color:#1d1d1b;font:17px/1.45 system-ui,sans-serif}
h2{font-size:1.25rem;margin:0 0 6px}h2~h2{margin-top:26px}p{margin:0 0 8px}img{width:100%;background:#fff;border:1px solid #dcd9cf;border-radius:8px;padding:8px;box-sizing:border-box}
b.c{color:#007fa3}</style>
<p><strong>One tile goes up at a time, into one slot: the <b class="c">cyan</b> one.</strong> Black: a free slot, no long tile in it. White outline: an occupied slot.</p>
<h2>Case A: two slots are free</h2><p>The tile stands under one slot and goes to the other. The slot above it stays free.</p><img src="img/two-A1R.svg">
<h2>Case B: one slot is free, the opposite one is occupied</h2><p>The tile stands under the occupied slot and goes to the free one. The tile above it stays there.</p><img src="img/two-B1R.svg">
"""

if __name__ == "__main__":
    os.makedirs(G.OUT, exist_ok=True)
    for num, place in (("1", "S"), ("2", "W")):
        for k in (0, 1):
            for both in (True, False):
                fig(f"two-{'A' if both else 'B'}{num}{'RL'[k]}", place, k, both)
    open(os.path.join(OUT, "two.html"), "w").write(TEXT)      # the two standing pictures with their text, for the chat
