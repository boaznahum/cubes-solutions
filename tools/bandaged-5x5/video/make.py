"""Makes a short video from a script file (see README.md for the commands).

    python3 make.py step1.txt            # writes step1.mp4 next to it
    python3 make.py step1.txt --check    # only checks the moves, no video
    python3 make.py step1.txt --real DIR           # with the realistic cube (see realistic.py): step1-real.mp4
    python3 make.py step1.txt --voice af_heart     # the texts read aloud (voice.py)
    python3 make.py step1.txt --sound-only OUT.mp4 # only the voice, with a small black picture: for --old-sound on another computer

Needs Pillow and ffmpeg. Every turn is checked on ../../../guides/bandaged-5x5/model.py.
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
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "bandaged-5x5"))
SCRIPT, CHECK = os.path.abspath(sys.argv[1]), "--check" in sys.argv
VOICE = sys.argv[sys.argv.index("--voice") + 1] if "--voice" in sys.argv else None
HOLD = False                              # with VOICE_OFF: hold every picture that may wait for the voice, so all are listed
VOICE_OFF = False                         # realistic.py: count the pictures without the voice
REAL = sys.argv[sys.argv.index("--real") + 1] if "--real" in sys.argv else None      # the folder of realistic.py
RAISED = 0.085 if REAL else 0             # the realistic tiles stand out: marks and arrows lie on top of them
HALF = "--half" in sys.argv               # turns drawn with 15 pictures a second, not 30: half the work for realistic.py
OLD_SOUND = "--old-sound" in sys.argv     # the sound of the finished PART.mp4 (for a computer without the voice)
SOUND_ONLY = sys.argv[sys.argv.index("--sound-only") + 1] if "--sound-only" in sys.argv else None
SAID = []                                 # (when, wav file) of every text read aloud
sys.argv = sys.argv[:1]
sys.path.append(os.path.join(HERE, "..", ".."))
import contact  # noqa: E402
import logo_on  # noqa: E402
import figures as G  # noqa: E402  (the guide's own lists of what is grey in each step)
import model as M  # noqa: E402

W, H, FPS, SS = 1280, 720, 30, 2          # SS: drawn this much bigger, then shrunk (smooth edges)
OW, OH = (1920, 1080) if REAL else (W, H)          # the size of the video
BG, INK, MUTED, BODY, HOT = "#fbfaf7", "#1f1f1c", "#6b6a64", "#26262a", "#1f62c8"
HEX = {"U": "#f2d21b", "D": "#ffffff", "F": "#2f7fd0", "B": "#2fa35f", "R": "#d8312c", "L": "#f08236"}
GREY = "#a9a7a0"
ONE = (W / 2, 325, 42)                    # one cube alone: its middle and size
LEFT, RIGHT = (345, 325, 40), (935, 325, 40)      # split in two: the cube, and its copy that becomes the goal
BESIDE, SMALL = (545, 325, 42), (1080, 250, 22)   # the goal shrunk, the cube beside it
SHADOWED = (640, 283, 29)                 # the cube with its shadow faces (left, back, bottom) round it
SHADOWED2, INSET = (395, 283, 29), (1010, 245, 20)      # the same with the guide's picture beside it
BOARDED = (325, 287, 29)                   # the same with the recipe and the case at the right
INSET6 = (1040, 262, 26)                  # step 6: no shadow faces, so both are bigger
SHADOW_D = 4.6                            # how far out they float, as in the guide's step 2 pictures
C30 = math.cos(math.radians(30))
YTEXT = "y: the whole cube turned like U, round the yellow-white axis: the right face comes to the front"

RECIPE = (("Colour", "green, blue, grey"), ("Side", "y"), ("Dw", "four positions"), ("Source", "does its case fit?"))
TINT = {"green": "#1a7f37", "blue": "#1f5fd6", "grey": "#6d6b64"}        # the guide's colours of the cases
MARK = {"free": "#00b8e6", "purple": "#a22be0", "red": "#e3001b", "yes": "#00b8e6", "no": "#e3001b"}
COLOURS = {"big3x3": {p for p in M.POSITIONS if M.kind(p) in ("corner", "midge", "centre")}, "all": set(M.POSITIONS), "none": set(), "yellow": G.YELLOW_LAYER, "step1": G.YELLOW_LAYER, "step2": G.TILES_KEEP,
           "step3": G.TILES_KEEP, "step4": G.STEP5A_SHOW, "step5": G.STEP4_KEEP | G.STEP5A_SHOW, "step6a": G.STEP5B_SHOW,
           "step6b": G.STEP5C_SHOW, "step6c": set(M.POSITIONS)}      # the pieces in colour, by where they belong
SOLVE = os.path.join(HERE, "solve.txt")   # one whole solve, a line per step (written by solve.py)


@functools.lru_cache(None)
def font(size, bold=False):
    names = [os.path.join(HERE, "fonts", "Inter-Bold.otf" if bold else "Inter-Regular.otf"),
             "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"]
    for n in names:
        try:
            return ImageFont.truetype(n, size * SS)
        except OSError:
            pass
    return ImageFont.load_default(size * SS)


F_TITLE, F_TEXT, F_MOVE, F_SMALL, F_LABEL = font(38, True), font(29), font(34, True), font(20), font(24)
F_CARD = font(58, True)


def spin(v, ax, a):
    i, j = [(1, 2), (2, 0), (0, 1)][ax]
    v = list(v)
    v[i], v[j] = v[i] * math.cos(a) - v[j] * math.sin(a), v[i] * math.sin(a) + v[j] * math.cos(a)
    return v


def between(a, b, t):
    """From place a to place b, starting and stopping softly."""
    t = t * t * (3 - 2 * t)
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def box(lo, hi):
    """The six sides of a box: (normal, corners)."""
    for ax in range(3):
        for side in (-1, 1):
            n = [0, 0, 0]
            n[ax] = side
            u, v = [k for k in range(3) if k != ax]
            q = []
            for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)):
                c = [0, 0, 0]
                c[ax], c[u], c[v] = (hi if side > 0 else lo)[ax], (lo, hi)[a][u], (lo, hi)[b][v]
                q.append(c)
            yield n, q


def tiles(state):
    """The stickers as (cells, normal, home sticker); a long tile is one tile of two cells."""
    loc, used, out = M.where(state), set(), []
    for a, b in M.BARS:
        for i in M.PIECE_ST[loc[a]]:
            n = M.STICKERS[i][1]
            j = M.SIDX.get((loc[b], n))
            if j is not None:
                used |= {i, j}
                out.append(((loc[a], loc[b]), n, state[i]))
    return out + [((p,), n, state[i]) for i, (p, n) in enumerate(M.STICKERS) if i not in used]


def draw_cube(d, state, colour, move=None, part=0.0, new=(), place=ONE, label="", lines=False,
              shadow=0.0, extra=(), marks=(), arrows=()):
    """shadow: how far out the left, back and bottom faces float, seen through the cube (0 = not drawn).
    extra: more pieces in colour. marks: (colour, cells) outlines at fixed places.
    arrows: pairs of tile places (face, side) that swap, or of positions: a small piece and where it goes."""
    ox, oy, s = place
    if REAL:                               # the realistic cube, drawn before by realistic.py
        import realistic
        realistic.paste(sys.modules[__name__], REAL, d._image, ox * SS, oy * SS, s * SS,
                        realistic.cube_key(sys.modules[__name__], state, colour, move, part, new, extra, shadow))
        small = font(max(12, round(s * 0.48)))
        d.text(((ox - 3.6 * s) * SS, (oy + 4.6 * s) * SS), "front", font=small, fill="#4a4944", anchor="mm")
        if label:
            d.text((ox * SS, (oy - (7.9 if shadow else 5.9) * s) * SS), label, font=F_LABEL, fill=INK, anchor="mm")

    def proj(v):
        if REAL:
            return realistic.on_screen(v, ox * SS, oy * SS, s * SS)
        x, y, z = v
        return (ox + (x - z) * C30 * s) * SS, (oy + ((x + z) / 2 - y) * s) * SS

    small = font(max(12, round(s * 0.48)))
    if not REAL:
        d.text(((ox - 3.6 * s) * SS, (oy + 4.6 * s) * SS), "front", font=small, fill=MUTED, anchor="mm")
    if label and not REAL:
        d.text((ox * SS, (oy - (8.4 if shadow else 5.7) * s) * SS), label, font=F_LABEL, fill=MUTED, anchor="mm")
    ax, layers, k = M.move_spec(move) if move else (0, frozenset(range(-2, 3)), 0)
    quarter = k - 4 if k == 3 else k
    if move and move.endswith("2"):       # a half turn goes the way the plain letter does
        quarter = 2 if M.move_spec(move[:-1])[2] == 1 else -2
    ang = quarter * math.pi / 2 * part
    slabs = []                             # runs of layers that move together, far to near
    for c in range(-2, 3):
        if slabs and (c in layers) == slabs[-1][1]:
            slabs[-1][0].append(c)
        else:
            slabs.append([[c], c in layers])
    ts, outline = tiles(state), []

    def paint(q, home, seen):
        hp, hn = M.STICKERS[home]
        inside = hp in COLOURS[colour] or hp in extra
        d.polygon(q, fill=HEX[M.FACE_OF[hn]] if inside else GREY)
        if hp in new:
            seen.append(q)

    def tile_quad(cells, n):
        lo2 = [min(c[i] for c in cells) - 0.44 + 0.94 * n[i] for i in range(3)]
        hi2 = [max(c[i] for c in cells) + 0.44 + 0.06 * n[i] for i in range(3)]
        for i in range(3):
            if n[i]:
                lo2[i] = hi2[i] = cells[0][i] + 0.5 * n[i]
        return next(q for m, q in box(lo2, hi2) if m == list(n))

    def orange(qs):                        # the pieces that have just got their colour, or are followed
        for q in qs:
            wide = 2 if colour == "all" else 1       # among all the colours it must stand out more
            d.line(q + q[:2], fill=INK, width=round(s * 0.19 * wide * SS), joint="curve")
            d.line(q + q[:2], fill="#ff8a00", width=round(s * 0.11 * wide * SS), joint="curve")

    if shadow:                             # a tile that turns out of sight leaves the cube's edge and flies to
        for want in () if REAL else (False, True):         # its shadow face, so nothing jumps; the turning layers on top
            seen = []
            for cs, turning in slabs:
                if turning != want:
                    continue
                a = ang if turning else 0

                def out(q, n):
                    m = spin(n, ax, a)
                    g = shadow * min(1, -sum(m))
                    return [proj([x + g * k for x, k in zip(spin(c, ax, a), m)]) for c in q]
                lo, hi = [-2.5] * 3, [2.5] * 3
                lo[ax], hi[ax] = cs[0] - 0.5, cs[-1] + 0.5
                for n, q in box(lo, hi):
                    if sum(spin(n, ax, a)) < -1e-6 and abs(q[0][[i for i in range(3) if n[i]][0]]) == 2.5:
                        d.polygon(out(q, n), fill=BODY)
                for cells, n, home in ts:
                    if cells[0][ax] in cs and sum(spin(n, ax, a)) < -1e-6:
                        paint(out(tile_quad(cells, n), n), home, seen)
            orange(seen)
        for name, n, dy in (("left", (-1, 0, 0), -3.6), ("back", (0, 0, -1), -3.6), ("bottom", (0, -1, 0), 3.4)):
            x, y = proj([(2.5 + shadow) * k for k in n])
            if shadow == SHADOW_D:
                d.text((x, y + dy * s * SS), name, font=small, fill="#4a4944" if REAL else MUTED, anchor="mm")
    for cs, turning in () if REAL else slabs:
        a = ang if turning else 0
        lo, hi = [-2.5] * 3, [2.5] * 3
        lo[ax], hi[ax] = cs[0] - 0.5, cs[-1] + 0.5
        for n, q in box(lo, hi):
            if sum(spin(n, ax, a)) > 1e-6:
                d.polygon([proj(spin(c, ax, a)) for c in q], fill=BODY)
        for cells, n, home in ts:
            if cells[0][ax] not in cs or sum(spin(n, ax, a)) <= 1e-6:
                continue
            paint([proj(spin(c, ax, a)) for c in tile_quad(cells, n)], home, outline)
    if lines and not move:
        for ax in range(3):                # each visible face, cut 2 + 1 + 2 both ways
            u, v = [k for k in range(3) if k != ax]
            for a, b in ((u, v), (v, u)):
                for cut in (-0.5, 0.5):
                    q = []
                    for e in (-2.5, 2.5):
                        c = [0, 0, 0]
                        c[ax], c[a], c[b] = 2.5 + RAISED, cut, e
                        q.append(proj(c))
                    d.line(q, fill=BODY, width=round(s * 0.26 * SS))
    orange(outline)
    for fill, cells, *only in () if move else marks:      # a two-cell shape, on every face it shows on, or only on one (see outlines())
        for n in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, 0, 0), (0, -1, 0), (0, 0, -1)):
            k = [i for i in range(3) if n[i]][0]
            on = [p for p in cells if p[k] == 2 * n[k]]
            if only and only[0] and M.FACE_OF[n] != only[0]:
                continue
            if on and (sum(n) > 0 or shadow):
                off = RAISED if sum(n) > 0 else shadow - RAISED
                q = [proj([x + off * m for x, m in zip(c, n)]) for c in tile_quad(on, n)]
                if only and only[1] != "bold":           # thin: a red outline to check; full: an occupied slot
                    kind = only[1]
                    d.line(q + q[:2], fill="#ffffff", width=round(s * (0.2 if kind == "thin" else 0.3) * SS), joint="curve")
                    d.line(q + q[:2], fill=fill, width=round(s * (0.11 if kind == "thin" else 0.13) * SS), joint="curve")
                    continue
                d.line(q + q[:2], fill="#ffffff", width=round(s * 0.36 * SS), joint="curve")
                d.line(q + q[:2], fill=fill, width=round(s * 0.2 * SS), joint="curve")
    for a, b in () if move else arrows:    # from tile to tile, bowed upwards
        single, colour = len(a) == 3, "#ff8a00" if len(a) == 3 else HOT
        ends = [(p, max((M.STICKERS[i][1] for i in M.PIECE_ST[p]), key=sum)) if single else tile_side(*p)
                for p in (a, b)]
        (x0, y0), (x1, y1) = [proj([x + (0.5 + (shadow - RAISED if sum(n) < 0 else RAISED)) * k for x, k in zip(p, n)])
                              for p, n in ends]
        flip = x0 > x1
        if flip:
            x0, y0, x1, y1 = x1, y1, x0, y0
        cx, cy = (x0 + x1) / 2 + (y1 - y0) * 0.18, (y0 + y1) / 2 - (x1 - x0) * 0.18
        curve = [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * cx + t * t * x1,
                  (1 - t) ** 2 * y0 + 2 * t * (1 - t) * cy + t * t * y1) for t in (i / 40 for i in range(41))]
        heads = [(curve[0], curve[4]), (curve[-1], curve[-5])]
        if single:
            heads = heads[:1] if flip else heads[1:]
        for fill, w in ((INK if single else "#ffffff", 0.34), (colour, 0.2 if single else 0.17)):
            d.line(curve[3:-3], fill=fill, width=round(s * w * SS), joint="curve")
            for (px, py), (qx, qy) in heads:
                g, h = math.atan2(py - qy, px - qx), s * SS * (0.75 if fill == colour else 0.95)
                px, py = px + (h - s * SS * 0.75) / 2 * math.cos(g), py + (h - s * SS * 0.75) / 2 * math.sin(g)
                d.polygon([(px, py)] + [(px - h * math.cos(g + e), py - h * math.sin(g + e)) for e in (-0.5, 0.5)],
                          fill=fill)


def tile_side(face, side):
    """The middle of a long tile's place on a side face, and the way that face looks."""
    w = G.place_wing(face, side)
    return [(x + y) / 2 for x, y in zip(w, G.PARTNER[w])], G.FACE_POS[face]


