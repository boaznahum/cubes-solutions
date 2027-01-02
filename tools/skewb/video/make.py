"""Makes a drawn Skewb video from a small script file (commands: README.md).

    python3 make.py part1-story.txt --check       # checks the moves and guesses the length
    python3 make.py part1-story.txt OUTDIR        # the drawn film, with the English voice of sound/: OUTDIR/part1-story.mp4

Needs Pillow and ffmpeg. Turns and colours come from guides/skewb/model.py, the guide's pictures and the shape from its figures.py. How
long a sentence stays: as long as the longer of its two voices (sound/lengths.json, by voice.py).
The commands and the timing are those of tools/2x2x3/video/make.py; the Skewb, its turns round a corner and the guide's pictures are its own.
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
GUIDE = os.path.join(TOOLS, "..", "guides", "skewb")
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
ONE = (W / 2, 312, 122)                   # one Skewb alone: its middle and size (half the width of a side is 1)
LEFT, RIGHT = (345, 312, 112), (935, 312, 112)    # split in two: the Skewb, and its copy that becomes the goal
BESIDE, SMALL = (545, 312, 122), (1085, 235, 62)  # the goal shrunk, the Skewb beside it
PICTURE = (950, 312, 112)                 # the guide's picture, the Skewb on the left
ROOM = (102, 540)                         # from here to here a Skewb with its shadow faces may go, up and down
SUB_WIDE = (1200, 870)                    # how wide the first and the second line of a subtitle may be (the address is in the corner)
CASES = G.cheat_cases()                   # the guide's pictures: {name: (words, moves, state, options of its cube(), arrows)}

id_ = lambda st, pl: (frozenset([st[pl]]) if pl[0] in M.FACES else frozenset(M.colours_of(st, pl[0])), st[pl])  # noqa: E731
ALL = [id_(M.SOLVED, pl) for pl in M.PLACES]         # a sticker that we can follow: its piece (by its colours), its colour
CENTRES = {t for t in ALL if len(t[0]) == 1}
WHITE = {t for t in ALL if M.D in t[0]}              # the white corners and the white centre
CORNERS = {t for t in ALL if len(t[0]) == 3}
THREE = CORNERS | {t for t in CENTRES if t[1] in (M.D, M.U)}
MODES = {"none": set(), "step1": WHITE, "step2": CORNERS | WHITE, "step3": THREE, "step4": set(ALL), "all": set(ALL)}     # in colour, as
GOALS = {"1": ("step1", WHITE), "2": ("step2", CORNERS - WHITE), "3": ("step3", {t for t in CENTRES if t[1] == M.U}),     # in the guide
         "4": ("step4", {t for t in CENTRES if t[1] not in (M.D, M.U)})}
SEEN = {"1": ("left", "back", "bottom"), "2": ("left", "back"), "3": (), "4": ("left", "back")}      # the hidden faces that a goal shows
BEFORE = {"1": "none", "2": "step1", "3": "step2", "4": "step3"}
STEPS = ("1", "2", "3", "4")
WHOLE = {"y": "turn left", "y'": "turn right", "y2": "half round", "side": "lay it on its side"}     # never letters, as on the page


# ---- what the page says about a Skewb -----------------------------------------------------------
SIDES = (M.F, M.R_, M.B, M.L_)


def matching(st, of=SIDES):
    """The centres that have the colour of the corners round them; none as long as the corners aren't done."""
    try:
        return {f for f in of if st[(f, f)] == M.f_colour(st, f)}
    except AssertionError:
        return set()


def corners_done(st):
    return all(len({st[(c, n)] for c in M.CORNERS if M.dot(c, n) > 0}) == 1 for n in M.FACES)


def wanted(st):
    """Step 1: the corner for the bottom front right; None for the first one, which may be any white corner."""
    done = st[(M.D, M.D)] == M.D and st[(M.DLF, M.D)] == M.D
    return M.needed(st) if done else None


def comes(st, where):
    """Is a corner that we want now at this place?"""
    here, want = M.colours_of(st, where), wanted(st)
    return st[(M.D, M.D)] == M.D and M.D in here and want in (None, here)


