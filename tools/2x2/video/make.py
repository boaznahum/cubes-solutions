"""Makes a 2x2 video from a small script file (commands: README.md).

    python3 make.py part1-story.txt --check       # checks the moves and guesses the length; nothing is spoken
    python3 make.py part1-story.txt               # the drawn cube, quick, to judge the story: part1-story.mp4
    python3 make.py part1-story.txt --real DIR    # the realistic cube (first realistic.py): part1-story-real.mp4
    python3 make.py part1-story.txt --sound       # only the voice, into sound/: all that make_real_pc.py needs
    ... --old-sound                               # the voice as saved in sound/ (a computer without the voice)
    ... --half                                    # turns with 15 pictures a second, not 30: half the work for Blender

Needs Pillow and ffmpeg, and for the voice what voice.py needs. Turns and colours come from guides/2x2/model.py.
The commands and the timing are those of tools/beginner-3x3/video/make.py (from commit 4b1ddf8, not on main then); the cube, its
colours, the guide's pictures and the view from above are the 2x2's own.
"""
import collections
import functools
import json
import math
import multiprocessing
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SHARED = os.path.join(HERE, "..", "..", "beginner-3x3", "video")       # the voice and the letters are the 3x3's
sys.path[:0] = [os.path.join(HERE, "..", "..", "..", "guides", "2x2"), HERE]
sys.path.append(SHARED)
import figures as G  # noqa: E402
import model as M  # noqa: E402

W, H, FPS, SS = 1280, 720, 30, 2          # SS: drawn this much bigger, then shrunk (smooth edges)
OW, OH = 1920, 1080                       # the size of the video
INK, MUTED, BODY, HOT, GREY, PINK = "#1f1f1c", "#4a4944", "#26262a", "#1f62c8", "#a9a7a0", "#ff1f9c"
HEX = {"yellow": "#fbe949", "white": "#f0f2f1", "blue": "#4073c3", "green": "#5fc55a", "red": "#d54145", "orange": "#ff8d46"}
ONE = (W / 2, 325, 100)                   # one cube alone: its middle and size (half its edge is 1)
LEFT, RIGHT = (345, 325, 95), (935, 325, 95)      # split in two: the cube, and its copy that becomes the goal
BESIDE, SMALL = (545, 325, 100), (1080, 250, 54)  # the goal shrunk, the cube beside it
PICTURE = (985, 330, 82)                  # the guide's picture, the cube on the left
ABOVE = (985, 322, 112)                   # the same, seen from above
C30 = math.cos(math.radians(30))
FAR = G.SHADOW_D                          # how far out the shadow faces float, as in the guide's pictures

PIECES, TOP = list(M.SOLVED), [M.pos(k) for k in M.TOP]
piece_of = lambda words: next(p for p in PIECES if M.colours(M.SOLVED, p) == frozenset(words.split()))  # noqa: E731
WHITE = {p for p in PIECES if p[1] == -1}         # by where a piece belongs: white below, yellow on top
CORE = piece_of(" ".join(json.load(open(os.path.join(G.HERE, "look.json"), encoding="utf-8"))["middle"]["corner"]))
COLOURS = {"none": set(), "step1": WHITE, "step2": set(PIECES), "step3": set(PIECES), "all": set(PIECES),
           "top": set(PIECES) - WHITE,    # the pieces in colour, as in the guide's pictures
           "first": {piece_of("white blue red")}, "pair": {piece_of("white blue red"), piece_of("white blue orange")}}
BELOW = next(q for q in (M.WHITE_FRONT, M.WHITE_RIGHT)         # the guide's third picture: white facing down, then this one
             if M.col(M.run(f"z2 {M.inverse(M.WHITE_DOWN + ' ' + q)}"), M.pos("DFR"), (0, -1, 0)) == "white")
NEXT = "white blue orange"
PICTURES = {                               # the guide's pictures: (turns from solved, the corner, what is in colour, shadow faces)
    "first": ("z2", "white blue red", "first", ()),
    "corner-1": ("z2 " + M.inverse(M.WHITE_FRONT), NEXT, "pair", ()),
    "corner-2": ("z2 " + M.inverse(M.WHITE_RIGHT), NEXT, "pair", ()),
    "corner-3": ("z2 " + M.inverse(M.WHITE_DOWN + " " + BELOW), NEXT, "pair", ("bottom",)),
    "corner-4": ("z2 " + M.TWIST, NEXT, "pair", ()),
    "twist-1": (M.inverse(M.TWIST), "yellow blue red", "top", ()),
    "twist-2": (M.inverse(M.TWIST + " " + M.TWIST), "yellow blue red", "top", ())}


@functools.lru_cache(None)
def tops():
    """The guide's pictures seen from above: (the cube, the moves whose arrows are on it, or none)."""
    flat = lambda want: G.pick(lambda st: len(G.up(st)) == 4 and G.right(st) == want)  # noqa: E731
    counts = (set(), {"UBL"}, {"UFR", "UBR"}, {"UFL", "UBR"})          # none, one, two side by side, two across
    does = {"cycle-1": M.CYCLE, "cycle-2": f"{M.CYCLE} {M.CYCLE}", "beside": M.SWAP_LEFT, "across": M.SWAP_ACROSS}
    return {**{f"count-{i}": (flat(want), "") for i, want in enumerate(counts)},
            **{name: (M.run(M.inverse(seq), G.PLACES_GOAL), seq) for name, seq in does.items()}}


