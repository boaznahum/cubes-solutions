"""Draw the pictures for the Void Cube page into img/*.svg, from model.py states.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.
Views are from the front, right and above (U, F and R faces). The centres are
holes. Pieces that moved get a thick outline; the two swapped corners, the
piece pair the reader tracks, are outlined in orange.
"""
import math
import os

import model

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ln{stroke:#1f1f1c}.ink{fill:#1f1f1c}.muted{fill:#6b6a64}.body{fill:#26262a}.hole{fill:#fbfaf7;stroke:#1f1f1c}
.hot{stroke:#1f1f1c;fill:none}.outw{stroke:#ffffff;fill:none}.track{stroke:#f08a24;fill:none}.arrow{stroke:#1f62c8;fill:none}.head{fill:#1f62c8}
.no{stroke:#c0392b}.nofill{fill:#c0392b}.yes{fill:#2f8a4f}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){
.ln{stroke:#1f1f1c}.ink{fill:#ecebe6}.muted{fill:#a6a49b}.body{fill:#0d0d0f}.hole{fill:#1b1b19;stroke:#6b6a64}
.hot{stroke:#ecebe6}.arrow{stroke:#8fb6f0}.head{fill:#8fb6f0}.no{stroke:#ff7b6b}.nofill{fill:#ff7b6b}.yes{fill:#6fd394}}
</style>"""
# Home face -> colour, as in cubesolve and the beginner guide: U yellow, D white, F blue, B green, R red, L orange.
COL = {(0, 1, 0): "#f2d21b", (0, -1, 0): "#f4f4f0", (0, 0, 1): "#2f7fd0", (0, 0, -1): "#2fa35f",
       (1, 0, 0): "#d8312c", (-1, 0, 0): "#f08236"}
VIEW = [(0, 1, 0), (0, 0, 1), (1, 0, 0)]          # U, F, R
C30, S30 = math.cos(math.radians(30)), 0.5


class Fig:
    def __init__(self, w, h, label):
        self.w, self.h, self.label, self.p = w, h, label, []

    def text(self, x, y, s, size=16, bold=False, cls="ink", anchor="middle"):
        b = ' font-weight="600"' if bold else ""
        self.p.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{b} class="{cls}" '
                      f'text-anchor="{anchor}">{s}</text>')

    def save(self, name):
        with open(os.path.join(OUT, name), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                    f'aria-label="{self.label}">{STYLE}' + "\n".join(self.p) + "</svg>\n")
        print("wrote img/" + name)


def proj(v, ox, oy, s):
    x, y, z = v
    return ox + (x - z) * C30 * s, oy + ((x + z) * S30 - y) * s


def pts(vs, ox, oy, s):
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in (proj(v, ox, oy, s) for v in vs))


def quad(c, u, v, d):
    return [tuple(c[i] + a * u[i] * d + b * v[i] * d for i in range(3)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def axes(n):
    return [tuple(1 if k == j else 0 for k in range(3)) for j in range(3) if n[j] == 0]


def cube(f, st, ox, oy, s=34, hot=(), track=(), grey=(), out=(), tag=False):
    """Draw the cube: U, F, R faces. hot = positions to outline thick; track = orange outline;
    out = black-and-white outline (the edge an insert pushes out).
    tag: give each sticker a data-k attribute (sticker_key), so the animation player can recolour it."""
    for n in VIEW:
        u, v = axes(n)
        face_c = tuple(1.5 * k for k in n)
        f.p.append(f'<polygon points="{pts(quad(face_c, u, v, 1.5), ox, oy, s)}" class="body"/>')
        ax = [i for i in range(3) if n[i]][0]
        for p in model.PIECES + [n]:
            if p[ax] != n[ax]:
                continue
            c = tuple(p[i] + 0.5 * n[i] for i in range(3))
            q = pts(quad(c, u, v, 0.43), ox, oy, s)
            if p == n:          # the centre: a hole
                f.p.append(f'<polygon points="{q}" class="hole" stroke-width="1.2"/>')
                continue
            if st[p][0] in grey:
                f.p.append(f'<polygon points="{q}" fill="#c9c7c0" class="ln" stroke-width="1"/>')
                continue
            col = COL[model.sticker(st, p, n)]
            k = f' data-k="{sticker_key(p, n)}"' if tag else ""
            f.p.append(f'<polygon{k} points="{q}" fill="{col}" class="ln" stroke-width="1"/>')
    # outlines on top, so neighbours don't cover them
    outlines(f, ox, oy, s, [(p, "hot", 4) for p in hot] + [(p, "ln", 9) for p in track] + [(p, "track", 4.5) for p in track]
             + [(p, "ln", 9) for p in out] + [(p, "outw", 4.5) for p in out])


def sticker_key(p, n):
    """A name for the sticker at position p facing n, e.g. '1,1,0:0,1,0'."""
    return ",".join(map(str, p)) + ":" + ",".join(map(str, n))


def outlines(f, ox, oy, s, items):
    """Outline pieces: items = (position, class, width)."""
    for p, cls, w in items:
        for n in VIEW:
            ax = [i for i in range(3) if n[i]][0]
            if p[ax] != n[ax]:
                continue
            u, v = axes(n)
            c = tuple(p[i] + 0.5 * n[i] for i in range(3))
            f.p.append(f'<polygon points="{pts(quad(c, u, v, 0.45), ox, oy, s)}" class="{cls}" fill="none" '
                       f'stroke-width="{w}" stroke-linejoin="round"/>')


def arrow3d(f, path, ox, oy, s, cls="arrow", head="head", w=6):
    xy = [proj(v, ox, oy, s) for v in path]
    d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in xy[:-1])
    (x0, y0), (x1, y1) = xy[-2], xy[-1]
    ang = math.atan2(y1 - y0, x1 - x0)
    bx, by = x1 - 14 * math.cos(ang), y1 - 14 * math.sin(ang)
    d += f" L{bx:.1f},{by:.1f}"
    f.p.append(f'<path d="{d}" class="{cls}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
    l, r = ang + 2.6, ang - 2.6
    f.p.append(f'<path d="M{x1:.1f},{y1:.1f} L{x1 + 18*math.cos(l):.1f},{y1 + 18*math.sin(l):.1f} '
               f'L{x1 + 18*math.cos(r):.1f},{y1 + 18*math.sin(r):.1f} Z" class="{head}"/>')


PURPLE, EDGE = "#8f35e6", "#ffffff"   # the arrows that show where a piece goes, as in the apps; orange is only for outlines


def travel_arrow(f, a, c, b, ox, oy, s, both=False):
    """A purple arrow (white edge) showing where a piece goes: a curve from point a, bending
    towards c, to point b (cube coordinates; a 3D quadratic curve projects to a 2D one).
    Unlike the blue move arrows, it shows a piece's path, not a layer's turn.
    both: heads at both ends (two pieces that swap)."""
    (x0, y0), (cx, cy), (x1, y1) = (proj(v, ox, oy, s) for v in (a, c, b))
    hl = 0.5 * s                                   # head length, in step with the picture

    def head(xe, ye, xc, yc):                       # the tip at (xe, ye), coming from (xc, yc)
        ang = math.atan2(ye - yc, xe - xc)
        l, r = ang + 2.55, ang - 2.55
        return (xe - 0.75 * hl * math.cos(ang), ye - 0.75 * hl * math.sin(ang),
                f'M{xe:.1f},{ye:.1f} L{xe + hl*math.cos(l):.1f},{ye + hl*math.sin(l):.1f} '
                f'L{xe + hl*math.cos(r):.1f},{ye + hl*math.sin(r):.1f} Z')
    x1b, y1b, h1 = head(x1, y1, cx, cy)
    heads = [h1]
    if both:
        x0, y0, h0 = head(x0, y0, cx, cy)
        heads.append(h0)
    d = f"M{x0:.1f},{y0:.1f} Q{cx:.1f},{cy:.1f} {x1b:.1f},{y1b:.1f}"
    w = 0.19 * s
    f.p.append(f'<path d="{d}" fill="none" stroke="{EDGE}" stroke-width="{w + 4:.1f}" stroke-linecap="round"/>')
    for h in heads:
        f.p.append(f'<path d="{h}" fill="{EDGE}" stroke="{EDGE}" stroke-width="4" stroke-linejoin="round"/>')
    f.p.append(f'<path d="{d}" fill="none" stroke="{PURPLE}" stroke-width="{w:.1f}" stroke-linecap="round"/>')
    for h in heads:
        f.p.append(f'<path d="{h}" fill="{PURPLE}"/>')


def edge_travel(f, st, edge, seq, ox, oy, s):
    """The arrow for the edge an insert puts in: from its top sticker to the front sticker of the
    slot where the model puts it after seq."""
    after = model.run(seq, st)
    q = next(q for q in model.PIECES if after[q][0] == st[edge][0])
    assert q[1] == 0 and q[2] == 1 and edge[1] == 1, (edge, q)   # a top edge into a front slot
    a = (edge[0], 1.5, edge[2])
    b = (q[0], 0.1, 1.5)
    c = (q[0] * 1.15, 1.75, 1.75)                   # bend over the top front edge, above the slot
    travel_arrow(f, a, c, b, ox, oy, s)
    return q


def swap_arrow(f, st, a, b, ox, oy, s):
    """Two corners that swap: an arrow with two heads between their top stickers, bending back
    over the hole. Checked: each one's home is the other's place."""
    assert st[a][0] == b and st[b][0] == a
    pa, pb = (a[0], 1.5, a[2]), (b[0], 1.5, b[2])
    c = ((a[0] + b[0]) / 2, 1.5, (a[2] + b[2]) / 2 - 2.2)
    travel_arrow(f, pa, c, pb, ox, oy, s, both=True)


O = 1.75   # just off the faces, so arrows sit in front of the stickers
E_PATH = [(-1.3, 0, O), (1.5, 0, O), (O, 0, 1.5), (O, 0, -1.3)]      # front -> right
M_PATH = [(-0.02, 1.3, O), (-0.02, -1.3, O)]                           # front of M goes down


def changed(a, b):
    return {p for p in model.PIECES if a[p] != b[p]}


def fig_problem():
    f = Fig(420, 330, "A Void Cube from the front, right and above. Everything is solved except the two "
                      "front top corners, which have swapped places; they are outlined in orange, with a two-headed purple arrow between them")
    st = model.parity_case()
    cube(f, st, 210, 165, 44, track=(model.UFL, model.UFR))
    swap_arrow(f, st, model.UFL, model.UFR, 210, 165, 44)
    f.save("problem.svg")


def fig_e_move():
    s = 46
    st = dict(model.SOLVED)
    after = model.run("E")
    f = Fig(472, 400, "The E move on a solved Void Cube: the middle layer turns, the arrow shows its front "
                      "going to the right and on round the right face. Top and bottom layers stay")
    f.text(236, 34, "E: the middle layer, turned like D", 20, True)
    cube(f, st, 282, 200, s)
    arrow3d(f, E_PATH, 282, 200, s)
    for y, t in ((1, "top: stays"), (0, "middle: turns"), (-1, "bottom: stays")):
        x, yy = proj((-1.5, y, 1.5), 282, 200, s)
        f.text(x - 14, yy + 6, t, 19, t.startswith("middle"), anchor="end")
    f.text(236, 375, "front of the middle goes to the right", 16, cls="muted")
    f.save("e-move.svg")
    f = Fig(450, 400, "After E: the front middle row shows orange, which came from the left, and the right "
                      "middle row shows blue, which came from the front. Top and bottom unchanged")
    f.text(225, 34, "after E", 20, True)
    cube(f, after, 225, 200, s, hot=changed(st, after))
    f.text(225, 375, "front middle row now orange: it came from the left", 16, cls="muted")
    f.save("e-after.svg")


def cell(i, n, cols, h):
    """Centre x and top y of picture i of n, laid out cols to a row in cells 300 wide and h high.
    A short last row is centred."""
    row = i // cols
    in_row = min(cols, n - row * cols)
    return 150 + 300 * (i % cols) + 150 * (cols - in_row), h * row


def rows(n, cols):
    return -(-n // cols)


def right_arrow(f, x, y):
    """A short arrow pointing right, centred on x (between two pictures in a row)."""
    f.p.append(f'<path d="M{x-22},{y} L{x+12},{y}" class="arrow" stroke-width="5"/>'
               f'<path d="M{x+24},{y} L{x+8},{y-10} L{x+8},{y+10} Z" class="head"/>')


def fig_choices(cols, name):
    h = 330
    f = Fig(300 * cols, h * rows(3, cols), "Three other moves, each done on a solved cube. E prime: the middle "
                      "goes the other way; also fine. E2: a half turn; it does not fix the parity. M: the vertical "
                      "middle layer; it moves bottom pieces, so the page uses E")
    s = 30
    items = [("E'", "also fine: front goes left", "yes", "✓", list(reversed(E_PATH))),
             ("E2", "no: a half turn keeps the parity", "nofill", "✗", E_PATH),
             ("M", "not this: it moves the bottom", "nofill", "✗", M_PATH)]
    for i, (mv, note, cls, mark, path) in enumerate(items):
        x, y = cell(i, 3, cols, h)
        after = model.run(mv)
        f.text(x, y + 34, f"{mark} {mv}", 22, True, cls)
        cube(f, after, x, y + 170, s, hot=changed(model.SOLVED, after))
        arrow3d(f, path, x, y + 170, s, w=4)
        if mv == "E2":
            hx, hy = proj(path[-1], x, y + 170, s)
            f.text(hx + 8, hy - 16, "×2", 20, True)
        f.text(x, y + 300, note, 15)
    f.save(name)


def fig_example(cols, name):
    h = 340
    f = Fig(300 * cols, h * rows(3, cols), "The fix on the parity case. 1: two front top corners swapped. "
                      "2: after E, only the four middle edges moved; top and bottom unchanged. 3: after "
                      "re-solving the middle, the top layer is mixed up but is a normal last-layer case")
    p0, p1, p2 = model.check_fix_quiet()
    s = 32
    for i, (st, title, sub, hot, track) in enumerate([
            (p0, "1. the parity case", "two corners swapped", (), (model.UFL, model.UFR)),
            (p1, "2. after E", "only the middle moved", changed(p0, p1), ()),
            (p2, "3. middle re-solved", "a normal last layer", changed(p1, p2), ())]):
        x, y = cell(i, 3, cols, h)
        f.text(x, y + 34, title, 19, True)
        f.text(x, y + 56, sub, 14, cls="muted")
        cube(f, st, x, y + 190, s, hot=hot, track=track)
        if track:
            swap_arrow(f, st, *track, x, y + 190, s)
        if i and i % cols:                       # an arrow from the picture before, in the same row
            right_arrow(f, x - 150, y + 190)
    f.save(name)


def fig_fix_steps(cols, name, big=False):
    """The fix, step by step: the five inserts after E, each as the reader holds the cube.
    cols = pictures per row (2 for phones, 3 for wide screens)."""
    p1 = model.run("E", model.parity_case())
    steps, end = model.fix_steps(p1)
    f = Fig(300 * cols, 310 * (6 // cols) + 10, "Re-solving the middle layer after E, in five inserts. In each picture the edge to put "
                      "in is outlined in orange and the edge it pushes out is outlined in white; that edge is the "
                      "orange one in the next picture; a purple arrow runs from the orange edge to the slot it goes into. 1: a yellow edge goes into the front right slot. "
                      "2: U2, then the left insert. 3: y2, then the right insert. 4: U2, then the left insert. "
                      "5: y2, then the right insert. 6: the middle layer is done and the yellow edge from "
                      "picture 1 is back on top")
    s = 34
    names = {model.RIGHT: "right", model.LEFT: "left"}
    turn = {1: "y", 2: "y2", 3: "y'"}
    uturn = {1: "U", 2: "U2", 3: "U'"}
    first = steps[0][0][model.TOP_EDGES["F"]][0]           # the yellow edge put in first
    frames = []
    for i, (held, k, u, alg, placed) in enumerate(steps):
        if placed is None:
            edge = model.TOP_EDGES["F"]
            title = "1. lift one out"
        else:
            edge = next(p for p in model.PIECES if p[1] == 1 and model.kind(p) == "edge"
                        and not model.yellow_edge(held, p))
            pre = [t for t in (turn.get(k % 4), uturn.get(u)) if t]
            title = f"{i + 1}. " + ", ".join(pre + [f"then {names[alg]}" if pre else names[alg]])
        slot = (1, 0, 1) if alg == model.RIGHT else (-1, 0, 1)
        seq = " ".join(t for t in (uturn.get(u), alg) if t)
        frames.append((held, title, alg, (slot,), (edge,), seq))
    yellow = next(p for p in model.PIECES if end[p][0] == first)
    frames.append((end, "6. middle done", "the yellow edge is back on top", (), (yellow,), None))
    for i, (st, title, sub, hot, track, seq) in enumerate(frames):
        x, y = 150 + 300 * (i % cols), 40 + 310 * (i // cols)
        f.text(x, y, title, 22 if big else 19, True)
        f.text(x, y + 26 if big else y + 22, sub, 20 if big else 14, cls="ink" if big else "muted")
        cube(f, st, x, y + 150, s, out=hot, track=track)
        if seq:                                  # purple arrow: where the orange edge goes
            assert edge_travel(f, st, track[0], seq, x, y + 150, s) == hot[0]
    f.save(name)


def inverse(seq):
    inv = {"": "'", "'": "", "2": "2"}
    return " ".join(m[0] + inv[m[1:]] for m in reversed(seq.split()))


def fig_ruwix(cols, name):
    h = 340
    f = Fig(300 * cols, h * rows(3, cols), "Ruwix's algorithm. First: the M move, the vertical middle layer "
                      "turned like L, front going down. Then: the parity case, two front top corners swapped. "
                      "Last: after M U M U' M' U' M' U2 M U', the bottom two layers are as before and the top "
                      "layer is a normal last-layer case")
    s = 32
    p0 = model.parity_case()
    p1 = model.run(model.RUWIX, p0)
    frames = [("M: middle layer, like L", "front goes down", model.SOLVED, (), ()),
              ("1. the parity case", "two corners swapped", p0, (), (model.UFL, model.UFR)),
              ("2. after the algorithm", "a normal last layer", p1, changed(p0, p1), ())]
    for i, (title, sub, st, hot, track) in enumerate(frames):
        x, y = cell(i, 3, cols, h)
        f.text(x, y + 34, title, 19, True)
        f.text(x, y + 56, sub, 14, cls="muted")
        cube(f, st, x, y + 190, s, hot=hot, track=track)
        if track:
            swap_arrow(f, st, *track, x, y + 190, s)
        if i == 0:
            arrow3d(f, M_PATH, x, y + 190, s)
        if i == 2:
            if i % cols:                         # in the same row as the parity case: arrow, moves under it
                right_arrow(f, x - 150, y + 190)
                f.text(x - 150, y + 320, "M U M U' M' U' M' U2 M U'", 17, True)
            else:                                # on its own row: the moves under the picture
                f.text(x, y + 320, "M U M U' M' U' M' U2 M U'", 17, True)
    f.save(name)


def cheat_pair(name, label, before, after, moves, after_word, hot):
    """The cheat sheet's before -> after for a one-third-page card: the parity case,
    an arrow with the moves on it, and the result, in type big enough to read when
    printed (the 3-frame pictures printed their words at about 3 pt)."""
    f = Fig(600, 290 if len(moves) < 4 else 330, label)
    s = 30
    f.text(150, 40, "two corners", 30, True)
    f.text(150, 74, "swapped", 30, True)
    cube(f, before, 150, 190, s, track=(model.UFL, model.UFR))
    swap_arrow(f, before, model.UFL, model.UFR, 150, 190, s)
    f.text(450, 40, after_word[0], 30, True)
    f.text(450, 74, after_word[1], 30, True)
    cube(f, after, 450, 190, s, hot=hot)
    right_arrow(f, 300, 190)
    if len(moves) < 4:                      # short: on the arrow
        f.text(300, 170, moves, 34, True)
    else:                                   # too long for the gap: right under the arrow, across the card
        f.text(300, 318, moves, 30, True)
    f.save(name)


def fig_cheat():
    p0, p1, p2 = model.check_fix_quiet()
    cheat_pair("cheat-fix.svg", "The parity case, two front top corners swapped; after E only the middle layer moved",
               p0, p1, "E", ("only the", "middle moved"), changed(p0, p1))
    q1 = model.run(model.RUWIX, p0)
    cheat_pair("cheat-ruwix.svg", "The parity case, two front top corners swapped; after M U M U' M' U' M' U2 M U', "
               "a normal last layer", p0, q1, model.RUWIX, ("a normal", "last layer"), changed(p0, q1))


def fig_icon():
    f = Fig(64, 64, "Void Cube")
    st = dict(model.SOLVED)
    for n in VIEW:
        u, v = axes(n)
        f.p.append(f'<polygon points="{pts(quad(tuple(1.5*k for k in n), u, v, 1.5), 32, 32, 10.5)}" fill="#26262a"/>')
        ax = [i for i in range(3) if n[i]][0]
        for p in model.PIECES:
            if p[ax] == n[ax]:
                c = tuple(p[i] + 0.5 * n[i] for i in range(3))
                f.p.append(f'<polygon points="{pts(quad(c, u, v, 0.42), 32, 32, 10.5)}" '
                           f'fill="{COL[model.sticker(st, p, n)]}"/>')
    with open(os.path.join(OUT, "icon.svg"), "w") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Void Cube">\n'
                 + "\n".join(f.p) + "\n</svg>\n")
    print("wrote img/icon.svg")


# ---------------------------------------------------------------- animations (anim.js)

def layer_path(axis, at, forward):
    """An arrow along a layer of the cube, on the two side faces you see.
    axis 1 (a horizontal layer at height `at`): forward = its front goes to the right (like D, E).
    axis 0 (a vertical layer at x = `at`): forward = its front goes up (like R)."""
    if axis == 1:
        p = [(-1.3, at, O), (1.5, at, O), (O, at, 1.5), (O, at, -1.3)]
    else:
        p = [(at, -1.3, O), (at, 1.5, O), (at, O, 1.5), (at, O, -1.3)]
    return p if forward else list(reversed(p))


def move_path(mv):
    """The arrow's path for one move (or a whole-cube turn y), in cube coordinates."""
    face, suf = mv[0], mv[1:]
    prime = suf == "'"
    if face in "UDEy":
        at = {"U": 1, "D": -1, "E": 0, "y": 0}[face]
        forward = face in "DE"                    # D and E: the front goes right; U and y: left
        return layer_path(1, at, forward != prime)
    if face in "RLM":
        at = {"R": 1, "L": -1, "M": 0}[face]
        forward = face == "R"                     # R: the front goes up; L and M: down
        return layer_path(0, at, forward != prime)
    if face == "F":                               # a ring on the front face, clockwise as you look at it
        ts = [math.radians(-60 + 280 * i / 30) for i in range(31)]
        path = [(1.0 * math.sin(t), 1.0 * math.cos(t), O) for t in ts]
        return path[::-1] if prime else path
    raise ValueError(mv)


def move_arrow(f, mv, ox, oy, s):
    """The arrow for one move (or a whole-cube turn y) on the picture."""
    face, suf = mv[0], mv[1:]
    path = move_path(mv)
    w = 9 if face == "y" else 6                   # the whole cube: a thicker arrow
    arrow3d(f, path, ox, oy, s, w=w)
    if suf == "2":                                # the label sits past the arrowhead, off the cube
        hx, hy = proj(path[-1], ox, oy, s)
        left = hx < ox
        f.text(hx - 12 if left else hx + 12, hy + 7, "×2", 20, True, anchor="end" if left else "start")


def check_arrows():
    """Each arrow points the way its move turns: a piece on the front face where the arrow
    crosses it moves along the arrow."""
    import itertools
    for face, suf in itertools.product("UDERLMF", ["", "'"]):
        mv = face + suf
        path = move_path(mv)
        front = [q for q in path if q[2] == O]
        st = model.run(mv)
        n = 0
        for a, b in zip(front, front[1:]):                           # every piece the arrow crosses
            for t in [k / 20 for k in range(20)]:
                x, y = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
                p = (round(x), round(y), 1)
                if p not in model.PIECES or abs(x - p[0]) > 0.35 or abs(y - p[1]) > 0.35:
                    continue
                q = next(q for q in model.PIECES if st[q][0] == p)   # where the piece from p went
                d = tuple(v - u for u, v in zip(a, b))
                along = sum(di * (qi - pi) for di, qi, pi in zip(d, q, p))
                assert along >= 0, mv            # never against the arrow (a corner turns onto the side: 0)
                n += along > 0
        assert n, mv
    print("ok  every move arrow points the way the model turns")


def apply(st, mv):
    """One move on a model state; y = turn the whole cube like U."""
    if mv[0] == "y":
        for _ in range({"": 1, "2": 2, "'": 3}[mv[1:]]):
            st = model.whole(st, model.Y)
        return st
    return model.run(mv, st)


VISIBLE = [(p, n) for n in VIEW for p in model.PIECES if p[[i for i in range(3) if n[i]][0]] == n[[i for i in range(3) if n[i]][0]]]


def anim_data(start, rounds, label, track=None):
    """A player's data. rounds: (title, caption, moves); track(round index, state) -> positions
    to outline in orange. The base picture has every sticker tagged and every outline and arrow
    hidden; each step gives the sticker colours after the move and what to outline."""
    w, h, s, ox, oy = 360, 330, 46, 180, 172
    f = Fig(w, h, label)
    cube(f, start, ox, oy, s, tag=True)
    shown = sorted({p for p, n in VISIBLE})
    for p in shown:
        f.p.append(f'<g data-hot="{p}" style="display:none">')
        outlines(f, ox, oy, s, [(p, "hot", 4)])
        f.p.append(f'</g><g data-trk="{p}" style="display:none">')
        outlines(f, ox, oy, s, [(p, "ln", 9), (p, "track", 4.5)])
        f.p.append("</g>")
    for mv in sorted({m for _, _, ms in rounds for m in ms}):
        f.p.append(f'<g data-mv="{mv}" style="display:none">')
        move_arrow(f, mv, ox, oy, s)
        f.p.append("</g>")
    keys = [sticker_key(p, n) for p, n in VISIBLE]

    def frame(st, prev, mv, r):
        trk = [str(p) for p in (track(r, st) if track else ())]
        hot = [] if (prev is None or mv[0] == "y") else [str(p) for p in changed(prev, st) if str(p) not in trk]
        return {"c": [COL[model.sticker(st, p, n)] for p, n in VISIBLE], "hot": hot, "trk": trk}

    st, steps = start, []
    for r, (_, _, moves) in enumerate(rounds):
        for mv in moves:
            nxt = apply(st, mv)
            steps.append(dict(frame(nxt, st, mv, r), t=mv, g=r, a=mv))
            st = nxt
    base = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" '
            f'aria-label="{label}">{STYLE}' + "\n".join(f.p) + "</svg>")
    data = {"base": base, "keys": keys, "dur": 900, "start": frame(start, None, "", 0),
            "groups": [{"label": t, "cap": c, "moves": [[m, False] for m in ms]} for t, c, ms in rounds],
            "steps": steps}
    return data, st


def fix_rounds():
    """The fix as rounds of moves: E, then the five inserts of the insert-by-insert picture."""
    p0 = model.parity_case()
    steps, end = model.fix_steps(model.run("E", p0))
    turn = {1: "y", 2: "y2", 3: "y'"}
    uturn = {1: "U", 2: "U2", 3: "U'"}
    names = {model.RIGHT: "right insert", model.LEFT: "left insert"}
    rounds = [("E", "the middle layer turned: the parity is gone, the middle edges are one slot along.", ["E"])]
    placed = []                                    # the home of the edge each round puts in
    for i, (held, k, u, alg, pl) in enumerate(steps):
        pre = [m for m in (turn.get(k % 4), uturn.get(u)) if m]
        moves = pre + alg.split()
        title = ("1. lift one out" if pl is None else f"{i + 1}. {names[alg]}")
        cap = ("a yellow edge went in, a middle edge came up." if pl is None
               else ("its slot's edge came up: put it in next." if i < len(steps) - 1
                     else "the middle layer is done; a yellow edge is back on top. Now Steps 4 to 6."))
        rounds.append((title, cap, moves))
        st = held
        for m in [m for m in (uturn.get(u),) if m]:
            st = model.run(m, st)
        placed.append(st[model.TOP_EDGES["F"]][0])
    return p0, rounds, placed, end


def animations():
    """Write anim.js: the fix (E and the five inserts) and Ruwix's sequence, from the model."""
    import json
    out = {}
    p0, rounds, placed, end = fix_rounds()

    def track(r, st):
        if r == 0:                                  # round E: the two swapped corners (E doesn't move them)
            return [p for p in model.PIECES if st[p][0] in (model.UFL, model.UFR)]
        home = placed[r - 1]                        # the edge this round puts in
        return [p for p in model.PIECES if st[p][0] == home]
    out["fix"], last = anim_data(p0, rounds, "Animation of the fix: E, then the middle layer insert by insert",
                                 track)
    assert last == end and model.two_layers_done(last)
    m = next(m for m in (model.I, model.Y, model.mul(model.Y, model.Y), model.transpose(model.Y))
             if all(model.whole(last, m)[q] == (q, model.I) for q in model.MIDDLE + model.BOTTOM))
    assert model.ll_group_ok(model.whole(last, m))
    out["ruwix"], last = anim_data(model.parity_case(),
                                   [(model.RUWIX, "the bottom two layers are as before; the top is a normal "
                                     "last layer. Now Steps 4 to 6.", model.RUWIX.split())],
                                   "Animation of Ruwix's sequence on the parity case")
    assert last == model.run(model.RUWIX, model.parity_case()) and model.ll_group_ok(last)
    with open(os.path.join(HERE, "anim.js"), "w") as fh:
        fh.write("// Generated by figures.py from model.py. Do not edit by hand.\n")
        fh.write("window.ANIM = " + json.dumps(out, separators=(",", ":")) + ";\n")
    print("wrote anim.js")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig_problem()
    fig_e_move()
    fig_choices(2, "choices.svg")
    fig_choices(3, "choices-wide.svg")
    fig_example(2, "example.svg")
    fig_example(3, "example-wide.svg")
    fig_fix_steps(2, "fix-steps.svg")
    fig_fix_steps(3, "fix-steps-wide.svg")
    fig_ruwix(2, "ruwix.svg")
    fig_ruwix(3, "ruwix-wide.svg")
    fig_fix_steps(3, "cheat-fix-steps.svg", big=True)
    fig_cheat()
    fig_icon()
    check_arrows()
    animations()