def yellows(st):
    """How step 2 sees it: how many are up, and where the yellows of the two corners on the right face."""
    return M.yellow_up(st), M.facing(st, M.URF, M.U), M.facing(st, M.URB, M.U)


def page_says(st, seq):
    """Is this the sequence of the page for this Skewb, held as the page wants it?"""
    if seq == M.FROM_BACK:
        return wanted(st) is not None and comes(st, M.DLB)
    if seq in M.BRING.values():
        return comes(st, next(M.NAMED[w] for w, q in M.BRING.items() if q == seq))
    for face, q in M.TWIST.items():
        if seq == q:
            return comes(st, M.DRF) and M.facing(st, M.DRF, M.D) == face
    if seq == M.SLEDGE:
        up, one, two = yellows(st)
        return M.white_face_done(st) and ((up == 0 and one == two == M.R_) or (up == 2 and one == M.F))
    if seq == M.STAR and corners_done(st):
        if st[(M.D, M.D)] == M.D:          # step 3
            return st[(M.B, M.B)] == M.U
        if {st[(M.L_, M.L_)], st[(M.R_, M.R_)]} != {M.D, M.U}:
            return False
        right = matching(st, M.SIDES4)     # step 4, on its side: none matches, or one, at the bottom, and the top has the front's colour
        return not right or (right == {M.D} and st[(M.U, M.U)] == M.f_colour(st, M.F))
    return False


def one_turn(moves):
    """A turn of the whole puzzle: no sequence."""
    return len(moves) == 1 and moves[0] in WHOLE


@functools.lru_cache(None)
def around_solved():
    """The solved Skewb, and those one move away from it."""
    return [M.run(mv) for mv in ("", *M.WORDS, *WHOLE)]


def like(name, a, b):
    """Is Skewb a in the same case as the guide's picture b, and held the same way?"""
    if name.startswith("s1"):
        return page_says(a, CASES[name][1])
    if name.startswith("s2"):
        return yellows(a)[:2 if name == "s2-two" else 3] == yellows(b)[:2 if name == "s2-two" else 3]
    if name == "s3":
        return corners_done(a) and a[(M.B, M.B)] == M.U
    if name == "s4-none":
        return a[(M.U, M.U)] == M.U and not matching(a)
    laid = matching(a, M.SIDES4) == {M.D} and a[(M.D, M.D)] != M.D       # on its side, the centre that matches at the bottom
    return laid and a[(M.U, M.U)] == M.f_colour(a, M.F if name == "s4-go" else M.B)


# ---- drawing -------------------------------------------------------------------------------------
@functools.lru_cache(None)
def font(size, bold=False):
    return ImageFont.truetype(os.path.join(FONTS, "Inter-Bold.otf" if bold else "Inter-Regular.otf"), size * SS)


EYE = tuple(a * b - c * e for a, b, c, e in ((G.FACE_E1[1], G.FACE_E2[2], G.FACE_E1[2], G.FACE_E2[1]),       # from the puzzle to us
                                             (G.FACE_E1[2], G.FACE_E2[0], G.FACE_E1[0], G.FACE_E2[2]),
                                             (G.FACE_E1[0], G.FACE_E2[1], G.FACE_E1[1], G.FACE_E2[0])))
POLY = {pl: G.sticker_poly(pl) for pl in M.PLACES}
TILE = {pl: G.shrink(q, 0.9) for pl, q in POLY.items()}
LINE = {pl: G.shrink(q, 0.94) for pl, q in POLY.items()}
CUTS = {a: [v for v in ((x, y, z) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1))
            if M.dot(v, a) == 0 and sorted(map(abs, v)) == [0, 1, 1]] for a in M.MOVES.values()}      # where a turn cuts it: a hexagon


def turn_of(move):
    """(the axis, does the whole puzzle turn?, the angle; plus = against the clock seen from the axis' end)."""
    third = 2 * math.pi / 3
    if move[0] in M.MOVES and move not in WHOLE:
        return M.MOVES[move[0]], False, third if move.endswith("'") else -third
    return {"y": (M.U, True, -math.pi / 2), "y'": (M.U, True, math.pi / 2), "y2": (M.U, True, -math.pi), "side": (M.F, True, -math.pi / 2)}[move]