def centred(d, y, s, f, fill=INK, **more):
    d.text((W / 2 * SS, y * SS), s, font=f, fill=fill, anchor="mm", **more)


def frame(sc, move=None, part=0.0):
    """A picture to be drawn later (by any of the processes)."""
    return functools.partial(render, {**sc, "goal": sc["goal"] and dict(sc["goal"])}, move, part)


def chip(d, x, y, words, f, fill, ink="#ffffff"):
    """Words on a small coloured plate, left middle at (x, y); returns where it ends."""
    w = d.textlength(words, font=f) / SS
    d.rounded_rectangle([x * SS, (y - 13) * SS, (x + w + 16) * SS, (y + 13) * SS], 13 * SS, fill=fill)
    d.text(((x + 8) * SS, y * SS), words, font=f, fill=ink, anchor="lm")
    return x + w + 16


def board(d, sc):
    """The recipe, always at the same place, its line at work lit."""
    x0, y0, x1, y1 = 925, 78, 1262, 214
    d.rounded_rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], 10 * SS, fill="#ffffff", outline="#8d8b84", width=2 * SS)
    f, b = font(18), font(18, True)
    for i, (name, words) in enumerate(RECIPE, 1):
        y, lit = y0 + 4 + 32 * (i - 0.5), i == sc["board"]
        if lit:
            d.rounded_rectangle([(x0 + 5) * SS, (y - 15) * SS, (x1 - 5) * SS, (y + 15) * SS], 7 * SS, fill="#ffdf9e")
        d.text(((x0 + 14) * SS, y * SS), f"{i}  {name}", font=b, fill=INK, anchor="lm")
        if i > 1:
            d.text(((x0 + 112) * SS, y * SS), words, font=f, fill=INK, anchor="lm")
            continue
        x = x0 + 112
        for c in ("green", "blue", "grey"):
            if c == sc["tint"]:
                x = chip(d, x - 6, y, c, b, TINT[c]) + 10
            else:
                d.text((x * SS, y * SS), c, font=f, fill=MUTED, anchor="lm")
                x += d.textlength(c, font=f) / SS + 14


