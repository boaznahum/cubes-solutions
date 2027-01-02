"""Makes a drawn 2x2x3 video from a small script file (commands: README.md).

    python3 make.py part1-story.txt --check       # checks the moves and guesses the length
    python3 make.py part1-story.txt OUTDIR        # the drawn film, with the English voice of sound/: OUTDIR/part1-story.mp4

Needs Pillow and ffmpeg. Turns and colours come from guides/2x2x3/model.py, the guide's pictures from its figures.py. How long a
sentence stays: as long as the longer of its two voices (sound/lengths.json, by voice.py).
The commands and the timing are those of tools/2x2/video/make.py; the cube, its colours and the guide's pictures are its own.
"""
import collections
import functools
import importlib.util
import json
import math
import multiprocessing
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(HERE, "..", "..")
GUIDE = os.path.join(TOOLS, "..", "guides", "2x2x3")
FONTS = os.path.join(TOOLS, "beginner-3x3", "video", "fonts")
sys.path[:0] = [GUIDE, HERE]
sys.path.append(TOOLS)
import contact  # noqa: E402
import figures as G  # noqa: E402
import logo_on  # noqa: E402
import model as M  # noqa: E402

_spec = importlib.util.spec_from_file_location("realistic_2x2", os.path.join(TOOLS, "2x2", "video", "realistic.py"))
LOOK = importlib.util.module_from_spec(_spec)        # the background and the shadow on the table: the 2x2's
_spec.loader.exec_module(LOOK)

W, H, FPS, SS = 1280, 720, 30, 2          # SS: drawn this much bigger, then shrunk (smooth edges)
OW, OH = 1920, 1080                       # the size of the film
INK, MUTED, BODY, HOT, GREY, PINK, CYAN = "#1f1f1c", "#4a4944", "#26262a", "#1f62c8", "#a9a7a0", "#ff1f9c", "#19c8f5"
PURPLE = "#8f35e6"
HEX = {"yellow": "#fbe949", "white": "#f0f2f1", "blue": "#4073c3", "green": "#5fc55a", "red": "#d54145", "orange": "#ff8d46"}
ONE = (W / 2, 312, 86)                    # one cube alone: its middle and size (half the width of a side is 1)
LEFT, RIGHT = (345, 312, 80), (935, 312, 80)      # split in two: the cube, and its copy that becomes the goal
BESIDE, SMALL = (545, 312, 86), (1085, 235, 46)   # the goal shrunk, the cube beside it
PICTURE = (950, 312, 80)                  # the guide's picture, the cube on the left
ROOM = (102, 545)                         # from here to here a cube with its shadow faces may go, up and down
C30 = math.cos(math.radians(30))
SUB_WIDE = (1200, 870)                    # how wide the first and the second line of a subtitle may be (the address is in the corner)

id_ = lambda st, p, n: (M.colours(st, p), M.col(st, p, n))  # noqa: E731       a sticker that we can follow: its piece, its colour
ALL = [id_(M.SOLVED, p, n) for p, n in M.STICKERS]
WHITES = {t for t in ALL if "white" in t[0]}
YELLOWS = {t for t in ALL if "yellow" in t[0]}
MIDDLES = {t for t in ALL if len(t[0]) == 2}
MODES = {"none": lambda t: False,          # what is in colour; the rest is grey, as in the guide's pictures
         "step1": lambda t: t[1] in ("white", "yellow"),
         "step2a": lambda t: t in WHITES or t[1] == "yellow",         # yellow faces down, as it did when Step 1 ended
         "step2b": lambda t: t not in MIDDLES,
         "step3": lambda t: True, "all": lambda t: True}
GOALS = {"1": ("step1", {t for t in ALL if t[1] == "white"}), "2a": ("step2a", WHITES), "2b": ("step2b", YELLOWS), "3": ("step3", MIDDLES)}
BEFORE = {"1": "none", "2a": "step1", "2b": "step2a", "3": "step2b"}
STEPS = ("1", "2a", "over", "2b", "3")