def spin(v, axis, a):
    """v turned round the axis by the angle a."""
    n = math.sqrt(M.dot(axis, axis))
    k = [x / n for x in axis]
    d, (x, y, z), co, si = sum(p * q for p, q in zip(k, v)), M.cross(k, v), math.cos(a), math.sin(a)
    return tuple(p * co + q * si + r * d * (1 - co) for p, q, r in zip(v, (x, y, z), k))


def room(faces):
    """How much place the Skewb takes with these shadow faces: left, right, up, down, in its own size."""
    return (2.75 if "left" in faces else 1.3, 3.05 if "back" in faces else 1.3,
            2.95 if "back" in faces else 1.95 if "left" in faces else 1.35, 3.85 if "bottom" in faces else 1.6)


def spot(base, faces):
    """Where a Skewb goes that has these shadow faces: smaller, and moved to make room for them."""
    if not faces:
        return base
    left, right, up, down = room(faces)
    s = min(base[2], (ROOM[1] - ROOM[0]) / (up + down), (580 if base[0] != W / 2 else 1100) / (left + right))
    return base[0] + (left - right) / 2 * s, ROOM[0] + up * s, s


def points(text):
    return [tuple(map(float, q.split(","))) for q in text.split()]


def draw_cube(im, d, state, mode, move=None, part=0.0, new=(), cyan=(), there=(), arrows=(), ticks=False, place=ONE, label="", faces=(),
              far=1.0, show=None, front=True, hint=False):
    """new, cyan: stickers that we follow, outlined; there: places outlined in cyan; show: the places of a picture of the guide that are
    grey; far: 0 to 1, how far the shadow faces can be seen; hint: the arrow of the turn that comes."""
    ox, oy, s = (v * SS for v in place)
    if move and part >= 1:
        state, move = M.run(move, state), None
    axis, whole, angle = turn_of(move) if move else (M.U, True, 0)
    angle *= part
    u = s / 62
    at = lambda v: G.proj(v, ox, oy, s)  # noqa: E731
    LOOK.shadow(im, ox, oy, s * 0.8, max(0.0, 1 - far * 1.3) if "bottom" in faces else 1.0)

    def paint(d, pl, put):
        t = id_(state, pl)
        d.polygon(put(POLY[pl]), fill=BODY, outline=BODY)
        d.polygon(put(TILE[pl]), fill=HEX[M.COLOUR[t[1]]] if (pl not in show if show is not None else t in MODES[mode]) else GREY)
        line = PINK if t in new else CYAN if t in cyan or pl in there else None
        return [(put(LINE[pl]), line)] if line else []

    def outlines(d, rows, thin=1.0):       # after all stickers, so that none covers them
        for w, ink in ((8, True), (5, False)):
            for q, line in rows:
                d.line(q + q[:2], fill=INK if ink else line, width=round(w * u * thin), joint="curve")
    if faces and far > 0:                  # the shadow faces, behind the Skewb; while it turns they are away
        layer = im.copy() if far < 1 else im
        e, rows = ImageDraw.Draw(layer) if far < 1 else d, []
        for name in faces:
            n = G.HIDDEN[name]
            for pl in M.PLACES:
                if pl[1] == n:
                    rows += paint(e, pl, lambda q: points(G.shadow_pts(q, n, ox, oy, s)))  # noqa: B023
        outlines(e, rows, 0.8)
        for name in faces:
            x, y = at([(1 + G.SHADOW_D[name]) * k for k in G.HIDDEN[name]])
            dx, dy = {"left": (0, -1.1), "back": (0, -1.1), "bottom": (1.15, .8)}[name]
            e.text((x + dx * s, y + dy * s - (12 * SS if dy < 0 else 0)), name, font=font(18), fill=MUTED, anchor="mm")
        if far < 1:
            im.paste(Image.blend(im, layer, far))
    for late in (False, True) if move and not whole else (True,):      # the half that stays, then the half that turns: it is nearer to us
        a = angle if late else 0
        put = lambda q: [at(spin(c, axis, a)) for c in q] if a else [at(c) for c in q]  # noqa: E731, B023
        rows = []
        if move and not whole:
            hexagon = sorted(CUTS[axis], key=lambda v: math.atan2(M.dot(v, M.cross(axis, CUTS[axis][0])), M.dot(v, CUTS[axis][0]) * math.sqrt(3)))
            d.polygon(put(hexagon), fill=BODY)
        for pl in M.PLACES:
            if move and not whole and (M.dot(pl[0], axis) > 0) != late:
                continue
            if sum(p * q for p, q in zip(spin(pl[1], axis, a), EYE)) > 1e-6:
                rows += paint(d, pl, put)
        outlines(d, rows)
    if ticks and not move:
        for f in matching(state, M.FACES) - {f for f in M.FACES if state[(f, f)] in (M.U, M.D)}:
            n = next((k for k, v in G.HIDDEN.items() if v == f), None)
            if n and n not in faces:
                continue
            (x, y), g = (points(G.shadow_pts([f], f, ox, oy, s))[0] if n else at(f)), u * (.85 if n else 1.1)
            a, b, c = (x - 11 * g, y + .5 * g), (x - 3 * g, y + 7.5 * g), (x + 12 * g, y - 7.5 * g)
            for w, fill in ((10, "#ffffff"), (5, INK)) if not n or far == 1 else ():
                bar(d, a, b, w * g, fill)
                bar(d, b, c, w * g, fill)
    for a, b in arrows if not move and (far == 1 or not faces) else ():
        arrow(d, *(points(G.shadow_pts([f], f, ox, oy, s))[0] if f in [G.HIDDEN[k] for k in faces] else at(f) for f in (a, b)), u)
    if hint and move in M.WORDS:
        turn_arrow(d, move, at, u)
    if front and (place[2] > 62 or faces):             # not on the small goal: too tiny to read
        d.text((ox - .95 * s, oy + 1.08 * s + 18 * SS), "front", font=font(20, True), fill=INK, anchor="mm")
    if label:
        d.text((ox, 84 * SS if place[2] > 62 or faces else oy - 1.35 * s - 20 * SS), label, font=font(24), fill=INK, anchor="mm")


