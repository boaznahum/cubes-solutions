"""Makes a 3x3 video from a small script file (commands: README.md). After tools/bandaged-5x5/video/make.py.

    python3 make.py part1-story.txt --check       # only checks the moves and the length, no video
    python3 make.py part1-story.txt               # the drawn cube, quick, to judge the story: part1-story.mp4
    python3 make.py part1-story.txt --real DIR    # the realistic cube (first realistic.py): part1-story-real.mp4
    python3 make.py part1-story.txt --sound       # only the voice, into sound/: all that make_real_pc.py needs
    ... --old-sound                               # the voice as saved in sound/ (a computer without the voice)
    ... --half                                    # turns with 15 pictures a second, not 30: half the work for Blender

Needs Pillow and ffmpeg, and for the voice what voice.py needs. Turns and colours come from guides/beginner-3x3/model.py.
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
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "beginner-3x3"))
sys.path.append(os.path.join(HERE, "..", ".."))
import contact  # noqa: E402
import logo_on  # noqa: E402
import figures as G  # noqa: E402
import model as M  # noqa: E402

W, H, FPS, SS = 1280, 720, 30, 2          # SS: drawn this much bigger, then shrunk (smooth edges)
OW, OH = 1920, 1080                       # the size of the video
INK, MUTED, BODY, HOT, GREY, PINK = "#1f1f1c", "#4a4944", "#26262a", "#1f62c8", "#a9a7a0", "#ff1f9c"
HEX = {"yellow": "#efed45", "white": "#f3f3f1", "blue": "#4769c0", "green": "#51ba4e", "red": "#d54545", "orange": "#ff7e4a",
       None: "#b0b0ad"}                   # as the realistic cube comes out on top (../top_colours.py); None: a grey piece
ONE = (W / 2, 325, 70)                    # one cube alone: its middle and size
LEFT, RIGHT = (345, 325, 66), (935, 325, 66)      # split in two: the cube, and its copy that becomes the goal
BESIDE, SMALL = (545, 325, 70), (1080, 250, 37)   # the goal shrunk, the cube beside it
PICTURE = (985, 330, 56)                  # the guide's picture, the cube on the left
C30 = math.cos(math.radians(30))
FAR = G.SHADOW_D                          # how far out the shadow faces float, as in the guide's pictures

CENTRES = {p for p in M.PIECES if M.kind(p) == "centre"}
WHITE = {p for p in M.PIECES if p[1] == -1}       # by where a piece belongs: white below, yellow on top
YELLOW_CORNERS = {p for p in M.PIECES if p[1] == 1 and M.kind(p) == "corner"}
ALL = set(M.PIECES)
COLOURS = {"none": set(), "centres": CENTRES, "step1": CENTRES | {p for p in WHITE if M.kind(p) == "edge"},
           "step2": CENTRES | WHITE, "step3": CENTRES | {p for p in ALL if p[1] < 1}, "step4": ALL - YELLOW_CORNERS,
           "step5": ALL, "step6": ALL, "all": ALL, "top": {p for p in ALL if p[1] == 1}}       # the pieces in colour, as in the guide's pictures


CROSS = ("z2 F2", ("white", "blue"), "step1")     # the cross done but for white-blue: at the bottom front, white down
PICTURES = {                               # the guide's pictures: (turns from solved, the edge or corner, what is in colour)
    "bottom-1": CROSS, "bottom-2": ("z2 " + M.inverse(M.CROSS_DOWN_FRONT), *CROSS[1:]),
    "middle-1": ("z2 F2 F'", *CROSS[1:]), "middle-2": ("z2 F2 F", *CROSS[1:]),
    **{name: ("z2 " + M.inverse(turns), *CROSS[1:]) for name, turns in {       # the guide's cross since 2026-12-25, by its picture names
        "cross-side-1": M.CROSS_RIGHT_SIDE, "cross-side-2": M.CROSS_LEFT_SIDE,
        "cross-front-1": M.CROSS_RIGHT_FRONT, "cross-front-2": M.CROSS_LEFT_FRONT,
        "cross-back-1": M.CROSS_BACK_RIGHT_BACK, "cross-back-2": M.CROSS_BACK_RIGHT_SIDE,
        "cross-bottom-1": M.CROSS_BOTTOM_DOWN, "cross-bottom-2": M.CROSS_BOTTOM_FRONT,
        "cross-top-1": f"U {M.CROSS_OUT} U' {M.CROSS_RIGHT_FRONT}", "cross-top-2": M.CROSS_FLIPPED}.items()},
    **{name: ("z2 " + turns, ("white", "blue", "orange"), "step2") for name, turns in {
        "corners-1": M.inverse(M.CORNER_WHITE_FRONT), "corners-2": M.inverse(M.CORNER_WHITE_RIGHT),
        "corners-other-1": M.inverse(M.CORNER_WHITE_DOWN + " " + M.CORNER_WHITE_RIGHT),
        "corners-other-2": M.TWIST}.items()},
    "layer-1": (M.inverse(M.EDGE_RIGHT), ("blue", "red"), "step3"),        # step 3; the guide's middle-1 and middle-2
    "layer-2": (M.inverse(M.EDGE_LEFT), ("blue", "orange"), "step3"),
    "twist-1": (M.inverse(M.TWIST), ("yellow", "blue", "red"), "top"),
    "twist-2": (M.inverse(M.TWIST + " " + M.TWIST), ("yellow", "blue", "red"), "top")}
TOPS = {                                   # the guide's pictures seen from above: (turns from solved, what is shown, the moves
    "top-line": (M.inverse(M.FRU), "yellow", M.FRU, ""),       # that solve it, whose arrows: edge, corner or none)
    "top-L": (M.inverse(M.FUR), "yellow", M.FUR, ""),
    "top-dot": (M.inverse(M.FUR + " U " + M.FRU), "yellow", M.FUR + " U " + M.FRU, ""),
    "top-swap": (M.inverse(M.SWAP), "cross", M.SWAP, "edge"),
    "top-cycle-1": ("", "cross", M.CYCLE, "corner"), "top-cycle-2": ("", "cross", M.CYCLE_BACK, "corner")}
RING = [p for p in M.PIECES if p[1] == 1 and M.kind(p) != "centre"]


@functools.lru_cache(None)
def font(size, bold=False):
    for n in (os.path.join(HERE, "fonts", "Inter-Bold.otf" if bold else "Inter-Regular.otf"),
              "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(n, size * SS)
        except OSError:
            pass
    return ImageFont.load_default(size * SS)


def turn_of(move):
    """(axis, the layers that turn, quarter turns; plus = against the clock seen from the axis' end)."""
    f, suffix = move[0], move[1:]
    ax, side = {**M.FACES, **M.SLICES, **M.WHOLE}[f]
    layers = (-1, 0, 1) if f in M.WHOLE else (0,) if f in M.SLICES else (side,)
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
    left, right, up, down = G.reach(faces, 1)
    s = min(base[2], 54, 455 / (up + down))
    return base[0] + (left - right) / 2 * s, 107 + up * s, s


def float_out(m, faces, far):
    """How far out a sticker floats that faces m (it may be turning): 0 on the sides we see, far on a shadow face, and
    between them on the way, so that nothing jumps."""
    if sum(m) > -1e-6 or not faces:
        return 0.0
    hidden = [max(0.0, -x) ** 2 for x in m]
    out = sum(h for h, name in zip(hidden, ("left", "bottom", "back")) if name in faces)
    return far * min(1.0, -sum(m)) * out / sum(hidden)


def cube_key(state, colour, move=None, part=0.0, new=(), faces=(), far=0.0):
    """All that decides how a cube looks: (stickers, turn, how far); a sticker is (place, side, colour or None, outlined).
    With shadow faces also (their names, how far out they are)."""
    if move and part >= 1:
        state, move = M.move(state, move), None
    if not move or part <= 0:
        move, part = None, 0.0
    out = []
    for p, (home, _) in state.items():
        for n in M.normals(p):
            out.append((p, n, M.col(state, p, n) if home in COLOURS[colour] else None, home in new))
    key = tuple(sorted(out, key=lambda t: t[:2])), move, round(part, 4)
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
    slabs = []                             # layers that move together, far to near
    for c in (-1, 0, 1):
        if slabs and (c in layers) == slabs[-1][1]:
            slabs[-1][0].append(c)
        else:
            slabs.append(([c], c in layers))
    for cs, turning in sorted(slabs, key=lambda x: x[1]) if len(key) > 3 else ():      # the shadow faces, behind the cube
        a = quarters * math.pi / 2 * part if turning else 0
        lo, hi = [-1.5] * 3, [1.5] * 3
        lo[ax], hi[ax] = cs[0] - 0.5, cs[-1] + 0.5

        def out(q, n):
            m = spin(n, ax, a)
            g = float_out(m, *key[3])
            return g and [on_screen([x + g * k for x, k in zip(spin(c, ax, a), m)], ox, oy, s) for c in q]
        for k in range(3):
            for sign in (-1, 1):
                q = side(k, sign, lo, hi)
                if abs(q[0][k]) == 1.5 and (q := out(q, [sign if i == k else 0 for i in range(3)])):
                    d.polygon(q, fill=BODY)
        for p, n, colour, outlined in stickers:
            if p[ax] in cs and out((p,), n):
                paint(d, p, n, colour, outlined, s, lambda q: out(q, n))
    for cs, turning in slabs:
        a = quarters * math.pi / 2 * part if turning else 0
        lo, hi = [-1.5] * 3, [1.5] * 3
        lo[ax], hi[ax] = cs[0] - 0.5, cs[-1] + 0.5
        put = lambda q: [on_screen(spin(c, ax, a), ox, oy, s) for c in q]  # noqa: E731
        for k in range(3):
            for sign in (-1, 1):
                n = [sign if i == k else 0 for i in range(3)]
                if sum(spin(n, ax, a)) > 1e-6:
                    d.polygon(put(side(k, sign, lo, hi)), fill=BODY)
        for p, n, colour, outlined in stickers:
            if p[ax] in cs and sum(spin(n, ax, a)) > 1e-6:
                paint(d, p, n, colour, outlined, s, put)


def paint(d, p, n, colour, outlined, s, put):
    """One side of a piece in its real shape; put: its corners on the screen."""
    d.polygon(put(G.tile(p, n, 0, 0.012)), fill=HEX[colour])
    if outlined:
        q = put(G.tile(p, n, 0, 0.055))
        for w, fill in ((0.12, INK), (0.08, PINK)):
            d.line(q + q[:2], fill=fill, width=round(w * s), joint="curve")


def draw_top(d, state, shows, ox, oy, s, new=(), arrows=()):
    """The top layer seen from above, front at the bottom; round it the side stickers, then the side centres (dots).
    shows: yellow (only yellow, no corners), cross (no corners) or corners (all)."""
    c = 1.12 * s

    later = []

    def box(x, y, w, h, fill, outlined):
        at = (ox + (x - w / 2) * c, oy + (y - h / 2) * c, ox + (x + w / 2) * c, oy + (y + h / 2) * c)
        d.rounded_rectangle(at, radius=0.07 * c, fill=fill, outline=INK, width=round(0.03 * c))
        if outlined:
            later.append(at)

    def shade(p, n):
        colour = M.col(state, p, n)
        return HEX[None if M.kind(p) == "corner" and shows != "corners" or shows == "yellow" and colour != "yellow" else colour]
    for p in [q for q in state if q[1] == 1]:      # coloured plastic, no border, as in the guide: only thin lines between the pieces
        outlined = state[p][0] in new
        box(p[0], p[2], 0.97, 0.97, shade(p, (0, 1, 0)), outlined)
        for n in M.normals(p):
            if n[1] == 0:
                box(p[0] + 0.7 * n[0], p[2] + 0.7 * n[2], 0.3 if n[0] else 0.97, 0.97 if n[0] else 0.3, shade(p, n), outlined)
    for at in later:                       # over all of them, or the next piece would cover it
        for w, fill in ((0.13, INK), (0.09, PINK)):
            k = w / 2 * c - 0.02 * c
            d.rounded_rectangle((at[0] - k, at[1] - k, at[2] + k, at[3] + k), radius=0.09 * c, outline=fill, width=round(w * c))
    if shows != "yellow":
        for n in ((1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1)):
            x, y, q = ox + 2.18 * n[0] * c, oy + 2.18 * n[2] * c, 0.15 * c
            d.ellipse((x - q, y - q, x + q, y + q), fill=HEX[M.col(state, n, n)], outline=INK, width=round(0.03 * c))
    for a, b in arrows:
        (ax, ay), (bx, by) = ((ox + q[0] * c, oy + q[2] * c) for q in (a, b))
        far = math.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / far, (by - ay) / far
        shift = 0.13 * c if (b, a) in arrows else 0        # a swap: two arrows side by side
        ax, ay, bx, by = ax - uy * shift, ay + ux * shift, bx - uy * shift, by + ux * shift
        ax, ay, bx, by = ax + ux * 0.2 * c, ay + uy * 0.2 * c, bx - ux * 0.2 * c, by - uy * 0.2 * c
        for more, fill in ((0.035 * c, INK), (0, PINK)):
            w, h = 0.05 * c + more, 0.17 * c + more
            tx, ty = bx - ux * 0.28 * c, by - uy * 0.28 * c
            d.line((ax, ay, tx, ty), fill=fill, width=round(2 * w))
            d.polygon([(bx + ux * more * 1.6, by + uy * more * 1.6), (tx - ux * more - uy * h, ty - uy * more + ux * h),
                       (tx - ux * more + uy * h, ty - uy * more - ux * h)], fill=fill)
    d.text((ox, oy + 2.55 * c), "front", font=font(max(13, round(s / SS * 0.29))), fill=MUTED, anchor="mm")


def arrows_of(moves, kind):
    """Where these moves take the top pieces of one kind: [(from, to)]."""
    return [(home, p) for p, (home, _) in M.run(moves).items() if M.kind(p) == kind and p[1] == 1 and home != p]


def at_home(st, p):
    """A top piece in its place: its colours are those of the centres round it (it may be turned)."""
    return M.colours(st, p) == {M.col(st, n, n) for n in M.normals(p)}


def fits(st, p):
    return all(M.col(st, p, n) == M.col(st, n, n) for n in M.normals(p))


def like_top(st, name):
    """Does the cube match this picture? The picture's moves must do on it what they do there."""
    turns, shows, moves, kind = TOPS[name]
    up = lambda s: {p for p in RING if M.kind(p) == "edge" and M.col(s, p, (0, 1, 0)) == "yellow"}  # noqa: E731
    if shows == "yellow":
        return up(st) == up(M.run(turns))
    done = M.run(moves, st)
    return all((fits if kind == "edge" else at_home)(done, p) for p in RING if M.kind(p) == kind)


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
        realistic.shadow(im, ox, oy, s, realistic.on_table(faces, far))
        draw_flat(d, key, ox, oy, s)
    small = font(max(16 if faces else 13, round(s / SS * 0.29)))
    d.text((ox - 2.15 * s, oy + 2.45 * s), "front", font=small, fill=MUTED, anchor="mm")
    for name in faces if far == FAR else ():
        x, y = on_screen([(1.5 + far) * k for k in G.HIDDEN[name]], ox, oy, s)
        dx, dy = {"left": (0.95, 2.1), "back": (-0.95, 2.1), "bottom": (-1.95, 1.5)}[name]
        d.text((x + dx * s, y + dy * s), name, font=small, fill=MUTED, anchor="mm")
    if label:
        left, right = G.reach(faces, s)[:2]        # over the middle of the cube and its floating faces together
        d.text((ox + (right - left) / 2, 87 * SS if faces else oy - 3.5 * s), label, font=font(24), fill=INK, anchor="mm")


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
    if sc["goal"] and "shows" in sc["goal"]:
        g = sc["goal"]                     # seen from above: a picture of the guide, or (no state) our cube, after each turn
        ox, oy, s = (v * SS for v in g["place"])
        draw_top(d, g.get("state") or sc["state"], g["shows"], ox, oy, s, () if "state" in g else sc["new"], g.get("arrows", ()))
        d.text((ox, oy - 3.5 * s), g["label"], font=font(24), fill=INK, anchor="mm")
    elif sc["goal"]:
        draw_cube(im, d, **sc["goal"])
    if sc["moves"]:                        # the moves, the one being done in blue
        f, gap = font(34, True), 14 * SS
        ws = [d.textlength(t, font=f) for t in sc["moves"]]
        # the bottom face, when it floats there, needs the room under the cube
        mid, y = (1000, 470) if "bottom" in sc["faces"] and not sc["goal"] else (W / 2, 578)
        x = mid * SS - (sum(ws) + gap * (len(ws) - 1)) / 2
        for i, (t, w) in enumerate(zip(sc["moves"], ws)):
            d.text((x, y * SS), t, font=f, fill=HOT if i == sc["at"] else INK if i > sc["at"] else GREY, anchor="lm")
            x += w + gap
    for i, ln in enumerate(sc["text"].split("|")):
        centred(653 + 36 * i, ln, font(29))
    contact.on_video(d, W, H, SS, font)
    logo_on.video(im, SS)
    return im.resize((OW, OH), Image.LANCZOS).tobytes()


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
            for step in ("1", "2", "over", "3", "4", "5", "6"):
                st = M.run(solve_line(step), st)
                if name == "solve_step" + step:
                    break
            else:
                sys.exit(f"cannot show {what!r}")
    return M.run(turns, st)


def outlined(words):
    kinds = {"centres": "centre", "edges": "edge", "corners": "corner"}
    if words == "none":
        return set()
    if words in kinds:
        return {p for p in M.PIECES if M.kind(p) == kinds[words]}
    for p in M.PIECES:                     # one piece by its colours: outline yellow blue red
        if M.kind(p) != "centre" and M.colours(M.SOLVED, p) == set(words.split()):
            return {p}
    sys.exit(f"no piece {words!r}")


def lies(st, piece):
    """Where a piece is, and which way its white (or yellow) sticker faces; for an edge with neither: for each of its
    sides, where the centre of that colour is."""
    p = next(p for p, (home, _) in st.items() if home == piece)
    if not {"white", "yellow"} & M.colours(st, p):
        return p, {n: next(c for c in CENTRES if M.col(st, c, c) == M.col(st, p, n)) for n in M.normals(p)}
    return p, next(n for n in M.normals(p) if M.col(st, p, n) in ("white", "yellow"))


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


def fade(a, b):
    return lambda t: functools.partial(mix, a, b, t)


def other_colours(goal, st, ours, piece):
    """Does the guide's picture show other colours than our cube has there? Only what is in colour in the picture counts:
    the outlined piece and the centres; seen from above, the edges and the centres round them, or only the yellow (then no)."""
    if "shows" in goal:
        return goal["shows"] != "yellow" and any(M.col(goal["state"], p, n) != M.col(st, p, n) for p in st for n in M.normals(p)
                                                 if M.kind(p) == "centre" or M.kind(p) == "edge" and p[1] == 1)
    return ours != piece or any(M.col(goal["state"], p, p) != M.col(st, p, p) for p in CENTRES
                                if goal["state"][p][0] in COLOURS[goal["colour"]])


def show_picture(emit, sc, name, words):
    """The guide's picture beside the cube; stops if our piece doesn't lie as in the picture. "off": the cube alone."""
    if name == "off":
        old = frame(sc)
        sc["goal"], sc["new"] = None, ()
        t0 = film(emit, 0.4, fade(old, frame(sc)))
        place, sc["place"] = sc["place"], spot(ONE, sc["faces"])
        return t0 + film(emit, 0.6, lambda t: frame({**sc, "place": between(place, sc["place"], t)}))
    if name in TOPS:
        turns, shows, moves, kind = TOPS[name]
        if not like_top(sc["state"], name):
            sys.exit(f"the cube does not match picture {name}")
        goal = dict(state=M.run(turns), shows=shows, arrows=arrows_of(moves, kind))
        ours = outlined(words) if words else ()
    elif name == "above":                  # picture above cross: our own cube, seen from above
        goal, ours = dict(shows=words), sc["new"]
    else:
        turns, piece, colour = PICTURES[name]
        st, piece = M.run(turns), outlined(" ".join(piece))
        ours = outlined(words)
        if lies(st, *piece) != lies(sc["state"], *ours):
            sys.exit(f"the cube does not match picture {name}: {lies(sc['state'], *ours)}, not {lies(st, *piece)}")
        goal = dict(state=st, colour=colour, new=piece, faces=G.SHADOWS.get(name + ".svg", ((),))[0] if sc["faces"] else ())
    label = "your cube, seen from above" if name == "above" else "the guide's picture"
    if name != "above" and other_colours(goal, sc["state"], ours, goal.get("new")):
        label += ", in other colours"      # or a beginner looks for our colours in it
    t0, place, old, goes = 0, sc["place"], frame(sc), spot(LEFT, sc["faces"])
    if place != goes:
        t0 = film(emit, 0.6, lambda t: frame({**sc, "place": between(place, goes, t)}))
        sc["place"] = goes
        old = frame(sc)
    sc["goal"] = {**goal, "label": label, "place": spot(PICTURE, goal.get("faces"))}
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
    old = "none" if sc["colour"] == "all" and colour != "step6" else sc["colour"]
    if keep and step != "1":               # on the right, what the step before has done stays in colour
        old = f"step{int(step) - 1}"
    new = COLOURS[colour] - COLOURS[old]
    if not new:                            # the same pieces as before: outline the ones that must still turn
        new = {home for p, (home, o) in end.items() if sc["state"][p] != (home, o)}
    if colour == "step1":
        new -= CENTRES                     # the centres get their colour too, but the step is about the edges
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


def saved_sound(script):
    """The voice of this script in sound/: the track, and the seconds of every sentence."""
    name = os.path.join(HERE, "sound", os.path.splitext(os.path.basename(script))[0])
    return name + ".m4a", name + ".json"


def play(script, emit=None, voiced=True, half=False, lengths=None):
    """Runs the script; emit(picture, frames) gets every picture. Returns (seconds, [(when, wav)], [(when, kind, words)]).
    voiced False: every picture that may have to wait for the voice is held, so that realistic.py sees them all.
    voiced "guess": about how long each sentence is; nothing is spoken, so it costs nothing.
    lengths: the seconds of every sentence, when the voice itself is not here."""
    sc = {"title": "", "text": "", "card": "", "colour": "all", "state": M.SOLVED, "moves": [], "at": 0, "new": (),
          "place": ONE, "goal": None, "faces": (), "far": FAR}
    speed, secs, quiet, speaker, said, log, last = 0.6, 0.0, 0.0, None, [], [], [None]
    SOLVE[0] = "solve.txt"
    put = emit
    if put:
        def emit(pic, n):
            last[0] = pic
            put(pic, n)

    def finish():
        """Hold the picture until the voice has finished."""
        n = max(0, math.ceil((quiet - secs) * FPS))
        if n and emit:
            emit(frame(sc), n)
        return secs + n / FPS
    for no, line in enumerate(open(script, encoding="utf-8"), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        cmd, _, arg = line.partition(" ")
        while_said = cmd == "meanwhile"        # meanwhile shadows off = it moves while the sentence is spoken: no second more
        if while_said:
            cmd, _, arg = arg.partition(" ")
            if cmd not in ("shadows", "picture"):
                sys.exit(f"line {no}: meanwhile is only for shadows and picture")
        if cmd == "voice":
            speaker = arg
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
                    import voice
                    wav, length = voice.speak(arg, speaker)
                    said.append((secs + 0.3, wav, arg, length))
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
            secs = secs if while_said else finish()
            sc["moves"] = []
            faces = () if arg == "off" else tuple(arg.split())
            if set(faces) - set(G.HIDDEN):
                sys.exit(f"no hidden face {arg!r}")
            secs += show_shadows(emit, sc, faces)
        elif cmd == "picture":
            secs = secs if while_said else finish()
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
                for i in range(k):
                    emit(fade(old, new)((i + 1) / (k + 1)), 1)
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
                sc["state"] = M.move(sc["state"], mv)
            sc["at"] += 1
            if sc["goal"] and cmd == "play":
                secs += merge(emit, sc)
        else:
            sys.exit(f"{os.path.basename(script)} line {no}: unknown command {cmd!r}")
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
        for when, kind, words in play(script)[2]:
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
        import voice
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