def wrapped(d, words, f, wide):
    rows = [""]
    for w in words.split():
        if d.textlength(f"{rows[-1]} {w}".strip(), font=f) > wide * SS:
            rows.append("")
        rows[-1] = f"{rows[-1]} {w}".strip()
    return rows


def case_name(d, cid, x, y, wide):
    """The number, the rank and the title of a case, as in the guide."""
    import step2_cases
    c = step2_cases.CASES[cid]
    d.ellipse([x * SS, (y - 17) * SS, (x + 34) * SS, (y + 17) * SS], fill=TINT[c["colour"]])
    d.text(((x + 17) * SS, y * SS), c["num"], font=font(21, True), fill="#ffffff", anchor="mm")
    rank, f = font(15, True), font(19, True)
    w = d.textlength(c["rank"], font=rank) / SS
    if wide > 400:                         # all in one row
        d.text(((x + 44) * SS, y * SS), c["title"], font=f, fill=INK, anchor="lm")
        at = x + 44 + d.textlength(c["title"], font=f) / SS + 12
    else:
        for i, row in enumerate(wrapped(d, c["title"], f, wide)):
            d.text((x * SS, (y + 34 + 24 * i) * SS), row, font=f, fill=INK, anchor="lm")
        at = x + 44
    d.rounded_rectangle([at * SS, (y - 12) * SS, (at + w + 16) * SS, (y + 12) * SS], 12 * SS, outline=BODY, width=SS)
    d.text(((at + 8) * SS, y * SS), c["rank"], font=rank, fill=BODY, anchor="lm")


@functools.lru_cache(12)
def guide_picture(cid, w, h):
    """The guide's own picture, as big as fits."""
    im = Image.open(os.path.join(HERE, "guide-pictures", cid + ".png")).convert("RGB")
    k = min(w * SS / im.width, h * SS / im.height)
    return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)


def card(im, d, cid, x0, y0, x1, y1, name=False):
    """The guide's picture on a white card."""
    import step2_cases
    d.rounded_rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], 12 * SS, fill="#ffffff",
                        outline=TINT[step2_cases.CASES[cid]["colour"]], width=3 * SS)
    top = y0 + 48 if name else y0 + 8
    if name:
        case_name(d, cid, x0 + 14, y0 + 28, x1 - x0)
    p = guide_picture(cid, x1 - x0 - 24, y1 - top - 8)
    im.paste(p, (round((x0 + x1) / 2 * SS - p.width / 2), round((top + y1 - 8) / 2 * SS - p.height / 2)))