@functools.lru_cache(None)
def font(size, bold=False):
    for n in (os.path.join(SHARED, "fonts", "Inter-Bold.otf" if bold else "Inter-Regular.otf"),
              "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(n, size * SS)
        except OSError:
            pass
    return ImageFont.load_default(size * SS)


def turn_of(move):
    """(axis, the layers that turn, quarter turns; plus = against the clock seen from the axis' end)."""
    f, suffix = move[0], move[1:]
    ax, side = {**M.m3.FACES, **M.m3.WHOLE}[f]
    layers = (-1, 1) if f in M.m3.WHOLE else (side,)
    return ax, layers, -side * {"": 1, "2": 2, "'": -1}[suffix]


def spin(v, ax, a):
    i, j = [(1, 2), (2, 0), (0, 1)][ax]
    v = list(v)
    v[i], v[j] = v[i] * math.cos(a) - v[j] * math.sin(a), v[i] * math.sin(a) + v[j] * math.cos(a)
    return v


def on_screen(v, ox, oy, s):
    """The guide's view: from the front and right, a little above."""
    return ox + (v[0] - v[2]) * C30 * s, oy + ((v[0] + v[2]) / 2 - v[1]) * s


def spot(base, faces):
    """Where a cube goes that has these shadow faces: a little smaller, and moved to make room for them."""
    if not faces:
        return base
    left, right, up, down = G.room(faces, 1)
    s = min(base[2], 80, 455 / (up + down))
    return base[0] + (left - right) / 2 * s, 107 + up * s, s


def float_out(m, faces, far):
    """How far out a sticker floats that faces m (it may be turning): 0 on the sides we see, far on a shadow face, and
    between them on the way, so that nothing jumps."""
    if sum(m) > -1e-6 or not faces:
        return 0.0
    hidden = [max(0.0, -x) ** 2 for x in m]
    out = sum(h for h, name in zip(hidden, ("left", "bottom", "back")) if name in faces)
    return far * min(1.0, -sum(m)) * out / sum(hidden)


def outlined_here(state, p, n, new):
    """new: corners by where they belong, or (corner, colour) for one sticker of it."""
    home = state[p][0]
    return home in new or (home, M.col(state, p, n)) in new


def cube_key(state, colour, move=None, part=0.0, new=(), faces=(), far=0.0):
    """All that decides how a cube looks: (stickers, turn, how far, does the middle turn with it); a sticker is (place, side,
    colour or None, outlined). With shadow faces also (their names, how far out they are)."""
    if move and part >= 1:
        state, move = M.run(move, state), None
    if not move or part <= 0:
        move, part = None, 0.0
    out = []
    for p, (home, _) in state.items():
        for n in G.faces_of(p):
            out.append((p, n, M.col(state, p, n) if home in COLOURS[colour] else None, outlined_here(state, p, n, new)))
    core = False
    if move:                               # the middle with the screws turns with the half that has its corner
        ax, layers, _ = turn_of(move)
        core = next(p for p, (home, _) in state.items() if home == CORE)[ax] in layers
    key = tuple(sorted(out, key=lambda t: t[:2])), move, round(part, 4), core
    return key + ((tuple(sorted(faces)), round(far, 3)),) if faces and far > 0 else key


def side(ax, sign, lo, hi):
    """The corners of one side of a box."""
    u, v = [k for k in range(3) if k != ax]
    q = []
    for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)):
        c = [0, 0, 0]
        c[ax], c[u], c[v] = (hi if sign > 0 else lo)[ax], (lo, hi)[a][u], (lo, hi)[b][v]
        q.append(c)
    return q


def draw_flat(d, key, ox, oy, s):
    stickers, move, part = key[:3]
    ax, layers, quarters = turn_of(move) if move else (0, (), 0)
    angle = quarters * math.pi / 2 * part
    faces = key[4] if len(key) > 4 else ((), 0)

    def paint(p, n, colour, outlined, put):
        d.polygon(put(G.quad([0.5 * (c + k) for c, k in zip(p, n)], *G.axes(n), 0.5)), fill=BODY)
        d.polygon(put(G.tile(p, n, 0, 0.012)), fill=HEX.get(colour, GREY))
        if outlined:
            q = put(G.tile(p, n, 0, 0.055))
            for w, fill in ((0.1, INK), (0.065, PINK)):
                d.line(q + q[:2], fill=fill, width=round(w * s), joint="curve")
    for late in (False, True):             # the shadow faces, behind the cube
        for p, n, colour, outlined in stickers if faces[0] else ():
            a = angle if p[ax] in layers else 0
            m = spin(n, ax, a)
            g = float_out(m, *faces)
            if g and (p[ax] in layers) == late:
                paint(p, n, colour, outlined, lambda q: [on_screen([x + g * k for x, k in zip(spin(c, ax, a), m)], ox, oy, s) for c in q])
    slabs = [((-1, 1), bool(layers))] if len(layers) != 1 else [((c,), c in layers) for c in (-1, 1)]       # far to near
    for cs, turning in slabs:
        a = angle if turning else 0
        lo, hi = [-1.0] * 3, [1.0] * 3
        if len(cs) == 1:
            lo[ax], hi[ax] = min(0, cs[0]), max(0, cs[0])
        put = lambda q: [on_screen(spin(c, ax, a), ox, oy, s) for c in q]  # noqa: E731
        for k in range(3):
            for sign in (-1, 1):
                if sum(spin([sign if i == k else 0 for i in range(3)], ax, a)) > 1e-6:
                    d.polygon(put(side(k, sign, lo, hi)), fill=BODY)
        for p, n, colour, outlined in stickers:
            if p[ax] in cs and sum(spin(n, ax, a)) > 1e-6:
                paint(p, n, colour, outlined, put)


