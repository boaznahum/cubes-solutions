"""Boaz's stuck cube of 2026-12-22 (step 2) as a picture to explain the case: held as in his photo (green in
front), the same cube turned so red is in front (now it looks like Picture 2, right of centre), and after r'.
Colours are his; which of red / blue stands in the two left-of-centre places not in the photo is a guess.
    python3 tools/bandaged-5x5/step2_photo_case.py OUT.svg     # then a screenshot of it for the chat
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
MOVE = "r'"

st = P.build(TILES)
photo, red = M.run("y2", st), M.run("y", st)
after = M.run(MOVE, red)
assert M.legal(MOVE, red, M.BARS) and P.T.yellow_ok(st) and P.T.yellow_ok(M.run("y'", after))
own = [x for t in M.EDGE_TILES if M.where(red)[t[0]] != M.where(after)[t[0]] for x in t]
assert len(own) == 4
long_ = {x for t in M.EDGE_TILES for x in t}
show = lambda hp: hp in G.YELLOW_LAYER or hp in long_  # noqa: E731


BEHIND = [t for t in M.EDGE_TILES if t[0] == (1, 2, -2)]     # the back place behind the front-right one
G.SHADOW_D = 4.2
f = G.Fig(0, 0, "The case: as in the photo, turned so red is in front, and after r'.")
S = 30
y = 0
for i, (s, only, head, sub) in enumerate([
        (photo, (), "1. Your photo: green in front", "The blue tile lies on yellow, its end at the right edge."),
        (red, ("back",), "2. Turn the whole cube: red in front",
         "Now blue's end is at the back edge. Cyan: the empty place behind."),
        (after, ("bottom",), f"3. After {MOVE}", "Blue is up, in front. Green dropped flat onto white.")]):
    f.text(0, y, head, 25, True)
    f.text(0, y + 28, sub, 19, cls="muted")
    drop = 300 if i == 1 else 215            # room for the back face under the caption
    G.cube(f, s, 0, y + drop, S, track=[M.where(s)[p] for p in own], show=show, shadows=bool(only), only=only or None,
           target=BEHIND if i == 1 else ())
    y += drop + 245
x0, y0, x1, y1 = G._bbox(f.p)
w = 320                                    # the centred captions are wider than the cubes
f.w, f.h = 2 * w, y1 - y0 + 50
f.p = [f'<g transform="translate({w},{25 - y0:.0f})">'] + f.p + ["</g>"]
G.OUT = os.path.dirname(OUT)
f.save(os.path.basename(OUT))