# ---- the guide's pictures -----------------------------------------------------------------------
def guide_pictures():
    """Every picture of the steps, as figures.py draws it: {name: (the cubes, what each has on it, what is in colour, the shadow faces)}."""
    out = {}

    def chain(name, label, title, sub, st, seqs, cubes, show=None, shadows=(), **_):
        states = [st]
        for q in seqs:
            states.append(M.run(q, states[-1]))
        out[name] = states, cubes, show, shadows

    def one(name, label, st, show=None, shadows=(), **kw):
        out[name] = [st], [kw], show, shadows
    old = G.chain, G.one, G.sheet
    G.chain, G.one, G.sheet = chain, one, lambda *a, **k: None
    for f in (G.fig_step1, G.fig_step2, G.fig_step3):
        f()
    G.chain, G.one, G.sheet = old
    return out


PICTURES = guide_pictures()


def picture(words):
    """"two-1 2" = the second cube of the guide's picture two-1."""
    name, _, k = words.partition(" ")
    states, cubes, show, shadows = PICTURES[name]
    k = int(k or 1) - 1
    return states[k], cubes[k], show, shadows


def stickers_of(marks):
    return {(p, n) for m in marks for p, n in ([m] if isinstance(m[0], tuple) else [(m, n) for n in M.faces(m)])}


# ---- what the page says about a cube ------------------------------------------------------------
def ups(st): return {q for q in M.COLUMNS if M.Solver(st).white_up(*q)}
def downs(st): return {q for q in M.COLUMNS if M.Solver(st).white_down(*q)}


FL, BL, BR, FR = M.COLUMNS


def page_says(st, seq):
    """Is this the sequence of the page for this cube, held as the page wants it?"""
    s, up, down = M.Solver(st), ups(st), downs(st)
    on_top = {M.col(st, p, (0, 1, 0)) for p in M.PLACES if p[1] == 1}
    beside = lambda q: q in ({FL, BL}, {BL, BR}, {BR, FR}, {FR, FL})  # noqa: E731
    if seq == "R2":
        return len(up) == 2 and ((up == {FL, BL} and (down == {FR, BR} or not beside(down)))
                                 or (not beside(up) and (down == {FR, BR} or not beside(down) and down == up)))
    if seq == M.WHITE_LAST:
        return up == {FL, BL, BR} and down == {FL}
    if seq == M.SWAP:
        return len(on_top) == 1 and s.pairs() in ([], ["L"])
    fits = set(s.fitting())
    if seq == M.MIDDLE:
        return s.sides_match() and (fits in ({FL, BL}, {BL}) or not any(M.Solver(M.run(e, st)).fitting() for e in ("E", "E2", "E'", "y y'")))
    if seq == M.MIDDLE_ACROSS:
        return s.sides_match() and fits == {BL, FR}
    return False


def one_layer(moves):
    """A turn of one layer or of the whole cube, as often as the page says "until"."""
    return len({m[0] for m in moves}) == 1 and moves[0][0] in "UDEyz"


@functools.lru_cache(None)
def around_solved():
    """The solved cube, and the cubes one move away from it."""
    return {M.run(m) for m in ("", *M.MOVES)}


def like(name, a, b):
    """Is cube a in the same case as the guide's picture b, and held the same way?"""
    if name in ("over", "two-1", "two-2", "two-3", "two-4", "three"):
        return (ups(a), downs(a)) == (ups(b), downs(b))
    if name in ("pair-a", "pair-b", "none-a", "none-b", "pair"):
        return M.Solver(a).pairs() == M.Solver(b).pairs() and M.col(a, G.p_("UFL"), G.UP) == M.col(b, G.p_("UFL"), G.UP)
    if name == "match":
        return M.Solver(a).sides_match() == M.Solver(b).sides_match()
    return M.Solver(a).sides_match() and M.Solver(a).fitting() == M.Solver(b).fitting()


# ---- drawing -------------------------------------------------------------------------------------
@functools.lru_cache(None)
def font(size, bold=False):
    return ImageFont.truetype(os.path.join(FONTS, "Inter-Bold.otf" if bold else "Inter-Regular.otf"), size * SS)


def turn_of(move):
    """(axis, the layers that turn, quarter turns; plus = against the clock seen from the axis' end)."""
    f, n = move[0], {"": 1, "2": 2, "'": -1}[move[1:]]
    ax, layers, way = {"U": (1, (1,), -1), "E": (1, (0,), 1), "D": (1, (-1,), 1), "R": (0, (1,), -1), "L": (0, (-1,), 1),
                       "F": (2, (1,), -1), "B": (2, (-1,), 1), "y": (1, (-1, 0, 1), -1), "z": (2, (-1, 1), -1)}[f]
    return ax, layers, way * n


