"""Boaz's stuck cube of 2026-12-22 (step 2: a tile flat on yellow, one standing under an empty place) as pictures to
explain how to finish it: Picture 4 twice, each time with the empty place in front (he asked why he should look at a
side with no empty place, as Picture 2 wants). Checks the moves on the model, writes OUTDIR/tile1.svg and tile2.svg.
Colours are his; which of red / blue stands in the two left-of-centre places not in the photo is a guess.
    python3 tools/bandaged-5x5/step2_photo_case.py OUTDIR     # then a screenshot of them for the chat
Design tool; run from anywhere."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1])
sys.argv = sys.argv[:1]
sys.path.insert(0, HERE)
import step2_photo_cube as P  # noqa: E402  (chdirs to the guide folder)
import figures as G  # noqa: E402
M = P.M

# in the page's frame (blue front, red right, green back): the photo's front is B, its right face L
TILES = ["B12 B22 green", "B44 B54 orange", "L14 L24 orange", "F14 F24 red", "F12 F22 blue",
         "R12 R22 red", "R14 R24 green", "U21 U22 blue"]
long_ = {x for t in M.EDGE_TILES for x in t}
show = lambda hp: hp in G.YELLOW_LAYER or hp in long_  # noqa: E731


def ups(s):
    return sum(1 for v in M.tile_places(s).values() if v)


def play(s, seq):
    assert M.legal(seq, s, M.BARS), seq
    return M.run(seq, s)


def empty_front(s):
    """The empty places on the side in front, as the cube is held."""
    loc = M.where(s)
    full = {frozenset((loc[p], loc[q])) for p, q in M.EDGE_TILES}
    return [(p, q) for p, q in M.EDGE_TILES if frozenset((p, q)) not in full and p[2] == q[2] == 2]


def picture(name, panels, label):
    f = G.Fig(0, 0, label)
    y, s_ = 0, 30
    for s, tile, head, sub in panels:
        f.text(0, y, head, 25, True)
        f.text(0, y + 28, sub, 19, cls="muted")
        G.cube(f, s, 0, y + 215, s_, track=[M.where(s)[p] for p in tile], show=show, target=empty_front(s))
        y += 440
    y0, y1 = G._bbox(f.p)[1::2]
    w = 320                                    # the centred captions are wider than the cubes
    f.w, f.h = 2 * w, y1 - y0 + 50
    f.p = [f'<g transform="translate({w},{25 - y0:.0f})">'] + f.p + ["</g>"]
    G.OUT = OUT
    f.save(name)


home = P.build(TILES)                          # blue in front
photo = M.run("y2", home)                      # green in front, as in the photo
a0 = M.run("y", photo)                         # orange in front
a1 = play(a0, "Dw")
a2 = play(a1, "l' Dw2 l Dw2 l")
b0 = M.run("y'", a2)                           # green in front again
b1 = play(b0, "Dw'")
b2 = play(b1, "r Dw2 r' Dw2 r'")
assert [ups(s) for s in (home, M.run("y", a2), M.run("y2", b2))] == [6, 7, 8]
assert all(P.T.yellow_ok(s) for s in (home, M.run("y", a2), M.run("y2", b2)))


def tile_at(s, w):
    """The long tile whose wing is at w."""
    return next(t for t in M.EDGE_TILES if M.where(s)[t[0]] == w)


one, two = tile_at(a1, (1, -2, 2)), tile_at(b1, (-1, -2, 2))
picture("tile1.svg", [
    (a0, one, "1. Orange in front", "The empty place (cyan) is in front, left of centre."),
    (a1, one, "2. Dw", "The orange tile now stands in front: Picture 4."),
    (a2, one, "3. l' Dw2 l Dw2 l", "Orange is up: 7 tiles.")], "The first tile")
picture("tile2.svg", [
    (b0, two, "4. Green in front", "The empty place (cyan) is in front, right of centre."),
    (b1, two, "5. Dw'", "The blue tile now stands in front: Picture 4 again."),
    (b2, two, "6. r Dw2 r' Dw2 r'", "Blue is up: all 8 tiles.")], "The second tile")