def in_place(st):
    """The top corners that are in their places (they may be turned)."""
    return {M.pos(k) for k in G.right(st)}


def first_layer(st):
    """Is the first layer, the white one, whole at the bottom? In the middle of a sequence it isn't, and then a tick says nothing."""
    low = [p for p in st if p[1] < 0]
    return (all(M.col(st, p, (0, -1, 0)) == "white" for p in low)
            and all(len({M.col(st, p, n) for p in low if n in G.faces_of(p)}) == 1 for n in ((1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1))))


def draw_top(d, state, ox, oy, c, colour="all", new=(), moves="", ticks=True):
    """The top seen from above, front at the bottom, as in the guide: round it the top row of each side folded out, and round that
    the row below it. A tick: that corner is in its place. moves: arrows for where they take the corners."""
    u = c / 60
    g, gap = 0.34 * c, 4 * u
    shade = lambda p, n: HEX[M.col(state, p, n)] if state[p][0] in COLOURS[colour] else GREY  # noqa: E731
    shape = lambda p, inset: [(ox + a * c, oy + b * c) for a, b in G.rounded(p[0], p[2], inset)]  # noqa: E731

    def edge(q, on):
        for w, fill in ((8 * u, INK), (5 * u, PINK)) if on else ((1.5 * u, INK),):
            d.line(q + q[:2], fill=fill, width=round(w), joint="curve")
    d.rectangle((ox - 0.2 * c, oy - 0.2 * c, ox + 0.2 * c, oy + 0.2 * c), fill=BODY)
    later = []
    for p in TOP:
        q = shape(p, 0.03)
        pale = moves and p not in in_place(state)
        fill = shade(p, (0, 1, 0))
        if pale:                           # so that an arrow on it can be read
            fill = "#" + "".join(f"{round(int(fill[i:i + 2], 16) * 0.28 + 255 * 0.72):02x}" for i in (1, 3, 5))
        d.polygon(q, fill=fill)
        edge(q, False)
        if outlined_here(state, p, (0, 1, 0), new):
            later.append(q)
        cx, cy = ox + p[0] * c / 2, oy + p[2] * c / 2
        for n in ((p[0], 0, 0), (0, 0, p[2])):
            for k, r in enumerate((p, (p[0], -1, p[2]))):
                far = c / 2 + gap + g / 2 + k * (g + gap + 3 * u)
                a, b, w, h = cx + n[0] * far, cy + n[2] * far, g if n[0] else c - 3 * u, g if n[2] else c - 3 * u
                q = [(a - w / 2, b - h / 2), (a + w / 2, b - h / 2), (a + w / 2, b + h / 2), (a - w / 2, b + h / 2)]
                d.polygon(q, fill=shade(r, n))
                edge(q, False)
                if outlined_here(state, r, n, new):
                    later.append(q)
    for q in later:
        edge(q, True)
    for p in in_place(state) if ticks and first_layer(state) else ():
        cx, cy, k = ox + p[0] * c / 2, oy + p[2] * c / 2, c / 48
        line = [(cx - 11 * k, cy + k), (cx - 3 * k, cy + 10 * k), (cx + 11 * k, cy - 8 * k)]
        for w, fill in ((10, "#ffffff"), (5, INK)):
            d.line(line, fill=fill, width=round(w * k), joint="curve")
            for x, y in (line[0], line[2]):
                d.ellipse((x - w * k / 2, y - w * k / 2, x + w * k / 2, y + w * k / 2), fill=fill)
    done = M.run(moves) if moves else {}
    swapped = [p for p in TOP if moves and p not in in_place(state)]
    if len(swapped) == 2:                  # these two change places: one arrow with two heads
        p, q = swapped
        reach = 0.72 if p[0] == q[0] else 0.6
        (ax, ay), (bx, by) = ((ox + a[0] * c * (0.5 if p[0] == q[0] else reach), oy + a[2] * c * reach) for a in (p, q))
        t = math.atan2(by - ay, bx - ax)
        co, si = math.cos(t), math.sin(t)
        for w, grow, fill in ((11, 4, "#ffffff"), (6, 0, INK)):
            d.line((ax + 12 * u * co, ay + 12 * u * si, bx - 12 * u * co, by - 12 * u * si), fill=fill, width=round(w * u))
            for x, y, way in ((bx, by, 0), (ax, ay, math.pi)):
                size = (21 + 1.6 * grow) * u
                d.polygon([(x + grow * 1.6 * u * math.cos(t + way), y + grow * 1.6 * u * math.sin(t + way))]
                          + [(x + size * math.cos(t + way + z), y + size * math.sin(t + way + z)) for z in (2.6, -2.6)], fill=fill)
        done = {}
    for b, (a, _) in done.items():
        if a == b or b[1] < 0:
            continue
        (ax, ay), (bx, by) = ((ox + q[0] * c / 2, oy + q[2] * c / 2) for q in (a, b))
        mx, my = (ax + bx) / 2 - ox, (ay + by) / 2 - oy        # a little outwards; the long one away from the corner that stays
        if math.hypot(mx, my) < 1:
            mx, my = -1, -1
        o, t = 0.13 * c / math.hypot(mx, my), math.atan2(by - ay, bx - ax)
        co, si = math.cos(t), math.sin(t)
        sx, sy, ex, ey = ax + mx * o + 0.08 * c * co, ay + my * o + 0.08 * c * si, bx + mx * o - 0.1 * c * co, by + my * o - 0.1 * c * si
        for w, grow, fill in ((11, 4, "#ffffff"), (6, 0, INK)):
            d.line((sx, sy, ex - 12 * u * co, ey - 12 * u * si), fill=fill, width=round(w * u))
            tip = [(ex + grow * 1.6 * u * co, ey + grow * 1.6 * u * si)]
            d.polygon(tip + [(ex + (21 + 1.6 * grow) * u * math.cos(t + z), ey + (21 + 1.6 * grow) * u * math.sin(t + z)) for z in (2.6, -2.6)], fill=fill)
    d.text((ox, oy + (1.68 * c + 11 * u) + 16 * SS), "front", font=font(16), fill=MUTED, anchor="mm")