def spin(v, ax, a):
    i, j = [(1, 2), (2, 0), (0, 1)][ax]
    v = list(v)
    v[i], v[j] = v[i] * math.cos(a) - v[j] * math.sin(a), v[i] * math.sin(a) + v[j] * math.cos(a)
    return v


def spot(base, faces):
    """Where a cube goes that has these shadow faces: smaller, and moved to make room for them."""
    if not faces:
        return base
    left, right, up, down = G.room(faces, 1, 0)
    s = min(base[2], (ROOM[1] - ROOM[0]) / (up + down))
    return base[0] + (left - right) / 2 * s, ROOM[0] + up * s, s


def float_out(m, faces, far):
    """How far out a sticker floats that faces m (it may be turning): 0 on the sides we see, and between them on the way, so that
    nothing jumps. far: 0 to 1, how far the shadow faces have come out."""
    if sum(m) > -1e-6 or not faces:
        return 0.0
    hidden = {k: max(0.0, sum(a * b for a, b in zip(m, n))) ** 2 for k, n in G.HIDDEN.items()}
    return far * min(1.0, -sum(m)) * sum(hidden[k] * G.FAR[k] for k in faces) / sum(hidden.values())


def draw_cube(im, d, state, mode, move=None, part=0.0, new=(), cyan=(), there=(), arrows=(), ticks=False, place=ONE, label="", faces=(),
              far=1.0, show=None, front=True):
    """new, cyan: stickers that we follow, outlined; there: places outlined in cyan; show: the colours of a picture of the guide."""
    ox, oy, s = (v * SS for v in place)
    if move and part >= 1:
        state, move = M.run(move, state), None
    if not move or part <= 0:
        move, part = None, 0.0
    ax, layers, quarters = turn_of(move) if move else (0, (), 0)
    angle, u = quarters * math.pi / 2 * part, s / 52
    LOOK.shadow(im, ox, oy + 0.42 * s, s, max(0.0, 1 - far * 1.3) if "bottom" in faces else 1.0)
    fit = {(p, n) for q in M.Solver(state).fitting() for p in [(q[0], 0, q[1])] for n in M.faces(p)} \
        if ticks and (not move or move[0] == "y") else ()
    at = lambda v: G.proj(v, ox, oy, s)  # noqa: E731

    def paint(p, n, put):
        t = id_(state, p, n)
        c = G.centre(p, n)
        i, j = (k for k in range(3) if not n[k])
        square = [[c[k] + (a * .5 if k == i else b * .5 if k == j else 0) for k in range(3)] for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
        d.polygon(put(square), fill=BODY)
        colour = show(state, p, n) if show else MODES[mode](t)
        d.polygon(put(G.tile(p, n)), fill=HEX[t[1]] if colour else GREY)
        line = PINK if t in new else CYAN if t in cyan or (p, n) in there else None
        if line:
            q = put(G.tile(p, n, 0, 0.08))
            for w, fill in ((8, INK), (5, line)):
                d.line(q + q[:2], fill=fill, width=round(w * u), joint="curve")
        if (p, n) in fit:
            x, y = put([c])[0]
            a, b, e = (x - 11 * u, y + .5 * u), (x - 3 * u, y + 7.5 * u), (x + 12 * u, y - 7.5 * u)
            for w, fill in ((10, "#ffffff"), (5, INK)):
                bar(d, a, b, w * u, fill)
                bar(d, b, e, w * u, fill)
    for late in (False, True):             # the shadow faces, behind the cube
        for p, n in M.STICKERS if faces else ():
            a = angle if p[ax] in layers else 0
            m = spin(n, ax, a)
            g = float_out(m, faces, far)
            if g and (p[ax] in layers) == late:
                paint(p, n, lambda q: [at([x + g * k for x, k in zip(spin(c, ax, a), m)]) for c in q])
    steps = (-1, 0, 1) if ax == 1 else (-1, 1)
    slabs = [(steps, True)] if layers == steps else [((c,), c in layers) for c in steps] if move else [((-1, 0, 1), False)]    # far to near
    for cs, turning in slabs:
        a = angle if turning else 0
        lo, hi = [-1.0, -1.5, -1.0], [1.0, 1.5, 1.0]
        if len(cs) == 1:
            lo[ax], hi[ax] = (cs[0] - .5, cs[0] + .5) if ax == 1 else (min(0, cs[0]), max(0, cs[0]))
        put = lambda q: [at(spin(c, ax, a)) for c in q]  # noqa: E731
        for k in range(3):
            for sign in (-1, 1):
                if sum(spin([sign if i == k else 0 for i in range(3)], ax, a)) > 1e-6:
                    i, j = (q for q in range(3) if q != k)
                    d.polygon(put([[(hi if sign > 0 else lo)[k] if q == k else (lo, hi)[e if q == i else g][q] for q in range(3)]
                                   for e, g in ((0, 0), (1, 0), (1, 1), (0, 1))]), fill=BODY)
        for p, n in M.STICKERS:
            if (not move or p[ax] in cs) and sum(spin(n, ax, a)) > 1e-6:
                paint(p, n, put)
    for a, b, two in arrows if not move else ():
        q, r = (at(G.centre(*t, G.far(t[1], faces) or 0)) for t in (a, b))
        arrow(d, q, r, two, u)
    small = font(18)
    if front and (place[2] > 60 or faces):             # not on the small goal: too tiny to read
        d.text((ox - 1.5 * s, oy + 2.15 * s), "front", font=small, fill=MUTED, anchor="mm")
    for name in faces if far == 1 else ():
        half = {"left": 1, "back": 1, "bottom": 1.5}[name]
        x, y = at([(half + G.FAR[name]) * k for k in G.HIDDEN[name]])
        dx, dy = {"left": (-.05, 2.17), "back": (.05, 2.17), "bottom": (-1.3, .85)}[name]
        d.text((x + dx * s, y + dy * s), name, font=small, fill=MUTED, anchor="mm")
    if label:
        d.text((ox, 84 * SS if place[2] > 60 else oy - 2.5 * s - 20 * SS), label, font=font(24), fill=INK, anchor="mm")


def bar(d, a, b, w, fill):
    """A thick line with round ends."""
    d.line((a, b), fill=fill, width=round(w))
    for x, y in (a, b):
        d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=fill)