def bar(d, a, b, w, fill):
    """A thick line with round ends."""
    d.line((a, b), fill=fill, width=round(w))
    for x, y in (a, b):
        d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=fill)


def arrow_line(d, pts, u):
    """The guide's purple arrow with a white edge, through these points."""
    (x0, y0), (x1, y1) = pts[-2:]
    t = math.atan2(y1 - y0, x1 - x0)
    tip = (x1 - 12 * u * math.cos(t), y1 - 12 * u * math.sin(t))
    for w, grow, fill in ((12.5, 3, "#ffffff"), (7.5, 0, PURPLE)):
        for a, b in zip(pts[:-1], [*pts[1:-1], tip]):
            bar(d, a, b, w * u, fill)
        size = (21 + 1.8 * grow) * u
        x, y = x1 + 1.6 * grow * u * math.cos(t), y1 + 1.6 * grow * u * math.sin(t)
        d.polygon([(x, y)] + [(x + size * math.cos(t + z), y + size * math.sin(t + z)) for z in (2.6, -2.6)], fill=fill)


def arrow(d, a, b, u):
    """From a centre to another, a little short of both middles."""
    t = math.atan2(b[1] - a[1], b[0] - a[0])
    gap = 12 * u
    arrow_line(d, [(a[0] + gap * math.cos(t), a[1] + gap * math.sin(t)), b], u)


def turn_arrow(d, mv, at, u):
    """The arrow of a move over the top front edge, beside the corner that turns (as arrow() in the guide's figures.py)."""
    cx = 0.5 if mv[0] == "R" else -0.5
    over = [(cx, 1.03, -0.15), (cx, 1.03, 0.55), (cx, 1.03, 1.03), (cx, 0.55, 1.03), (cx, -0.2, 1.03)]
    arrow_line(d, [at(v) for v in (over if G.is_down(mv) else over[::-1])], u)