class Real:
    """Where the realistic pictures are (set by --real)."""
    folder = None


def draw_cube(im, d, state, colour, move=None, part=0.0, new=(), place=ONE, label="", faces=(), far=FAR):
    ox, oy, s = (v * SS for v in place)
    key = cube_key(state, colour, move, part, new, faces, far)
    import realistic
    if Real.folder:
        realistic.paste(Real.folder, im, ox, oy, s, key)
    else:
        if "bottom" not in faces:
            realistic.shadow(im, ox, oy, s)
        draw_flat(d, key, ox, oy, s)
    small = font(max(16 if faces else 13, round(s / SS * 0.2)))
    # the words stand where no layer passes when it turns
    d.text((ox - 1.62 * s, oy + 1.72 * s), "front", font=small, fill=MUTED, anchor="mm")
    for name in faces if far == FAR else ():
        x, y = on_screen([(1 + far) * k for k in G.HIDDEN[name]], ox, oy, s)
        dx, dy = {"left": (0.5, 1.35), "back": (-0.5, 1.35), "bottom": (-1.32, 1.02)}[name]
        d.text((x + dx * s, y + dy * s), name, font=small, fill=MUTED, anchor="mm")
    if label:
        d.text((ox, 87 * SS if faces else oy - 2.43 * s), label, font=font(24), fill=INK, anchor="mm")


def frame(sc, move=None, part=0.0):
    """A picture to be drawn later (by any of the processes)."""
    return functools.partial(render, {**sc, "goal": sc["goal"] and dict(sc["goal"])}, move, part)


def render(sc, move, part):
    import realistic
    im = realistic.background(W * SS, H * SS).copy()
    d = ImageDraw.Draw(im)

    def centred(y, s, f, fill=INK):
        d.text((W / 2 * SS, y * SS), s, font=f, fill=fill, anchor="mm")
    if sc["card"]:                         # the opening: big words beside the cube, in place of the title
        rows = sc["card"].split("|")
        for i, ln in enumerate(rows):
            d.text((640 * SS, (325 + 76 * (i - (len(rows) - 1) / 2)) * SS), ln, font=font(58, True), fill=INK, anchor="lm")
    else:
        centred(42, sc["title"], font(38, True))
    draw_cube(im, d, sc["state"], sc["colour"], move, part, sc["new"], sc["place"], faces=sc["faces"], far=sc["far"])
    if sc["goal"] and "above" in sc["goal"]:
        g = sc["goal"]                     # seen from above: a picture of the guide, or (no state) our cube, after each turn
        ox, oy, s = (v * SS for v in g["place"])
        ours = "state" not in g
        draw_top(d, sc["state"] if ours else g["state"], ox, oy, s, sc["colour"] if ours else "all", sc["new"] if ours else (),
                 g.get("moves", ""), g.get("ticks", True))
        d.text((ox, 87 * SS), g["label"], font=font(24), fill=INK, anchor="mm")
    elif sc["goal"]:
        draw_cube(im, d, **sc["goal"])
    if sc["moves"]:                        # the moves, the one being done in blue
        f, gap = font(34, True), 14 * SS
        ws = [d.textlength(t, font=f) for t in sc["moves"]]
        x, y = W / 2 * SS - (sum(ws) + gap * (len(ws) - 1)) / 2, 578
        if "bottom" in sc["faces"] and not sc["goal"]:
            # the bottom face floats where they would stand: a finger to the right of it (it ends 1.74 from the middle, turning too)
            ox, oy, s = sc["place"]
            x, y = (ox + 2.2 * s) * SS, on_screen([(1 + FAR) * k for k in G.HIDDEN["bottom"]], ox, oy, s)[1]
        for i, (t, w) in enumerate(zip(sc["moves"], ws)):
            d.text((x, y * SS), t, font=f, fill=HOT if i == sc["at"] else INK if i > sc["at"] else GREY, anchor="lm")
            x += w + gap
    for i, ln in enumerate(sc["text"].split("|")):
        centred(653 + 36 * i, ln, font(29))
    return im.resize((OW, OH), Image.LANCZOS).tobytes()


