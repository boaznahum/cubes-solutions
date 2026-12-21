"""Boaz's cube (step2_photo_cube.TILES), step 2 step by step as the page leads (dry run,
2026-12-21): for each step, the cube as he holds it before the moves, with the moved tile in
orange and red outlines where a tile would block the moves (left, back and bottom as shadow
faces), the moves, and the cube after.
Usage: python3 step2_photo_steps.py OUTDIR   (writes step1.svg ... step4.svg)
Design tool of the step 2 session (2026-12-21); run from anywhere."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.abspath(sys.argv[1])
sys.argv = sys.argv[:1]
sys.path.insert(0, HERE)
import step2_photo_cube as P            # chdirs to the guide folder
import figures as G
M, T = P.M, P.T

# (turn the cube / Dw first, the picture's moves, cells of the tile it moves after the first turns, title)
STEPS = [
    ("", "Fw' d Fw", "F42 F52", "1. Blocked everywhere: move the standing tile aside"),
    ("Dw'", "Fw' d' Fw", "D12 D22", "2. Dw', then the flat-on-white picture"),
    ("Dw", "Fw d' Fw'", "R44 R45", "3. Dw, then lying at the back of the right face"),
    ("y' Dw'", "l' Dw2 l Dw2 l", "F44 F54", "4. Orange face in front, Dw', then the standing picture"),
]
show = lambda hp: hp in G.STEP2_SHOW  # noqa: E731

st = P.build(P.TILES)
for k, (pre, seq, cells, title) in enumerate(STEPS, 1):
    s = M.run(pre, st) if pre else st
    loc = M.where(s)
    a_, b_ = (P.pos(c) for c in cells.split())
    own = next(t for t in M.EDGE_TILES if {loc[t[0]], loc[t[1]]} == {a_, b_})
    blk = M.step2_blockers(s, seq, own_tile=own)
    assert M.legal(seq, s, M.BARS), title
    after = M.run(seq, s)
    up0 = len([v for v in M.tile_places(s).values() if v])
    up1 = len([v for v in M.tile_places(after).values() if v])
    w, h, sc = 860, 400, 15
    f = G.Fig(w, h, f"{title}: {pre} {seq}")
    f.text(w / 2, 24, title, 17, True)
    G.cube(f, s, 330, 165, sc, track=[loc[x] for x in own], show=show, blk=blk, shadows=True)
    f.text(600, 150, seq, 17, True, mono=True)
    f.arrow(555, 170, 645)
    la = M.where(after)
    G.cube(f, after, 760, 165, sc, track=[la[x] for x in own], show=show)
    f.text(760, 280, f"tiles up: {up0} \u2192 {up1}", 14, cls="muted")
    f.text(w / 2, h - 12, "Red outline: a tile lying so would block the moves. All clear here. Left, back and bottom: shadow faces, seen through the cube.", 12, cls="muted")
    with open(os.path.join(OUTDIR, f"step{k}.svg"), "w") as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{f.label}">{G.STYLE}'
                 + "\n".join(f.p) + "</svg>\n")
    h_ = pre.split()[0] if pre.startswith("y") else ""
    st = M.run(T.inv(h_), after) if h_ else after
    print(k, pre, seq, "blockers", len(blk), "up", up0, "->", up1)