ON_CUBE = ("new", "cyan", "there", "arrows", "ticks")


def frame(sc, move=None, part=0.0, **more):
    """A picture to be drawn later (by any of the processes)."""
    return functools.partial(render, {**sc, **more, "goal": sc["goal"] and dict(sc["goal"])}, move, part)


def render(sc, move, part):
    im = LOOK.background(W * SS, H * SS).copy()
    d = ImageDraw.Draw(im)

    def centred(y, s, f, fill=INK):
        d.text((W / 2 * SS, y * SS), s, font=f, fill=fill, anchor="mm")
    if sc["card"]:                         # the opening: big words beside the Skewb, in place of the title
        rows = sc["card"].split("|")
        for i, ln in enumerate(rows):
            d.text((610 * SS, (312 + 76 * (i - (len(rows) - 1) / 2)) * SS), ln, font=font(58, True), fill=INK, anchor="lm")
    else:
        centred(42, sc["title"], font(38, True))
    draw_cube(im, d, sc["state"], sc["mode"], move, part, place=sc["place"], faces=sc["faces"], far=sc["far"], hint=sc["hint"],
              **{k: sc[k] for k in ON_CUBE})
    if sc["goal"]:
        draw_cube(im, d, **sc["goal"])
    if sc["moves"]:                        # the moves, the one being done in blue, and above them its name
        f, gap = font(34, True), 18 * SS
        ws = [d.textlength(t, font=f) for t in sc["moves"]]
        x = W / 2 * SS - (sum(ws) + gap * (len(ws) - 1)) / 2
        for i, (t, w) in enumerate(zip(sc["moves"], ws)):
            d.text((x, 600 * SS), t, font=f, fill=HOT if i == sc["at"] else INK if i > sc["at"] else GREY, anchor="lm")
            x += w + gap
        if 0 <= sc["at"] < len(sc["names"]) and sc["names"][sc["at"]]:
            centred(564, sc["names"][sc["at"]], font(26, True), HOT)
    for i, ln in enumerate(sc["text"].split("|")):
        centred(653 + 36 * i, ln, font(29))
    contact.on_video(d, W, H, SS, font)
    logo_on.video(im, SS)
    return im.resize((OW, OH), Image.LANCZOS).tobytes()


def written(moves, st):
    """(what stands under the Skewb, the name of each move above it), as the page writes them: whole turns in words, a single move too."""
    row, names = [], []
    for mv in moves:
        stand = mv == "side" and st[(M.R_, M.R_)] == M.D and len(moves) == 1          # white comes to the bottom again
        word = M.WORDS.get(mv) or ("stand it up" if stand else WHOLE[mv])
        row.append(word if mv in WHOLE else f"{word} ({mv})" if len(moves) <= 3 else mv)
        names.append("" if mv in WHOLE else word)      # a whole turn is in words in the row already
        st = M.run(mv, st)
    return row, names if len(moves) > 3 else []


# ---- the script ----------------------------------------------------------------------------------
def solve_line(step):
    for ln in open(os.path.join(HERE, "solve.txt"), encoding="utf-8"):
        name, _, rest = ln.strip().partition(" ")
        if name == step:
            return rest
    sys.exit(f"solve.txt has no line {step!r}")


def start(what):
    """solved, solve (the scramble of solve.txt), solve_step2 (its Skewb after step 2), or "picture s2-two" (that of the guide's picture);
    then turns."""
    name, _, turns = what.partition(" ")
    if name == "picture":
        name, _, turns = turns.partition(" ")
        return M.run(turns, CASES[name][2])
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


def place_of(at):
    """URF or UFR: a corner; U: the centre of that face."""
    if at in M.FACE_BY_NAME:
        return M.FACE_BY_NAME[at]
    return next(c for c in M.CORNERS if set(M.cname(c)) == set(at))