STEPS = ("1", "over", "2", "3")
SOLVE = ["solve.txt"]                     # the solve of this script; the command "solve FILE" takes another one


def solve_line(step):
    for ln in open(os.path.join(HERE, SOLVE[0]), encoding="utf-8"):
        name, _, rest = ln.strip().partition(" ")
        if name == step:
            return rest
    sys.exit(f"{SOLVE[0]} has no line {step!r}")


def start(what):
    """solved, solve (the scramble of solve.txt) or solve_step2 (its cube after step 2), then turns."""
    name, _, turns = what.partition(" ")
    if name == "solved":
        st = M.SOLVED
    else:
        st = M.run(solve_line("start"))
        if name != "solve":
            for step in STEPS:
                st = M.run(solve_line(step), st)
                if name == "solve_step" + step:
                    break
            else:
                sys.exit(f"cannot show {what!r}")
    return M.run(turns, st)


def outlined(words):
    """corners, none, or corners by their colours: "white blue red, white blue orange"; "white blue red: blue" is only its blue
    sticker."""
    if words == "none":
        return set()
    if words == "corners":
        return set(PIECES)
    out = set()
    for one in words.split(","):
        names, _, only = one.partition(":")
        if frozenset(names.split()) not in {M.colours(M.SOLVED, p) for p in PIECES}:
            sys.exit(f"no corner {names!r}")
        p = piece_of(names)
        out |= {(p, c) for c in only.split()} if only else {p}
    return out


def lies(st, piece):
    """Where a corner is, and which way its white or yellow sticker faces."""
    p = next(p for p, (home, _) in st.items() if home == piece)
    return p, next(n for n in G.faces_of(p) if M.col(st, p, n) in ("white", "yellow"))


def beside_fits(st, ours):
    """The corner at the top front left is done, and our corner is the other one with white and its front colour."""
    p = M.pos("UFL")
    return M.col(st, p, (0, 1, 0)) == "white" and M.col(st, p, (0, 0, 1)) in M.colours(M.SOLVED, ours) and st[p][0] != ours


def like_top(st, name):
    """Does our cube match this picture seen from above?"""
    pic, moves = tops()[name]
    mine, theirs = in_place(st), in_place(pic)
    if moves:                              # the picture's moves must do on our cube what they do there
        return set(mine) == set(theirs) and len(in_place(M.run(moves, st))) == 4
    across = lambda q: len(q) == 2 and sum(p[0] for p in q) == 0 and sum(p[2] for p in q) == 0  # noqa: E731
    return len(mine) == len(theirs) and across(mine) == across(theirs)


def soft(t):
    return t * t * (3 - 2 * t)


def between(a, b, t):
    return tuple(x + (y - x) * soft(t) for x, y in zip(a, b))


def film(emit, secs, picture):
    """picture(t) for t from 0 to 1, over this many seconds."""
    n = round(secs * FPS)
    for i in range(n if emit else 0):
        emit(picture((i + 1) / n), 1)
    return n / FPS


_drawn = {}


def drawn(pic):
    """The picture, kept while the next ones need it too (a fade uses the same two all along)."""
    if id(pic) not in _drawn:
        while len(_drawn) > 3:
            _drawn.pop(next(iter(_drawn)))
        _drawn[id(pic)] = pic()
    return _drawn[id(pic)]


def mix(a, b, t):
    a, b = (Image.frombytes("RGB", (OW, OH), drawn(x)) for x in (a, b))
    return Image.blend(a, b, t).tobytes()


WORDS = ("title", "card", "text", "moves", "at")


def last_of(pic):
    """The picture that a soft change ends with (or this picture itself)."""
    while pic.func is mix:
        pic = pic.args[1]
    return pic


def fade(a, b):
    """From picture a to picture b. Only the cube and the picture beside it change softly: all words are those of b at once, for two
    texts on each other can't be read (check.py --words)."""
    (was, *turn), sc = last_of(a).args, last_of(b).args[0]
    was = {**was, **{k: sc[k] for k in WORDS}}
    if was["goal"] and sc["goal"]:
        was["goal"] = {**was["goal"], "label": sc["goal"].get("label", "")}
    a = functools.partial(render, was, *turn)
    return lambda t: functools.partial(mix, a, b, t)


def other_colours(goal, st, ours, piece):
    """Does the guide's picture show other colours than our cube has there? Only what is in colour in the picture counts."""
    if "above" in goal:
        return any(M.col(goal["state"], p, n) != M.col(st, p, n) for p in PIECES for n in G.faces_of(p) if n[1] >= 0)
    return ours != piece or any(goal["state"][p][0] != st[p][0] for p in PIECES if goal["state"][p][0] in COLOURS[goal["colour"]])