def arrow(d, a, b, two, u):
    """The guide's purple arrow with a white edge; two: a head at each end."""
    t = math.atan2(b[1] - a[1], b[0] - a[0])
    co, si = math.cos(t), math.sin(t)
    tail = (a[0] + 12 * u * co, a[1] + 12 * u * si) if two else a
    for w, grow, fill in ((12.5, 3, "#ffffff"), (7.5, 0, PURPLE)):
        bar(d, tail, (b[0] - 12 * u * co, b[1] - 12 * u * si), w * u, fill)
        for (x, y), way in ((b, t), (a, t + math.pi))[:2 if two else 1]:
            size = (21 + 1.8 * grow) * u
            x, y = x + 1.6 * grow * u * math.cos(way), y + 1.6 * grow * u * math.sin(way)
            d.polygon([(x, y)] + [(x + size * math.cos(way + z), y + size * math.sin(way + z)) for z in (2.6, -2.6)], fill=fill)


ON_CUBE = ("new", "cyan", "there", "arrows", "ticks")


def frame(sc, move=None, part=0.0):
    """A picture to be drawn later (by any of the processes)."""
    return functools.partial(render, {**sc, "goal": sc["goal"] and dict(sc["goal"])}, move, part)


def render(sc, move, part):
    im = LOOK.background(W * SS, H * SS).copy()
    d = ImageDraw.Draw(im)

    def centred(y, s, f, fill=INK):
        d.text((W / 2 * SS, y * SS), s, font=f, fill=fill, anchor="mm")
    if sc["card"]:                         # the opening: big words beside the cube, in place of the title
        rows = sc["card"].split("|")
        for i, ln in enumerate(rows):
            d.text((610 * SS, (312 + 76 * (i - (len(rows) - 1) / 2)) * SS), ln, font=font(58, True), fill=INK, anchor="lm")
    else:
        centred(42, sc["title"], font(38, True))
    draw_cube(im, d, sc["state"], sc["mode"], move, part, place=sc["place"], faces=sc["faces"], far=sc["far"], **{k: sc[k] for k in ON_CUBE})
    if sc["goal"]:
        draw_cube(im, d, **sc["goal"])
    if sc["moves"]:                        # the moves, the one being done in blue
        f, gap = font(34, True), 14 * SS
        ws = [d.textlength(t, font=f) for t in sc["moves"]]
        x = W / 2 * SS - (sum(ws) + gap * (len(ws) - 1)) / 2
        for i, (t, w) in enumerate(zip(sc["moves"], ws)):
            d.text((x, 590 * SS), t, font=f, fill=HOT if i == sc["at"] else INK if i > sc["at"] else GREY, anchor="lm")
            x += w + gap
    for i, ln in enumerate(sc["text"].split("|")):
        centred(653 + 36 * i, ln, font(29))
    contact.on_video(d, W, H, SS, font)
    logo_on.video(im, SS)
    return im.resize((OW, OH), Image.LANCZOS).tobytes()