def followed(st, words):
    """Stickers by where they are now: "ULF DRF" two whole corners, "URF:R" only its sticker on the right side, "U" the top centre; "none"."""
    out = set()
    for w in words.split() if words != "none" else ():
        at, _, sides = w.partition(":")
        p = place_of(at)
        out |= {id_(st, pl) for pl in M.PLACES if pl[0] == p and (not sides or M.FACE_NAME[pl[1]] in sides)}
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


WORDS = ("title", "card", "text", "moves", "names", "at")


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
    _, _, st, kw, _ = CASES[words]
    if not like(words, sc["state"], st):
        sys.exit(f"the Skewb does not match picture {words}")
    grey, faces = kw.get("grey", ()), kw.get("shadows", ())
    other = any(pl not in grey and st[pl] != sc["state"][pl] for pl in M.PLACES)
    t0, place, old, goes = 0, sc["place"], frame(sc), spot(LEFT, sc["faces"])
    if place != goes:
        t0 = film(emit, 0.6, lambda t: frame({**sc, "place": between(place, goes, t)}))
        sc["place"] = goes
        old = frame(sc)
    sc["goal"] = dict(state=st, mode="all", show=set(grey), new={id_(st, pl) for pl in M.PLACES if pl[0] in kw.get("track", ())},
                      faces=faces, place=spot(PICTURE, faces),
                      label="the guide's picture" + (", in other colours" if other else ""))       # or a beginner looks for our colours
    return t0 + film(emit, 0.6, fade(old, frame(sc)))


def show_shadows(emit, sc, faces):
    """The named hidden faces (left, back, bottom) come beside the Skewb; none: away. They are only there while
    it stands in its final place: at another size they would lie over the title or the subtitle (check.py --words)."""
    base, t0 = LEFT if sc["goal"] else ONE, 0
    if sc["faces"] and faces != sc["faces"]:
        place = sc["place"]
        t0 = film(emit, 1, lambda t: frame({**sc, "arrows": (), "place": between(place, base, max(0, t - .4) / .6), "far": 1 - soft(min(1, t / .4))}))
        sc["faces"], sc["place"] = (), base
    if faces and faces != sc["faces"]:
        sc["faces"], sc["far"] = faces, 1.0
        place, sc["place"] = sc["place"], spot(base, faces)
        t0 += film(emit, 1.2, lambda t: frame({**sc, "place": between(place, sc["place"], min(1, t / .6)), "far": soft(max(0, t - .6) / .4)}))
    return t0