def show_picture(emit, sc, name, words):
    """The guide's picture beside the cube; stops if our piece doesn't lie as in the picture. "off": the cube alone;
    "off keep": our corner keeps its outline."""
    if name == "off":
        old = frame(sc)
        sc["goal"], sc["new"] = None, sc["new"] if words == "keep" else ()
        t0 = film(emit, 0.4, fade(old, frame(sc)))
        place, sc["place"] = sc["place"], spot(ONE, sc["faces"])
        return t0 + film(emit, 0.6, lambda t: frame({**sc, "place": between(place, sc["place"], t)}))
    if name == "above":                    # our own cube, seen from above; "above plain": without the ticks
        goal, ours = dict(above=True, ticks=words != "plain"), sc["new"]
    elif name in tops():
        st, moves = tops()[name]
        if not like_top(sc["state"], name):
            sys.exit(f"the cube does not match picture {name}")
        goal, ours = dict(above=True, state=st, moves=moves), outlined(words) if words else ()
    else:
        turns, piece, colour, faces = PICTURES[name]
        st, piece, ours = M.run(turns), outlined(piece), outlined(words)
        if lies(st, *piece) != lies(sc["state"], *ours) or name[:6] == "corner" and name != "corner-4" and not beside_fits(sc["state"], *ours):
            sys.exit(f"the cube does not match picture {name}: {lies(sc['state'], *ours)}, not {lies(st, *piece)}")
        goal = dict(state=st, colour=colour, new=piece, faces=faces if sc["faces"] else ())
    label = "your cube, seen from above" if name == "above" else "the guide's picture"
    if name != "above" and other_colours(goal, sc["state"], ours, goal.get("new")):
        label += ", in other colours"      # or a beginner looks for our colours in it
    t0, place, old, goes = 0, sc["place"], frame(sc), spot(LEFT, sc["faces"])
    if place != goes:
        t0 = film(emit, 0.6, lambda t: frame({**sc, "place": between(place, goes, t)}))
        sc["place"] = goes
        old = frame(sc)
    sc["goal"] = {**goal, "label": label, "place": ABOVE if "above" in goal else spot(PICTURE, goal.get("faces"))}
    sc["new"] = ours
    return t0 + film(emit, 0.6, fade(old, frame(sc)))


def show_shadows(emit, sc, faces):
    """The named hidden faces (left, back, bottom) float out from behind the cube, seen through it; none: back in."""
    base, t0 = LEFT if sc["goal"] else ONE, 0
    if sc["faces"] and faces != sc["faces"]:
        place = sc["place"]
        t0 = film(emit, 1, lambda t: frame({**sc, "place": between(place, base, t), "far": FAR * (1 - soft(t))}))
        sc["faces"], sc["place"] = (), base
    if faces and faces != sc["faces"]:
        sc["faces"], sc["far"] = faces, FAR
        place, sc["place"] = sc["place"], spot(base, faces)
        t0 += film(emit, 1.2, lambda t: frame({**sc, "place": between(place, sc["place"], t), "far": FAR if t == 1 else FAR * soft(t)}))
    return t0


def show_goal(emit, sc, step, colour, secs, keep=False):
    """The cube splits in two; on the right the step's new pieces fade in at their goal places; the goal shrinks; then
    the same pieces get their colour on the left (Boaz's idea for the bandaged 5x5, 2026-12-21).
    keep: the cube on the left stays in its real colours."""
    if sc["faces"]:
        sys.exit("shadows off before a goal")
    end = M.run(solve_line(step), sc["state"])
    old = "none" if step == "1" else f"step{int(step) - 1}"        # what the step before has done stays in colour
    new = COLOURS[colour] - COLOURS[old]
    if not new:                            # the same pieces as before: outline the ones that must still turn
        new = {home for p, (home, o) in end.items() if sc["state"][p] != (home, o)}
    sc["new"] = ()
    copy = dict(state=sc["state"], colour=sc["colour"])
    t0 = film(emit, 1, lambda t: frame({**sc, "place": between(ONE, LEFT, t),
                                        "goal": {**copy, "place": between(ONE, RIGHT, t)}}))
    goal = dict(state=end, colour=colour, new=new, label="the goal", place=RIGHT)
    sc["place"], sc["goal"] = LEFT, {**copy, "place": RIGHT}
    if emit:
        bare, full = frame({**sc, "goal": {**goal, "colour": old, "new": ()}}), frame({**sc, "goal": goal})
        film(emit, 0.6, fade(frame(sc), bare))
        film(emit, secs * 0.55, fade(bare, full))
        emit(full, round(secs * 0.45 * FPS))
    t0 += 0.6 + (round(secs * 0.55 * FPS) + round(secs * 0.45 * FPS)) / FPS
    t0 += film(emit, 1, lambda t: frame({**sc, "place": between(LEFT, BESIDE, t),
                                         "goal": {**goal, "place": between(RIGHT, SMALL, t)}}))
    sc["place"], sc["goal"] = BESIDE, {**goal, "place": SMALL}
    before = frame(sc)
    sc["colour"], sc["new"] = sc["colour"] if keep else colour, new
    if emit:
        film(emit, 0.8, fade(before, frame(sc)))
        emit(frame(sc), round(0.6 * FPS))
    return t0 + 1.4


def merge(emit, sc):
    """The cube has reached the goal: the two become one again."""
    goal = sc["goal"]
    if sc["state"] != goal["state"]:
        sys.exit("the cube did not reach the goal picture")
    if emit:
        emit(frame(sc), round(0.7 * FPS))
    t0 = 0.7 + film(emit, 1.2, lambda t: frame({**sc, "place": between(BESIDE, ONE, t),
                                                "goal": {**goal, "place": between(SMALL, ONE, t)}}))
    both = frame({**sc, "place": ONE, "goal": {**goal, "place": ONE, "label": ""}})
    sc["place"], sc["goal"], sc["new"] = ONE, None, ()
    return t0 + film(emit, 0.5, fade(both, frame(sc)))