def outlines(cid, state=None):
    """The guide's outlines of this case as marks; with the cube, the red ones that are taken stand out."""
    import step2_cases
    c, loc = step2_cases.CASES[cid], M.where(state or M.SOLVED)
    lie = {frozenset((loc[p], loc[q])) for p, q in M.EDGE_TILES} if state else set()
    red = [(MARK["red"], at, *((None, "bold") if frozenset(at) in lie else (face, "thin"))) for face, at in c["red"]]
    red.sort(key=lambda m: m[3] == "bold")
    out = []
    if c["purple"]:
        out.append((MARK["purple"], c["purple"][1]))
    if c["free"]:
        out.append((MARK["free"], c["free"][1]))
    return tuple(out + red)


def step2_down(case):
    """After the moves of case 10: purple round the tile that came down (in the green cases that slot was free)."""
    import step2_cases
    c = step2_cases.CASES.get(case[0]) if case else None
    return ((MARK["purple"], step2_cases.landed(case[0])),) if c and c["num"] == "10" else ()


def source(state, cid):
    """The pieces of the long tile that lies where this case has its source."""
    import step2_cases
    loc, at = M.where(state), set(step2_cases.CASES[cid]["tile"][1])
    return next((t for t in M.EDGE_TILES if {loc[p] for p in t} == at), None)