def show_goal(emit, sc, step, secs):
    """The cube splits in two; on the right the step's new pieces fade in at their goal places; the goal shrinks; then the same pieces
    get their colour on the left (Boaz's idea for the bandaged 5x5, 2026-12-21)."""
    if sc["faces"]:
        sys.exit("shadows off before a goal")
    end, (mode, new), old = M.run(solve_line(step), sc["state"]), GOALS[step], BEFORE[step]
    bare(sc)
    faces = SEEN[step]
    big, small = spot(RIGHT, faces), spot(SMALL, faces)
    copy = dict(state=sc["state"], mode=sc["mode"])
    t0 = film(emit, 1, lambda t: frame({**sc, "place": between(ONE, LEFT, t), "goal": {**copy, "place": between(ONE, big, t)}}))
    goal = dict(state=end, mode=mode, new=new, label="the goal", place=big, faces=faces)
    sc["place"], sc["goal"] = LEFT, {**copy, "place": big}
    if emit:
        empty, full = frame({**sc, "goal": {**goal, "mode": old, "new": (), "far": 0.0}}), frame({**sc, "goal": goal})
        film(emit, 0.6, fade(frame(sc), empty))
        film(emit, secs * 0.45, fade(empty, full))
        emit(full, round(secs * 0.55 * FPS))
    t0 += 0.6 + (round(secs * 0.45 * FPS) + round(secs * 0.55 * FPS)) / FPS
    t0 += film(emit, 1, lambda t: frame({**sc, "place": between(LEFT, BESIDE, t), "goal": {**goal, "place": between(big, small, t)}}))
    sc["place"], sc["goal"] = BESIDE, {**goal, "place": small}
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
    t0 = 0.7 + film(emit, 1.2, lambda t: frame({**sc, "place": between(BESIDE, ONE, t), "goal": {**goal, "label": "", "far": max(0.0, 1 - 3 * t), "place": between(goal["place"], ONE, t)}}))
    both = frame({**sc, "place": ONE, "goal": {**goal, "place": ONE, "label": "", "faces": ()}})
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
    return max(0.8 + 0.058 * len(sentence), 0.3 + 0.085 * len(he))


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
    sc = {"title": "", "text": "", "card": "", "mode": "all", "state": M.SOLVED, "moves": [], "names": [], "at": 0, "hint": False, "new": (), "cyan": (), "there": (),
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
            sc["text"], sc["moves"], sc["names"] = arg, [], []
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
        elif cmd == "place":               # place DRF = this place in cyan, whatever lies there
            sc["there"] = {pl for w in arg.split() if w != "none" for pl in M.PLACES if pl[0] == place_of(w)}
        elif cmd == "arrows":              # arrows BU UF FB = a centre goes from the back to the top ...
            sc["arrows"] = [tuple(M.FACE_BY_NAME[x] for x in w) for w in arg.split()]
        elif cmd == "ticks":               # ticks on = a tick on each side centre that matches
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
                moves = arg.split()
                sc["moves"], sc["names"] = written(moves, sc["state"])
                if cmd == "demo":          # how the Skewb turns, shown on a solved one: no sequence of a step
                    if sc["state"] not in around_solved():
                        stop("demo is only for the solved cube")
                elif not one_turn(moves) and not page_says(sc["state"], arg):
                    stop(f"the page doesn't say {arg} for this cube")
                sc["at"] = -1
                log.append((secs, cmd, arg))
                secs = finish()
                log.append((secs, "turns", arg))
                each = [max(2, round(speed * FPS * {"y2": 1.5}.get(mv, 1.1 if mv in WHOLE else 1))) for mv in moves]
            else:                          # a whole step of solve.txt, quickly, the moves not written
                step, _, total = arg.partition(" ")
                moves, sc["moves"] = solve_line(step).split(), []
                ends = [round(float(total) * FPS * (i + 1) / len(moves)) for i in range(len(moves))]
                each = [max(1, b - a) for a, b in zip([0] + ends, ends)]
                for i, mv in enumerate(moves):     # turning the whole cube: slow enough to see
                    if mv in WHOLE:
                        each[i] = max(each[i], round(FPS * (0.6 if mv in ("y", "y'") else 1)))
            ticks, slow = sc["ticks"], cmd != "play"
            sc["ticks"] = ticks and one_turn(moves)       # in the middle of a sequence a tick says nothing
            sc["arrows"] = ()
            for sc["at"], mv in enumerate(moves):
                n = each[sc["at"]]
                secs += n / FPS
                for i in range(n if emit else 0):         # first the arrow of the turn, and a short rest after it
                    t = (i + 1) / n
                    far = max(0.0, 1 - 4 * t) if sc["at"] == 0 else 0.0                # the shadow faces are away while it turns
                    part = soft(min(1, max(0, (t - 0.25) / 0.65))) if slow and mv in M.WORDS else soft(min(1, t / 0.9))
                    emit(frame(sc, mv, part, far=far if sc["faces"] else sc["far"], hint=slow and part < 1), 1)
                sc["state"] = M.run(mv, sc["state"])
            sc["at"] += 1
            sc["ticks"] = ticks
            if sc["faces"]:
                secs += film(emit, 0.5, lambda t: frame(sc, far=soft(t)))
            if sc["goal"] and cmd == "play":
                secs += merge(emit, sc)
        else:
            stop(f"unknown command {cmd!r}")
    during = False
    secs = finish()
    solved = M.is_solved(sc["state"])
    print(f"{os.path.basename(script)}: moves ok, {secs:.1f} s; the Skewb at the end: {'solved' if solved else 'not solved'}", flush=True)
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