# ---- the script ----------------------------------------------------------------------------------
def solve_line(step):
    for ln in open(os.path.join(HERE, "solve.txt"), encoding="utf-8"):
        name, _, rest = ln.strip().partition(" ")
        if name == step:
            return rest
    sys.exit(f"solve.txt has no line {step!r}")


def start(what):
    """solved, solve (the scramble of solve.txt), solve_step2a (its cube after step 2a), or "picture two-1 2" (that cube of the guide's
    picture); then turns."""
    name, _, turns = what.partition(" ")
    if name == "picture":
        return picture(turns)[0]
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


def followed(st, words):
    """Stickers by where they are now: "UFL UFR" two whole pieces, "UFL:L" only the sticker on the left side; "none"."""
    out = set()
    for w in words.split() if words != "none" else ():
        at, _, sides = w.partition(":")
        p = M.place(at)
        out |= {id_(st, p, n) for n in M.faces(p) if not sides or M.LETTER[n] in sides}
    return out


def soft(t):
    return t * t * (3 - 2 * t)


def between(a, b, t):
    return tuple(x + (y - x) * soft(t) for x, y in zip(a, b))


def film(emit, secs, pic):
    """pic(t) for t from 0 to 1, over this many seconds."""
    n = round(secs * FPS)
    for i in range(n if emit else 0):
        emit(pic((i + 1) / n), 1)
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
    """From picture a to picture b. Only the cubes change softly: all words are those of b at once, for two texts on each other can't
    be read (check.py --words)."""
    (was, *turn), sc = last_of(a).args, last_of(b).args[0]
    was = {**was, **{k: sc[k] for k in WORDS}}
    if was["goal"] and sc["goal"]:
        was["goal"] = {**was["goal"], "label": sc["goal"].get("label", "")}
    a = functools.partial(render, was, *turn)
    return lambda t: functools.partial(mix, a, b, t)


def bare(sc):
    """No marks on our cube."""
    sc.update(new=(), cyan=(), there=(), arrows=())


def show_picture(emit, sc, words):
    """The guide's picture beside the cube; stops if our cube is another case, or is held in another way. "off": the cube alone."""
    if words == "off":
        old = frame(sc)
        sc["goal"] = None
        t0 = film(emit, 0.4, fade(old, frame(sc)))
        place, sc["place"] = sc["place"], spot(ONE, sc["faces"])
        return t0 + film(emit, 0.6, lambda t: frame({**sc, "place": between(place, sc["place"], t)}))
    st, marks, show, faces = picture(words)
    if not like(words.split()[0], sc["state"], st):
        sys.exit(f"the cube does not match picture {words}")
    seen = show or (lambda *a: True)
    other = any(seen(st, p, n) and id_(st, p, n)[1] != id_(sc["state"], p, n)[1] for p, n in M.STICKERS)
    t0, place, old, goes = 0, sc["place"], frame(sc), spot(LEFT, sc["faces"])
    if place != goes:
        t0 = film(emit, 0.6, lambda t: frame({**sc, "place": between(place, goes, t)}))
        sc["place"] = goes
        old = frame(sc)
    sc["goal"] = dict(state=st, mode="all", show=show, new={id_(st, *t) for t in stickers_of(marks.get("pink", ()))},
                      cyan={id_(st, *t) for t in stickers_of(marks.get("cyan", ()))}, arrows=marks.get("arrows", ()),
                      ticks=bool(marks.get("ticks")), faces=faces, place=spot(PICTURE, faces),
                      label="the guide's picture" + (", in other colours" if other else ""))       # or a beginner looks for our colours
    return t0 + film(emit, 0.6, fade(old, frame(sc)))