def render(sc, move, part):
    im = Image.new("RGB", (W * SS, H * SS), BG)
    if REAL:
        import realistic
        im.paste(realistic.background(W * SS, H * SS))
    d = ImageDraw.Draw(im)
    if sc["card"]:                         # the opening: big words beside the cube, in place of the title
        rows = sc["card"].split("|")
        for i, ln in enumerate(rows):
            d.text((600 * SS, (325 + 76 * (i - (len(rows) - 1) / 2)) * SS), ln, font=F_CARD, fill=INK, anchor="lm")
    else:
        centred(d, 42, sc["title"], F_TITLE)
    if sc["board"]:
        board(d, sc)
    if sc["big"]:                          # the guide's pictures instead of the cube: one, or two side by side
        if len(sc["big"]) == 1:
            card(im, d, sc["big"][0], 30, 108, 905, 604, True)     # under the logo (88 px since 2026-12-29, down to 102)
        else:
            card(im, d, sc["big"][0], 18, 226, 633, 604, True)
            card(im, d, sc["big"][1], 647, 226, 1262, 604, True)
    if sc["pic"]:                          # the guide's picture beside the cube
        case_name(d, sc["pic"], 662, 98, 250)
        card(im, d, sc["pic"], 655, 224, 1262, 562)
    for c in sc["row"]:                    # small cubes in a row, words under each
        below = c["below"].split("/")
        draw_cube(d, **{k: v for k, v in c.items() if k != "below"})
        for i, words in enumerate(below):
            d.text((c["place"][0] * SS, (c["place"][1] + 150 + 32 * i) * SS), words, font=font(23, not i), fill=INK, anchor="mm")
    if not sc["big"] and not sc["row"]:
        draw_cube(d, sc["state"], sc["colour"], move, part, sc["new"], sc["place"], lines=sc["lines"],
                  shadow=sc["shadow"], extra=sc["extra"], marks=sc["marks"], arrows=sc["arrows"])
    if sc["goal"]:
        draw_cube(d, **sc["goal"])
    if sc["inset"]:
        draw_cube(d, **sc["inset"])
    if sc["moves"]:                        # the moves, the one being done in blue
        gap, n = 14 * SS, len(sc["moves"])
        ws = [d.textlength(t, font=F_MOVE) for t in sc["moves"]]
        mid, y = (958, 588) if sc["board"] or sc["pic"] else (1010, 490 if sc["inset"] else 430) if sc["shadow"] else (W / 2, 578)     # the bottom face needs the room under the cube
        wide = not sc["board"] and sum(ws) + gap * (n - 1) > 2 * (W - 40 - mid) * SS           # too wide for its place: two rows
        rows = [range((n + 1) // 2), range((n + 1) // 2, n)] if wide else [range(n)]
        if sc["board"] and sum(ws) + gap * (n - 1) > 2 * (W - 40 - mid) * SS:                    # too wide beside the cube: only the
            ends = [i + 1 for i in range(n) if sc["moves"][i] == "y"]                            # side being done, up to its y
            rows = [r for r in map(range, [0] + ends, ends + [n]) if min(sc["at"], n - 1) in r]
        for row in rows:
            x = (2 * mid * SS - sum(ws[i] for i in row) - gap * (len(row) - 1)) / 2
            for i in row:
                d.text((x, y * SS), sc["moves"][i], font=F_MOVE,
                       fill=HOT if i == sc["at"] else INK if i > sc["at"] else GREY, anchor="lm")
                x += ws[i] + gap
            y += 46
    if any(t[0] == "y" for t in sc["moves"]):
        centred(d, 622, YTEXT, F_SMALL, HOT)
    elif sc["note"]:
        centred(d, 622, sc["note"], F_SMALL, HOT, features=["-calt"])     # a link: 5x5, not 5×5
    for i, ln in enumerate(sc["text"].split("|")):
        centred(d, 653 + 36 * i, ln, F_TEXT)
    contact.on_video(d, W, H, SS, font)
    logo_on.video(im, SS)
    return im.resize((OW, OH), Image.LANCZOS).tobytes()


def solve_line(step):
    for ln in open(SOLVE, encoding="utf-8"):
        name, _, rest = ln.strip().partition(" ")
        if name == step:
            return rest
    if step == "fix":                      # the end of the parity cube of step 6b
        return next(ln.split(" ", 3)[3] for ln in open(os.path.join(HERE, "step6_cubes.txt")) if ln.startswith("fix "))
    sys.exit(f"solve.txt has no line {step!r}")


def outlined(words, state):
    """The pieces to outline: "blocks U" = the long tiles that block U; "centres todo / x / t"; "case x-row4-R"; "tiles left / right / wrong / down"; "yellow blue red" = the corner or
    edge middle of these colours, with its long tile; "none"."""
    if words == ["none"]:
        return set()
    loc = M.where(state)
    if words[0] == "case":                 # step 4: the pieces now at a case's start and at its place on top
        places = next(c[2:4] for c in M.STEP5A if c[0] == words[1])
        return {p for p in M.POSITIONS if loc[p] in places}
    if words[0] == "centres":              # the small yellow pieces not on top yet, or what is at the top places
        if words[1] == "todo":
            return {p for p in M.TOP_CENTRES if loc[p][1] != 2}
        return {p for p in M.POSITIONS if loc[p] in M.TOP_CENTRES and M.kind(p) == words[1]}
    if words[0] == "tile":                 # step 2: the long tile that lies there ("tile F41 F42")
        import step2_cases
        at = set(step2_cases.cells(" ".join(words[1:]))[1])
        return set(next(t for t in M.EDGE_TILES if {loc[p] for p in t} == at))
    if words == ["tiles"]:                 # every long tile
        return {p for b in M.BARS for p in b}
    if words[0] == "tiles":                # the long tiles left or right of centre, or on a wrong face
        if words[1] == "eight":            # step 2: its 8 long tiles
            return set(G.EDGE_TILE)
        if words[1] == "down":             # step 2: the ones not up yet
            up = M.tile_places(state)
            return {p for t in M.EDGE_TILES if up[M.tile_place(t[0])] is None for p in t}
        import step3_cubes
        bad = step3_cubes.wrong_places(state)
        return {p for t in M.EDGE_TILES for at in [M.tile_place(loc[t[0]])] for p in t if loc[t[0]][1] == 2 and
                (at in bad if words[1] == "wrong" else at[1] == words[1][0].upper())}
    if words[0] == "blocks":
        ax, layers, _ = M.move_spec(words[1])
        return {p for b in M.BARS for p in b if len({loc[q][ax] in layers for q in b}) == 2}
    if words == ["white", "up"]:           # step 5: the white edge middles on top with white up
        return {p for p in M.POSITIONS if M.kind(p) == "midge" and p[1] == -2 and
                M.STICKERS[state[M.SIDX[(loc[p], (0, 1, 0))]] if loc[p][1] == 2 else 0][1] == (0, -1, 0) and loc[p][1] == 2}
    if words[0] in ("spot", "front"):      # step 6c: the piece now at a case's goal; the wrong small centres in front
        import step6_cubes as S
        if words[0] == "spot":             # (for 6a too)
            return {S.piece_at(state, S.CASES[words[1]][1])}
        want = S.face_colour(state, (0, 0, 2))
        cells = [c[1] for k, c in S.CASES.items() if k[:2] == "6c"]
        return {S.piece_at(state, c) for c in cells if S.face_colour(state, c) != want}
    if words == ["halves", "swapped"]:     # step 6b: the white edge halves not home
        import step6_cubes
        home = step6_cubes.hold(state)[1]
        return {p for p in G.WHITE_HALVES if loc[p] != home[p]}
    for p in M.POSITIONS:
        if M.kind(p) in ("corner", "midge") and sorted(M.COLOUR[M.FACE_OF[M.STICKERS[i][1]]] for i in M.PIECE_ST[p]) == sorted(words):
            return {p, G.PARTNER.get(p, p)}
    sys.exit(f"no piece {' '.join(words)}")


def start(what):
    if what == "solve":                    # the scramble solve.txt starts from
        what = solve_line("start")
    if what.startswith("tiles "):          # a cube ready for step 2, from its 8 long tiles (my_cube.py)
        sys.path.insert(0, os.path.join(HERE, ".."))
        import step2_photo_cube
        return step2_photo_cube.build([t.strip() for t in what[len("tiles "):].split(";")])
    if what.startswith("step2 "):          # the scramble full:1:48 with step 1 done, as step2_video_cases.py holds it
        import step2_cases
        _, i, *turns = what.split()
        return M.run(" ".join(turns), step2_cases.after_step1(i))
    if what.startswith("cube "):           # the real cube of a picture, then these turns
        _, cid, *turns = what.split()
        return M.run(" ".join(turns), real_cube(cid)) if turns else real_cube(cid)
    if what.startswith("solve_step"):      # the cube of solve.txt after step 1, 2, ..., then these turns
        done, _, turns = what[len("solve_step"):].partition(" ")
        st = start("solve")
        for ln in open(SOLVE, encoding="utf-8").read().splitlines()[1:]:
            name, _, seq = ln.partition(" ")
            st = M.run(seq, st)
            if name == done:
                return M.run(turns, st)
        sys.exit(f"solve.txt has no line {done!r}")
    name, _, turns = what.partition(" ")
    if name == "solved":
        st = M.SOLVED
    else:                                  # full:seed:number, a scramble of solve_test.py
        import solve_test as T
        kind, seed, i = name.split(":")
        st = T.make(kind, int(seed), int(i))
    return M.run(turns, st)


def real_cube(cid):
    """The real cube of step3_cubes.txt, step4_cubes.txt or step6_cubes.txt for this picture, held as in the picture; of
    step 2: "1-R:2", "red-1-R" (see step2_cases.py)."""
    import step2_cases
    if step2_cases.cube(cid):
        return start(step2_cases.cube(cid))
    for name in ("step3_cubes.txt", "step4_cubes.txt", "step6_cubes.txt"):
        for ln in open(os.path.join(HERE, name), encoding="utf-8"):
            name, _, scramble, moves = ln.strip().split(" ", 3)
            if name == cid:
                return start(f"{scramble} {moves.partition(' ; ')[0]}")
    sys.exit(f"no real cube {cid!r}")


def match_swap(sc, cid):
    """Step 3: the guide's picture of this swap (L-back, L-left, R-back, R-right, double) small beside the
    cube; on both, the tiles it swaps outlined in orange, and an arrow for each swap."""
    import step3_cubes
    pairs = step3_cubes.PLACES[cid]
    spots = [w for pair in pairs for t in pair for w in [G.place_wing(*t)]]

    def there(st):
        loc = M.where(st)
        return tuple(p for t in M.EDGE_TILES if loc[t[0]] in spots for p in t)
    bad, st = step3_cubes.wrong_places(sc["state"]), sc["state"]
    if not {t for pair in pairs for t in pair} <= set(bad) or len(there(st)) != 2 * len(spots):
        sys.exit(f"the cube does not look like the swap {cid}")
    pic = M.run(step3_cubes.SWAPS[cid], M.SOLVED)
    sc["new"], sc["marks"], sc["arrows"] = there(st), (), tuple(pairs)
    sc["inset"] = dict(state=pic, colour="step3", new=there(pic), place=INSET, shadow=SHADOW_D, arrows=tuple(pairs),
                       label="In the guide")


def match_centre(sc, cid):
    """Step 4: the guide's picture of this case (x-row4-R, t-white, ...) small beside the cube; on both, the
    yellow piece in orange, an arrow to its place on top, and that place in light blue."""
    src, tgt, seq = next(c[2:] for c in M.STEP5A if c[0] == cid)
    if not M.on_top(sc["state"], src) or M.on_top(sc["state"], tgt):
        sys.exit(f"the cube does not look like the case {cid}")

    def at(st):
        return tuple(p for p, now in M.where(st).items() if now == src)
    pic = M.run(M.invert(seq), M.SOLVED)
    sc["new"], sc["marks"], sc["arrows"] = at(sc["state"]), (("#00b8e6", (tgt,)),), ((src, tgt),)
    sc["inset"] = dict(state=pic, colour="step4", new=at(pic), place=INSET, shadow=SHADOW_D, arrows=((src, tgt),),
                       marks=sc["marks"], label="In the guide")


def go(sc, words):
    """The edge or corner of these colours outlined, an arrow to its place, and that place in light blue."""
    p = next(p for p in outlined(words, sc["state"]) if M.kind(p) in ("corner", "midge"))
    centres = [M.PIECE_ST[c][0] for c in M.POSITIONS if M.kind(c) == "centre"]
    held = next(s for t in M.WHOLE_TURNS for s in [M.run(t, M.SOLVED)] if all(s[i] == sc["state"][i] for i in centres))
    a, b = M.where(sc["state"])[p], M.where(held)[p]
    sc["new"], sc["marks"], sc["arrows"] = {p}, (("#00b8e6", (b,)),), ((a, b),) if a != b else ()


def match_small(sc, cid):
    """Step 6: the guide's picture of this case (6a-right, 6b-A2, 6c-x, ... of step6_cubes.py) small beside the cube;
    on both, the piece in orange, an arrow to its place, and that place in light blue."""
    import step6_cubes as S
    src, tgt, seq, colour = S.CASES[cid]
    if not S.fits(sc["state"], cid):
        sys.exit(f"the cube does not look like the case {cid}")
    pic = M.run(M.invert(seq), S.S0)
    sc["new"], sc["marks"], sc["arrows"] = (S.piece_at(sc["state"], src),), (("#00b8e6", (tgt,)),), ((src, tgt),)
    if cid.startswith("6b-S"):             # part 2: the half that is home already, at the back, in green
        good = (tgt[0], 2, -2)
        if any(S.hold(st)[1][S.piece_at(st, good)] != good for st in (sc["state"], pic)):
            sys.exit(f"no good half at the back for {cid}")
        sc["marks"] += (("#1f9d55", (good,)),)
    p = S.piece_at(pic, src)
    sc["inset"] = dict(state=pic, colour=colour, extra=(p,), new=(p,), place=INSET6, arrows=((src, tgt),),
                       marks=sc["marks"], label="In the guide")


def match(sc, cid, fits=True):
    """The guide's picture of case 7-L (its slot left of the centre) beside the cube, and the same outlines on the cube.
    fits=False: it only looks like that case; what is wrong must be something the reader can see."""
    if cid[:2] in ("6a", "6b", "6c"):
        return match_small(sc, cid)
    if cid[:2] in ("x-", "t-"):
        return match_centre(sc, cid)
    if cid[0] in "LRd":
        return match_swap(sc, cid)
    import step2_cases
    bad, c = step2_cases.why_not(sc["state"], cid), step2_cases.CASES[cid]
    if any(b.startswith("tile") for b in bad) or bool(bad) == fits:
        sys.exit(f"case {cid}: the cube " + (f"breaks {bad}" if bad else "fits it"))
    sc["new"], sc["marks"], sc["pic"], sc["tint"] = source(sc["state"], cid), outlines(cid, sc["state"]), cid, c["colour"]
    sc["note"], sc["case"] = f"{step2_cases.URL}#step2-p{c['num']}", (cid, c["moves"] if fits else "")
    if sc["board"]:
        sc["board"] = 4


@functools.lru_cache(None)
def voice_lengths():
    """Seconds of every sentence as it was read aloud (written by voice_lengths.py)."""
    return json.load(open(os.path.join(HERE, "voice_lengths.json"), encoding="utf-8"))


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


def show_goal(emit, sc, step, colour, secs, keep=False):
    """The cube splits in two; on the right the step's new pieces fade in at their goal places; the
    goal shrinks (keep: the cube on the left stays in its real colours, the long tiles still down outlined); then the same pieces get their colour on the left (Boaz's idea, 2026-12-21)."""
    end = M.run(solve_line(step), sc["state"])
    old, new = sc["colour"], COLOURS[colour] - COLOURS[sc["colour"]]
    if old == "all":                       # the first step: the copy starts all grey
        old, new = "none", COLOURS[colour]
    if not new:                            # the same pieces as before: outline the ones that must move
        a, b = M.where(sc["state"]), M.where(end)
        new = {p for p in COLOURS[colour] if a[p] != b[p]}
    if keep:
        new = {"step4": set(M.TOP_CENTRES), "step5": COLOURS["step5"] - COLOURS["step4"],
               "step6a": set(M.SIDE_HALVES), "step6b": G.WHITE_HALVES, "step6c": COLOURS["all"] - COLOURS["step6b"]
               }.get(colour, G.EDGE_TILE)
    sc["new"] = ()
    t0 = 0
    copy = dict(state=sc["state"], colour=sc["colour"], label="")

    def split(t):
        return frame({**sc, "place": between(ONE, LEFT, t), "goal": {**copy, "place": between(ONE, RIGHT, t)}})
    t0 += film(emit, 1, split)
    goal = dict(state=end, colour=colour, new=new, label="the goal", place=RIGHT)
    sc["place"], sc["goal"] = LEFT, {**copy, "place": RIGHT}
    if emit:
        bare = frame({**sc, "goal": {**goal, "colour": old, "new": ()}})
        full = frame({**sc, "goal": goal})
        film(emit, 0.6, fade(frame(sc), bare))
        film(emit, secs * 0.55, fade(bare, full))     # slowly
        emit(full, round(secs * 0.45 * FPS))
    t0 += 0.6 + secs
    t0 += film(emit, 1, lambda t: frame({**sc, "place": between(LEFT, BESIDE, t),
                                         "goal": {**goal, "place": between(RIGHT, SMALL, t)}}))
    sc["place"], sc["goal"] = BESIDE, {**goal, "place": SMALL}
    if emit:
        a = frame(sc)
    if keep and colour in ("step5", "step6a", "step6b", "step6c"):      # the pieces that must still move
        now, then = M.where(sc["state"]), M.where(end)
        sc["new"] = () if colour in ("step5", "step6c") else tuple(p for p in new if now[p] != then[p])
    elif keep:                             # step 2: the tiles still down; step 3: the ones on a wrong face
        at = M.tile_places(sc["state"])
        sc["new"] = tuple(p for t in M.EDGE_TILES if at[M.tile_place(t[0])] is None for p in t) or \
            tuple(outlined(["tiles", "wrong"] if colour == "step3" else ["centres", "todo"], sc["state"]))
    else:
        sc["colour"], sc["new"] = colour, new
    if emit:
        film(emit, 0.8, fade(a, frame(sc)))
        emit(frame(sc), round(0.6 * FPS))
    return t0 + 1.4


def merge(emit, sc):
    """The cube has reached the goal: the two become one again."""
    goal = sc["goal"]
    if sc["state"] != goal["state"]:
        sys.exit("the cube did not reach the goal picture")
    emit and emit(frame(sc), round(0.7 * FPS))
    t0 = 0.7 + film(emit, 1.2, lambda t: frame({**sc, "place": between(BESIDE, ONE, t),
                                                "goal": {**goal, "place": between(SMALL, ONE, t)}}))
    both = {**sc, "place": ONE, "goal": {**goal, "place": ONE, "label": ""}}
    sc["place"], sc["goal"], sc["new"] = ONE, None, ()
    if emit:
        film(emit, 0.5, fade(frame(both), frame(sc)))
    return t0 + 0.5


LOG = []                                  # (second, title / text / do, words): for youtube.py


def blank(**more):
    """An empty scene: what is on the screen."""
    return {"title": "", "text": "", "colour": "all", "state": M.SOLVED, "moves": [], "at": 0, "new": (), "place": ONE, "goal": None, "lines": False,
            "shadow": 0.0, "extra": (), "marks": (), "inset": None, "note": "", "arrows": (), "card": "",
            "board": 0, "tint": "", "big": (), "pic": "", "row": (), "case": None, "hold": False, **more}


def play(emit):
    sc = blank()
    speed, secs, last, quiet = 0.6, 0.0, None, 0.0      # quiet: when the voice has finished its text
    new_cube = False
    SAID.clear()
    LOG.clear()
    speaker, shown, put = VOICE, [None], emit

    def emit_(pic, n):
        shown[0] = pic
        put(pic, n)
    emit = emit_ if put else None

    def finish():
        """Hold the picture until the voice has finished."""
        n = max(0, math.ceil((quiet - secs) * FPS))
        if n and emit:
            emit(frame(sc), n)
        return secs + n / FPS
    for no, line in enumerate(open(SCRIPT, encoding="utf-8"), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        cmd, _, arg = line.partition(" ")
        if cmd in ("title", "text", "colour"):
            if cmd == "title":
                secs = finish()
            if cmd == "text" and speaker and not VOICE_OFF:
                secs = finish()
                if OLD_SOUND or CHECK and f"{speaker}|{arg}" in voice_lengths():     # a check speaks (and pays for) only new sentences
                    length = voice_lengths()[f"{speaker}|{arg}"]
                else:
                    import voice
                    wav, length = voice.speak(arg, speaker)
                    SAID.append((secs + 0.3, wav))
                quiet = secs + length + 0.7
            if cmd == "text" and speaker and HOLD:
                secs = finish()
                quiet = secs + 60
            if cmd != "colour":
                LOG.append((secs, cmd, arg))
            sc[cmd] = arg
            if cmd == "text":
                sc["moves"] = []
            if cmd != "title" and not sc["goal"] and not sc["extra"] and not sc["inset"] and not sc["pic"] and not sc["hold"]:
                sc["new"] = ()
                sc["marks"] = sc["arrows"] = ()
        elif cmd == "go":                  # step 5: a piece and its place
            go(sc, arg.split())
        elif cmd == "reveal":              # like colour, with an outline on the pieces that get colour
            sc["new"], sc["colour"] = COLOURS[arg] - COLOURS[sc["colour"]], arg
        elif cmd == "card":                # the opening: big words, the cube on the left; "card off": the cube alone again
            secs = finish()
            sc["card"], sc["place"] = ("", ONE) if arg == "off" else (arg, LEFT)
        elif cmd == "note":                # a small blue line above the subtitle, until the next note
            secs = finish()
            sc["note"] = arg
        elif cmd == "board":               # the recipe at the side: "on", "off", or the line at work, with its colour: "1 blue"
            if arg in ("on", "off"):
                secs = finish()
                pa, pb = (SHADOWED, BOARDED) if arg == "on" else (BOARDED, SHADOWED)
                if emit:
                    film(emit, 0.8, lambda t: frame({**sc, "board": 0, "place": between(pa, pb, t)}))
                secs += 0.8
                before = frame({**sc, "board": 0, "place": pb})
                sc["board"], sc["tint"], sc["place"] = 5 if arg == "on" else 0, "", pb
                last = frame(sc)
                secs += film(emit, 0.6, fade(before, last))
            else:
                line_no, _, tint = arg.partition(" ")
                sc["board"], sc["tint"] = int(line_no), tint or sc["tint"]
        elif cmd == "mark":                # step 2, on this cube: "free F14 F24", "full B12 B22", "purple B12 B22", "source 1-R", "red ..."
            kind, _, words = arg.partition(" ")
            if kind == "source":
                sc["new"] = source(sc["state"], words) or sys.exit(f"line {no}: no tile there")
            else:
                import step2_cases
                face, at = step2_cases.cells(words)
                up = {frozenset((M.where(sc["state"])[p], M.where(sc["state"])[q])) for p, q in M.EDGE_TILES}
                if kind in ("free", "full") and (frozenset(at) in up) != (kind == "full"):
                    sys.exit(f"line {no}: the slot {words} is not {kind}")
                sc["marks"] += ((INK, at, None, kind),) if kind == "full" else ((MARK[kind], at),)
        elif cmd in ("pic", "pair", "row"):      # the guide's pictures alone; four cubes "1-R Standing/cases 1, 2, 9 | 3-R ..."
            secs = finish()
            before = frame(sc)
            sc["moves"], sc["pic"], sc["new"], sc["marks"], sc["case"], sc["big"], sc["row"] = [], "", (), (), None, (), ()
            if cmd == "row":
                items = [w.strip().split(" ", 1) for w in arg.split("|")]
                sc["row"], sc["note"] = tuple(dict(state=real_cube(c), colour="all", new=source(real_cube(c), c.split(":")[0]), below=words,
                                                   place=(W * (2 * i + 1) / 2 / len(items), 385, 23)) for i, (c, words) in enumerate(items)), ""
            else:
                import step2_cases
                sc["big"] = tuple(arg.split())
                c = step2_cases.CASES[sc["big"][0]]
                sc["note"], sc["tint"] = f"{step2_cases.URL}#step2-p{c['num']}", c["colour"]
            last = frame(sc)
            secs += film(emit, 0.6, fade(before, last))
        elif cmd in ("cube", "match", "nofit", "alone"):      # see match(); alone: no picture beside the cube
            secs = finish()
            before = (new_cube and shown[0]) or frame(sc)      # a new cube fades in from the last picture shown
            new_cube = False
            sc["moves"], sc["extra"], sc["big"], sc["row"], sc["case"] = [], (), (), (), None
            if cmd == "cube":
                name, _, cid = arg.partition(" ")
                sc["state"], arg = real_cube(name), cid or name.partition(":")[0]
            sc["hold"] = arg == "source"           # cube 2-L:3 source: no picture yet, only the source outlined, until match
            if cmd == "alone" or sc["hold"]:
                sc["new"], sc["marks"], sc["arrows"], sc["inset"], sc["place"] = (), (), (), None, SHADOWED if sc["shadow"] else ONE
                if sc["pic"]:
                    sc["pic"] = sc["note"] = ""
                if sc["board"]:
                    sc["place"] = BOARDED
                    sc["board"] = 4 if sc["hold"] else sc["board"]
                if sc["hold"]:
                    sc["new"] = source(sc["state"], name.partition(":")[0].replace("red-", ""))
            elif arg[0] in "123456789r" and arg[1:2] not in ("a", "b", "c"):       # a case of step 2
                sc["place"], sc["shadow"] = BOARDED, SHADOW_D
                match(sc, arg.replace("red-", ""), cmd != "nofit" and arg[0] != "r")
            else:
                sc["place"], sc["shadow"] = (BESIDE, 0.0) if arg[:2] in ("6a", "6b", "6c") else (SHADOWED2, SHADOW_D)
                match(sc, arg)
            last = frame(sc)
            secs += film(emit, 0.6, fade(before, last))
        elif cmd == "voice":
            speaker = VOICE or arg
        elif cmd == "lines":               # the big 3x3 drawn over the cube
            sc["lines"] = arg == "on"
        elif cmd == "outline":
            sc["new"] = outlined(arg.split(), sc["state"])
        elif cmd == "merge":
            secs = finish() + merge(emit, sc)
            last = frame(sc) if emit else None
        elif cmd == "goal":
            if arg == "off":
                secs = finish()
                before = frame(sc)
                sc["goal"], sc["place"], sc["new"] = None, ONE, ()
                last = frame(sc)
                secs += film(emit, 0.6, fade(before, last))
                continue
            step, colour, t, *keep = arg.split()
            sc["moves"] = []
            secs += show_goal(emit, sc, step, colour, float(t), bool(keep))
        elif cmd == "shadows":             # the hidden faces slide out from behind the cube, or back
            secs = finish()
            a, b = (0.0, SHADOW_D) if arg == "on" else (SHADOW_D, 0.0)
            pa, pb = (ONE, SHADOWED) if arg == "on" else (SHADOWED, ONE)
            secs += film(emit, 1.8, lambda t: frame({**sc, "place": between(pa, pb, t), "shadow": b if t == 1 else
                                                     between((a,), (b,), min(1, math.ceil(t * 27) / 27) if HALF else t)[0]}))
            sc["place"], sc["shadow"] = pb, b
            last = frame(sc) if emit else None
        elif cmd == "show":
            secs = finish()                # the last words end before the new cube, so it can fade in
            sc["state"], sc["moves"], sc["extra"], sc["marks"], sc["arrows"] = start(arg), [], (), (), ()
            if sc["board"]:                # the next cube of step 2: the words of the last one go away with it
                sc["text"], new_cube = "", True
            sc["big"], sc["row"], sc["case"], sc["new"] = (), (), None, () if sc["board"] else sc["new"]
        elif cmd == "speed":
            speed = float(arg)
        elif cmd == "wait":
            n = round(float(arg) * FPS)
            secs += n / FPS
            if emit:
                new, k = frame(sc), min(n // 2, FPS // 2) if shown[0] else 0     # fade from the last picture shown
                old = shown[0]
                for i in range(k):
                    emit(fade(old, new)((i + 1) / (k + 1)), 1)
                emit(new, n - k)
                last = new
        elif cmd in ("do", "play"):
            if cmd == "do":
                moves = sc["moves"] = arg.split()
                if sc["case"] and sc["case"][1] != arg:
                    sys.exit(f"line {no}: these are not the moves of case {sc['case'][0]}")
                if sc["board"] and not sc["case"] and set(m[0] if m[0] == "y" else m[:2] for m in moves) - {"y", "Dw"}:
                    sys.exit(f"line {no}: no case, so only y and Dw")
                came_down = step2_down(sc["case"])
                sc["case"] = None
                sc["at"] = -1
                LOG.append((secs, "do", arg))
                secs = finish()            # first we say it (the moves already written), then we do it
                each = [max(2, round(speed * FPS))] * len(moves)
            else:                          # a whole step of solve.txt, quickly, the moves not written
                step, _, total = arg.partition(" ")
                moves, sc["moves"] = solve_line(step).split(), []
                ends = [round(float(total) * FPS * (i + 1) / len(moves)) for i in range(len(moves))]
                each = [max(1, b - a) for a, b in zip([0] + ends, ends)]
                for i, mv in enumerate(moves):     # turning the whole cube: slow enough to see (Boaz: it looked
                    if mv[0] in "xyz":             # like a jump), slowest when turned over or at the end
                        each[i] = round(FPS * (1.0 if mv[0] in "xz" or i >= len(moves) - 3 else 0.35))
            sc["marks"] = sc["arrows"] = ()
            for sc["at"], mv in enumerate(moves):
                if sc["board"] and cmd == "do" and not sc["pic"]:      # looking for a case: y is line 2, Dw line 3
                    sc["board"] = 2 if mv[0] == "y" else 3
                if not M.allowed(sc["state"], mv, M.BARS):
                    sys.exit(f"{os.path.basename(SCRIPT)} line {no}: {mv} is blocked by a long tile")
                n = each[sc["at"]]
                secs += n / FPS
                for i in range(n if emit else 0):
                    j = min(n, i + 2 - i % 2) if HALF else i + 1
                    t = min(1, j / (n * 0.85))         # a short rest after each turn
                    last = frame(sc, mv, t * t * (3 - 2 * t))
                    emit(last, 1)
                sc["state"] = M.apply(sc["state"], mv)
            sc["at"] += 1
            if cmd == "do":
                sc["marks"] = came_down
            if sc["goal"] and cmd == "play":
                secs += merge(emit, sc)
            last = frame(sc) if emit else None
        else:
            sys.exit(f"{os.path.basename(SCRIPT)} line {no}: unknown command {cmd!r}")
    secs = finish()
    print(f"moves ok, {secs:.1f} s; the cube at the end: {'solved' if M.solved(sc['state']) else 'not solved'}")
    return secs


if __name__ == "__main__":
    length = play(None)
    if not CHECK:
        out = os.path.splitext(SCRIPT)[0] + ("-real.mp4" if REAL else ".mp4")
        part = out[:-4] + ".tmp.mp4"        # its name only when it is finished
        sound = []
        if OLD_SOUND:
            sound = ["-i", os.path.splitext(SCRIPT)[0] + ".mp4", "-map", "0:v", "-map", "1:a", "-c:a", "copy"]
        if SAID:
            import voice
            wav = os.path.splitext(SCRIPT)[0] + ".tmp.wav"
            voice.track(SAID, length, wav)
            sound = ["-i", wav, "-c:a", "aac", "-b:a", "96k"]
        if SOUND_ONLY:
            out = SOUND_ONLY
            subprocess.check_call([os.environ.get("FFMPEG", "ffmpeg"), "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=black:s=64x36:r={FPS}",
                                   *sound, "-c:v", "libx264", "-t", f"{length:.3f}", "-movflags", "+faststart", out])
            os.remove(wav)
            print(f"wrote {out}, {length:.2f} s")
            sys.exit()
        ff = subprocess.Popen([os.environ.get("FFMPEG", "ffmpeg"), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                               f"{OW}x{OH}", "-r", str(FPS), "-i", "-", *sound, "-c:v", "libx264", "-crf", "24", "-pix_fmt",
                               "yuv420p", "-movflags", "+faststart", part], stdin=subprocess.PIPE)
        play(lambda pic, n: FRAMES.append((pic, n)))
        runs = min(12, os.cpu_count())
        with multiprocessing.get_context("fork").Pool(runs) as pool:
            for im, (_, n) in zip(in_order(pool, runs + 4), FRAMES):
                for _ in range(n):
                    ff.stdin.write(im)
        ff.stdin.close()
        if ff.wait():
            sys.exit("ffmpeg failed")
        os.replace(part, out)
        if SAID:
            os.remove(wav)
        print("wrote", out)