def the_voice():
    import voice
    if not any("two by two" in b for _, b in voice.SAY):
        voice.SAY.insert(0, (r"\b2x2\b", "two by two"))
    return voice


def hebrew_seconds(sentence):
    """About how long this sentence takes in Hebrew: from the letters of hebrew.txt, a little more than the sample's three lines took."""
    lines = [x for x in open(os.path.join(HERE, "hebrew.txt"), encoding="utf-8").read().splitlines() if x and x[0] != "#"]
    he = dict(zip(lines[::2], lines[1::2]))
    if sentence not in he:
        sys.exit(f"hebrew.txt has no line for {sentence!r}")
    said = he[sentence].replace("3x3", "שלוש על שלוש").replace("2x2", "שתיים על שתיים")
    return 0.3 + 0.085 * len(said)


def saved_sound(script):
    """The voice of this script in sound/: the track, and the seconds of every sentence."""
    name = os.path.join(HERE, "sound", os.path.splitext(os.path.basename(script))[0])
    return name + ".m4a", name + ".json"


def play(script, emit=None, voiced=True, half=False, lengths=None):
    """Runs the script; emit(picture, frames) gets every picture. Returns (seconds, [(when, wav)], [(when, kind, words)]).
    voiced False: every picture that may have to wait for the voice is held, so that realistic.py sees them all.
    "guess": how long each sentence takes is only guessed; nothing is spoken.
    lengths: the seconds of every sentence, when the voice itself is not here."""
    sc = {"title": "", "text": "", "card": "", "colour": "all", "state": M.SOLVED, "moves": [], "at": 0, "new": (),
          "place": ONE, "goal": None, "faces": (), "far": FAR}
    speed, secs, quiet, speaker, said, log, last, during = 0.6, 0.0, 0.0, None, [], [], [None], False
    room = False
    SOLVE[0] = "solve.txt"
    put = emit
    if put:
        def emit(pic, n):
            last[0] = pic
            put(pic, n)

    def finish():
        """Hold the picture until the voice has finished."""
        n = 0 if during else max(0, math.ceil((quiet - secs) * FPS))
        if n and emit:
            emit(frame(sc), n)
        return secs + n / FPS
    for no, line in enumerate(open(script, encoding="utf-8"), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        cmd, _, arg = line.partition(" ")
        during = cmd == "during"           # "during shadows bottom", "during picture ...": it comes while the sentence is said
        if during:
            cmd, _, arg = arg.partition(" ")
            if cmd not in ("shadows", "picture"):
                sys.exit(f"{os.path.basename(script)} line {no}: only shadows and picture can come during a sentence")
        if cmd == "voice":
            speaker = arg
        elif cmd == "room":                # room hebrew = each sentence has the time that its Hebrew will need, over the same film
            room = arg == "hebrew"
        elif cmd == "solve":
            SOLVE[0] = arg
        elif cmd == "title":
            secs = finish()
            sc["title"] = arg
            log.append((secs, cmd, arg))
        elif cmd == "text":
            if speaker:
                secs = finish()
                if not voiced:
                    length = 60
                elif voiced == "guess":
                    length = 0.8 + 0.058 * len(arg)
                elif lengths is not None:
                    if arg not in lengths:
                        sys.exit(f"sound/ has no voice for {arg!r}: run make.py where the voice is")
                    length = lengths[arg]
                else:
                    voice = the_voice()
                    wav, length = voice.speak(arg, speaker)
                    said.append((secs + 0.3, wav, arg, length))
                if room and voiced:
                    length = max(length, hebrew_seconds(arg))
                quiet = secs + length + 0.7
            log.append((secs, cmd, arg))
            sc["text"], sc["moves"] = arg, []
            if not sc["goal"]:
                sc["new"] = ()
        elif cmd == "card":                # big words, the cube on the left; "card off": the cube alone again
            secs = finish()
            sc["card"], sc["place"] = ("", ONE) if arg == "off" else (arg, LEFT)
        elif cmd == "colour":
            sc["colour"] = arg
        elif cmd == "show":
            secs = finish()                # the old cube stays until its text has been said
            sc["state"], sc["moves"] = start(arg), []
        elif cmd == "same":                # stops if the cube isn't this one: our slow turns end where the story's do
            if sc["state"] != start(arg):
                sys.exit(f"{os.path.basename(script)} line {no}: the cube is not {arg!r}")
        elif cmd == "outline":
            sc["new"] = outlined(arg)
        elif cmd == "goal":
            sc["moves"] = []
            if arg == "off":
                secs = finish()
                secs += show_picture(emit, sc, "off", "")
                continue
            step, colour, t, *keep = arg.split()
            secs += show_goal(emit, sc, step, colour, float(t), bool(keep))
        elif cmd == "shadows":             # shadows left back = these hidden faces beside the cube; shadows off
            secs = finish()
            sc["moves"] = []
            faces = () if arg == "off" else tuple(arg.split())
            if set(faces) - set(G.HIDDEN):
                sys.exit(f"no hidden face {arg!r}")
            secs += show_shadows(emit, sc, faces)
        elif cmd == "picture":
            secs = finish()
            sc["moves"] = []
            name, _, words = arg.partition(" ")
            secs += show_picture(emit, sc, name, words)
        elif cmd == "speed":
            speed = float(arg)
        elif cmd == "wait":
            n = round(float(arg) * FPS)
            secs += n / FPS
            if emit:
                new, old = frame(sc), last[0]
                k = min(n // 2, FPS // 2) if old else 0      # a soft change from the last picture
                step = fade(old, new) if k else None
                for i in range(k):
                    emit(step((i + 1) / (k + 1)), 1)
                emit(new, n - k)
        elif cmd in ("do", "play"):
            if cmd == "do":                # written under the cube, one by one, after we have said it
                moves = sc["moves"] = arg.split()
                sc["at"] = -1
                log.append((secs, cmd, arg))
                secs = finish()
                log.append((secs, "turns", arg))      # when they really begin: after the voice
                each = [max(2, round(speed * FPS))] * len(moves)
            else:                          # a whole step of solve.txt, quickly, the moves not written
                step, _, total = arg.partition(" ")
                moves, sc["moves"] = solve_line(step).split(), []
                ends = [round(float(total) * FPS * (i + 1) / len(moves)) for i in range(len(moves))]
                each = [max(1, b - a) for a, b in zip([0] + ends, ends)]
                for i, mv in enumerate(moves):     # turning the whole cube: slow enough to see
                    if mv[0] in "xyz":
                        each[i] = max(each[i], round(FPS * (1.0 if mv[0] in "xz" else 0.4)))
            for sc["at"], mv in enumerate(moves):
                n = each[sc["at"]]
                secs += n / FPS
                for i in range(n if emit else 0):
                    j = min(n, i + 2 - i % 2) if half else i + 1
                    emit(frame(sc, mv, soft(min(1, j / (n * 0.85)))), 1)      # a short rest after each turn
                sc["state"] = M.run(mv, sc["state"])
            sc["at"] += 1
            if sc["goal"] and cmd == "play":
                secs += merge(emit, sc)
        else:
            sys.exit(f"{os.path.basename(script)} line {no}: unknown command {cmd!r}")
    during = False
    secs = finish()
    print(f"moves ok, {secs:.1f} s; the cube at the end: {'solved' if M.solved(sc['state']) else 'not solved'}", flush=True)
    return secs, said, log


FRAMES = []                               # (picture, how many frames it stays)


def draw_some(first):
    return [pic() for pic, _ in FRAMES[first:first + 8]]


def in_order(pool, ahead):
    """All the pictures, in order. Only a few are drawn ahead: each is 6 MB, and a fast computer draws faster than ffmpeg
    writes, so without a limit they fill the memory."""
    waiting = collections.deque()
    for first in range(0, len(FRAMES), 8):
        waiting.append(pool.apply_async(draw_some, (first,)))
        if len(waiting) >= ahead:
            yield from waiting.popleft().get()
    while waiting:
        yield from waiting.popleft().get()


def main():
    script, half = os.path.abspath(sys.argv[1]), "--half" in sys.argv
    if "--check" in sys.argv:
        for when, kind, words in play(script, voiced="guess")[2]:
            if kind == "turns":
                continue
            print(f"{int(when) // 60}:{int(when) % 60:02d}  {kind:5}  {words}")
        return
    if "--real" in sys.argv:
        Real.folder = sys.argv[sys.argv.index("--real") + 1]
    out = os.path.splitext(script)[0] + ("-real.mp4" if Real.folder else ".mp4")
    track, table = saved_sound(script)
    old = json.load(open(table, encoding="utf-8")) if "--old-sound" in sys.argv else None
    length, said, _ = play(script, lambda pic, n: FRAMES.append((pic, n)), half=half, lengths=old)
    total = sum(n for _, n in FRAMES) / FPS
    if abs(total - length) > 0.1:
        sys.exit(f"the pictures last {total:.2f} s, the voice counts on {length:.2f} s")
    ffmpeg = os.environ.get("FFMPEG", "ffmpeg")
    if said:
        voice = the_voice()
        wav = os.path.splitext(script)[0] + ".tmp.wav"
        voice.track([s[:2] for s in said], length, wav)
        os.makedirs(os.path.dirname(track), exist_ok=True)
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000",
                        "-c:a", "aac", "-b:a", "96k", track], check=True)       # as loud as the Hebrew one of voice_he.py
        os.remove(wav)
        with open(table, "w", encoding="utf-8") as f:
            json.dump({s[2]: s[3] for s in said}, f, indent=0, ensure_ascii=False)
    if "--sound" in sys.argv:
        return
    sound = ["-i", track, "-map", "0:v", "-map", "1:a", "-c:a", "copy"] if said or old else []
    ff = subprocess.Popen([ffmpeg, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}",
                           "-r", str(FPS), "-i", "-", *sound, "-c:v", "libx264", "-preset", "fast", "-crf", "23", "-pix_fmt",
                           "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    runs = min(12, os.cpu_count())
    with multiprocessing.get_context("fork").Pool(runs) as pool:
        for im, (_, n) in zip(in_order(pool, runs + 4), FRAMES):
            for _ in range(n):
                ff.stdin.write(im)
    ff.stdin.close()
    if ff.wait():
        sys.exit("ffmpeg failed")
    print("wrote", out)


if __name__ == "__main__":
    sys.modules["make"] = sys.modules["__main__"]        # realistic.py uses this same module
    main()