def show_shadows(emit, sc, faces):
    """The named hidden faces (left, back, bottom) float out from behind the cube; none: back in."""
    base, t0 = LEFT if sc["goal"] else ONE, 0
    if sc["faces"] and faces != sc["faces"]:
        place = sc["place"]
        t0 = film(emit, 1, lambda t: frame({**sc, "arrows": (), "place": between(place, base, t), "far": 1 - soft(t)}))
        sc["faces"], sc["place"] = (), base
    if faces and faces != sc["faces"]:
        sc["faces"], sc["far"] = faces, 1.0
        place, sc["place"] = sc["place"], spot(base, faces)
        t0 += film(emit, 1.2, lambda t: frame({**sc, "place": between(place, sc["place"], t), "far": 1.0 if t == 1 else soft(t)}))
    return t0


def show_goal(emit, sc, step, secs):
    """The cube splits in two; on the right the step's new pieces fade in at their goal places; the goal shrinks; then the same pieces
    get their colour on the left (Boaz's idea for the bandaged 5x5, 2026-12-21)."""
    if sc["faces"]:
        sys.exit("shadows off before a goal")
    end, (mode, new), old = M.run(solve_line(step), sc["state"]), GOALS[step], BEFORE[step]
    bare(sc)
    copy = dict(state=sc["state"], mode=sc["mode"])
    t0 = film(emit, 1, lambda t: frame({**sc, "place": between(ONE, LEFT, t), "goal": {**copy, "place": between(ONE, RIGHT, t)}}))
    goal = dict(state=end, mode=mode, new=new, label="the goal", place=RIGHT)
    sc["place"], sc["goal"] = LEFT, {**copy, "place": RIGHT}
    if emit:
        empty, full = frame({**sc, "goal": {**goal, "mode": old, "new": ()}}), frame({**sc, "goal": goal})
        film(emit, 0.6, fade(frame(sc), empty))
        film(emit, secs * 0.55, fade(empty, full))
        emit(full, round(secs * 0.45 * FPS))
    t0 += 0.6 + (round(secs * 0.55 * FPS) + round(secs * 0.45 * FPS)) / FPS
    t0 += film(emit, 1, lambda t: frame({**sc, "place": between(LEFT, BESIDE, t), "goal": {**goal, "place": between(RIGHT, SMALL, t)}}))
    sc["place"], sc["goal"] = BESIDE, {**goal, "place": SMALL}
    before = frame(sc)
    sc["mode"], sc["new"] = mode, new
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
    t0 = 0.7 + film(emit, 1.2, lambda t: frame({**sc, "place": between(BESIDE, ONE, t), "goal": {**goal, "place": between(SMALL, ONE, t)}}))
    both = frame({**sc, "place": ONE, "goal": {**goal, "place": ONE, "label": ""}})
    sc["place"], sc["goal"] = ONE, None
    bare(sc)
    return t0 + film(emit, 0.5, fade(both, frame(sc)))


@functools.lru_cache(None)
def hebrew():
    """{English sentence: Hebrew} of hebrew.txt."""
    lines = [x for x in open(os.path.join(HERE, "hebrew.txt"), encoding="utf-8").read().splitlines() if x and x[0] != "#"]
    return dict(zip(lines[::2], lines[1::2]))


def guessed(sentence):
    """How long a sentence will take, in English or in Hebrew, whichever is longer: reckoned from its letters, as in the 2x2's videos."""
    he = hebrew().get(sentence, "")
    return max(0.8 + 0.058 * len(sentence), 0.3 + 0.085 * len(he.replace("2x2x3", "שתיים על שתיים על שלוש")))


LENGTHS = os.path.join(HERE, "sound", "lengths.json")


class Guess(dict):
    """The seconds of a sentence that has no voice yet."""
    __missing__ = staticmethod(guessed)


@functools.lru_cache(None)
def spoken():
    """{sentence: seconds}, the longer of its two voices. A sentence that is new, or whose Hebrew has changed, is guessed."""
    if not os.path.exists(LENGTHS):
        return Guess()
    return Guess({w: max(en, he) for w, (en, he, words) in json.load(open(LENGTHS, encoding="utf-8")).items() if hebrew().get(w) == words})


def play(script, emit=None, lengths=None):
    """Runs the script; emit(picture, frames) gets every picture. Returns (seconds, [(when, kind, words)]).
    lengths: the seconds of every sentence, if not those of its voices."""
    lengths = spoken() if lengths is None else lengths
    sc = {"title": "", "text": "", "card": "", "mode": "all", "state": M.SOLVED, "moves": [], "at": 0, "new": (), "cyan": (), "there": (),
          "arrows": (), "ticks": False, "place": ONE, "goal": None, "faces": (), "far": 1.0}
    speed, secs, quiet, log, last, during = 0.6, 0.0, 0.0, [], [None], False
    put = emit
    if put:
        def emit(pic, n):
            last[0] = pic
            put(pic, n)

    def finish():
        """Hold the picture until the sentence is over."""
        n = 0 if during else max(0, math.ceil((quiet - secs) * FPS))
        if n and emit:
            emit(frame(sc), n)
        return secs + n / FPS
    for no, line in enumerate(open(script, encoding="utf-8"), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        stop = lambda why: sys.exit(f"{os.path.basename(script)} line {no}: {why}")  # noqa: E731, B023
        cmd, _, arg = line.partition(" ")
        during = cmd == "during"           # "during shadows bottom", "during picture ...": it comes while the sentence is said
        if during:
            cmd, _, arg = arg.partition(" ")
            if cmd not in ("shadows", "picture"):
                stop("only shadows and picture can come during a sentence")
        if cmd == "title":
            secs = finish()
            sc["title"] = arg
            log.append((secs, cmd, arg))
        elif cmd == "text":
            secs = finish()
            for wide, row in zip(SUB_WIDE, arg.split("|")):
                if font(29).getlength(row) / SS > wide:
                    stop(f"too wide: {row!r}")
            if arg.count("|") > 1:
                stop("more than two lines")
            quiet = secs + lengths[arg] + 0.7
            log.append((secs, cmd, arg))
            sc["text"], sc["moves"] = arg, []
            if not sc["goal"]:
                bare(sc)
        elif cmd == "card":                # big words, the cube on the left; "card off": the cube alone again
            secs = finish()
            sc["card"], sc["place"] = ("", ONE) if arg == "off" else (arg, LEFT)
        elif cmd == "colour":
            sc["mode"] = arg
        elif cmd == "show":
            secs = finish()                # the old cube stays until its text has been said
            sc["state"], sc["moves"] = start(arg), []
            bare(sc)
        elif cmd == "same":                # stops if the cube isn't this one: our slow turns end where the story's do
            if sc["state"] != start(arg):
                stop(f"the cube is not {arg!r}")
        elif cmd == "outline":
            sc["new"] = followed(sc["state"], arg)
        elif cmd == "cyan":
            sc["cyan"] = followed(sc["state"], arg)
        elif cmd == "marks":               # marks two-1 2 = the outlines and arrows of the guide's picture, on our cube, which is that cube
            st, marks = picture(arg)[:2]
            if st != sc["state"]:
                stop(f"the cube is not that of picture {arg}")
            sc.update(new={id_(st, *t) for t in stickers_of(marks.get("pink", ()))}, there=stickers_of(marks.get("cyan", ())),
                      arrows=marks.get("arrows", ()))
        elif cmd == "arrow":               # arrow UFR:U UBR:U = these two change places
            a, b = ((M.place(w[:-2]), M.NORMAL[w[-1]]) for w in arg.split())
            sc["arrows"] = ((a, b, True),)
        elif cmd == "ticks":               # ticks on = a tick on each middle piece that fits, as in the guide
            sc["ticks"] = arg == "on"
        elif cmd == "goal":
            sc["moves"] = []
            step, t = arg.split()
            secs += show_goal(emit, sc, step, float(t))
        elif cmd == "shadows":             # shadows left back = these hidden faces beside the cube; shadows off
            secs = finish()
            sc["moves"] = []
            faces = () if arg == "off" else tuple(arg.split())
            if set(faces) - set(G.HIDDEN):
                stop(f"no hidden face {arg!r}")
            secs += show_shadows(emit, sc, faces)
        elif cmd == "picture":
            secs = finish()
            sc["moves"] = []
            secs += show_picture(emit, sc, arg)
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
        elif cmd in ("do", "demo", "play"):
            sc["there"] = ()
            if cmd != "play":              # written under the cube, one by one, after we have said it
                moves = sc["moves"] = arg.split()
                if cmd == "demo":          # how the cube turns, shown on a solved one: no sequence of a step
                    if sc["state"] not in around_solved():
                        stop("demo is only for the solved cube")
                elif not one_layer(moves) and not page_says(sc["state"], arg):
                    stop(f"the page doesn't say {arg} for this cube")
                sc["at"] = -1
                log.append((secs, cmd, arg))
                secs = finish()
                log.append((secs, "turns", arg))
                each = [max(2, round(speed * FPS * (1.5 if moves[0][0] in "yz" else 1)))] * len(moves)
            else:                          # a whole step of solve.txt, quickly, the moves not written
                step, _, total = arg.partition(" ")
                moves, sc["moves"] = solve_line(step).split(), []
                ends = [round(float(total) * FPS * (i + 1) / len(moves)) for i in range(len(moves))]
                each = [max(1, b - a) for a, b in zip([0] + ends, ends)]
                for i, mv in enumerate(moves):     # turning the whole cube: slow enough to see
                    if mv[0] in "yz":
                        each[i] = max(each[i], round(FPS * (1.2 if mv[0] == "z" else 0.6)))
            ticks = sc["ticks"]            # in the middle of a sequence a tick says nothing
            sc["ticks"] = ticks and one_layer(moves) and moves[0][0] in "Ey"
            for sc["at"], mv in enumerate(moves):
                n = each[sc["at"]]
                secs += n / FPS
                for i in range(n if emit else 0):
                    emit(frame(sc, mv, soft(min(1, (i + 1) / (n * 0.85)))), 1)      # a short rest after each turn
                sc["state"] = M.run(mv, sc["state"])
                sc["arrows"] = ()
            sc["at"] += 1
            sc["ticks"] = ticks
            if sc["goal"] and cmd == "play":
                secs += merge(emit, sc)
        else:
            stop(f"unknown command {cmd!r}")
    during = False
    secs = finish()
    solved = all(len({c for (_, m), c in zip(M.STICKERS, sc["state"]) if m == n}) == 1 for n in M.NORMAL.values())
    print(f"{os.path.basename(script)}: moves ok, {secs:.1f} s; the cube at the end: {'solved' if solved else 'not solved'}", flush=True)
    return secs, log


FRAMES = []                               # (picture, how many frames it stays)


def draw_some(first):
    return [pic() for pic, _ in FRAMES[first:first + 8]]


def in_order(pool, ahead):
    """All the pictures, in order; only a few are drawn ahead, or a fast computer fills its memory."""
    waiting = collections.deque()
    for first in range(0, len(FRAMES), 8):
        waiting.append(pool.apply_async(draw_some, (first,)))
        if len(waiting) >= ahead:
            yield from waiting.popleft().get()
    while waiting:
        yield from waiting.popleft().get()


def main():
    script = os.path.abspath(sys.argv[1])
    if "--check" in sys.argv:
        for when, kind, words in play(script)[1]:
            if kind != "turns":
                print(f"{int(when) // 60}:{int(when) % 60:02d}  {kind:5}  {words}")
        return
    out = os.path.join(sys.argv[2], os.path.splitext(os.path.basename(script))[0] + ".mp4")
    length, log = play(script, lambda pic, n: FRAMES.append((pic, n)))
    new = [w for _, kind, w in log if kind == "text" and w not in spoken()]
    if new:
        sys.exit("no voice yet, run voice.py:\n" + "\n".join(new))
    total = sum(n for _, n in FRAMES) / FPS
    if abs(total - length) > 0.1:
        sys.exit(f"the pictures last {total:.2f} s, the script counts on {length:.2f} s")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS),
                           "-i", "-", "-i", os.path.join(HERE, "sound", os.path.splitext(os.path.basename(script))[0] + ".m4a"), "-map", "0:v",
                           "-map", "1:a", "-c:a", "copy", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                           out], stdin=subprocess.PIPE)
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
    main()
