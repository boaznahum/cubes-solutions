"""Makes a drawn Redi Barrel video from a small script file (commands: README.md).

    python3 make.py part1-story.txt --check                     # runs the script and tells its length (seconds)
    python3 make.py part1-story.txt OUTDIR                      # the drawn film: OUTDIR/part1-story.mp4, silent until there are voices
    python3 make.py part1-story.txt OUTDIR --parts "0-24 60-80" # only these seconds of it, one after the other: a sample

Needs Pillow, numpy and ffmpeg. Turns and colours come from the guide's model.py and figures.py, the shape from draw.py. Until a voice
is there, a sentence stays as long as it will probably take to say, in English or in Hebrew, whichever is longer.
"""
import collections, functools, importlib.util, math, multiprocessing, os, pathlib, subprocess, sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
TOOLS = HERE.parents[1]
sys.path[:0] = [str(HERE), str(TOOLS.parent / "guides/redi-barrel")]
sys.path.append(str(TOOLS))
import contact  # noqa: E402
import draw as D  # noqa: E402
import figures as G  # noqa: E402
import logo_on  # noqa: E402

M, B = D.M, D.B
_spec = importlib.util.spec_from_file_location("realistic_2x2", TOOLS / "2x2/video/realistic.py")
LOOK = importlib.util.module_from_spec(_spec)                # the background: the 2x2's
_spec.loader.exec_module(LOOK)

W, H, FPS, SS, UP = 1280, 720, 30, 2, 1.5                    # SS: words are drawn this much bigger, then shrunk; UP: the film is 1920 x 1080
OW, OH = round(W * UP), round(H * UP)
INK, MUTED, HOT, GREY, PINK, CYAN = "#1f1f1c", "#4a4944", "#1f62c8", "#8d8b85", "#ff1f9c", "#19c8f5"
ONE, LEFT, RIGHT = (640, 312, 158), (345, 312, 142), (935, 312, 142)        # the middle and the radius of a barrel: alone, split in two
BESIDE, SMALL, CARD = (545, 312, 158), (1085, 235, 76), (330, 325, 150)     # beside its small goal; with the title card
THREE, FOUR = [(x, 290, 112) for x in (250, 640, 1030)], [(x, 290, 92) for x in (175, 485, 795, 1105)]
SHADOW = {("bottom",): (640, 229, 114), ("back", "bottom"): (480, 229, 114)}      # the barrel when hidden sides float beside it
BESIDE_IT = {"bottom": (0, 1.45), "back": (2.55, 0)}         # where they float, in radii
SUB_WIDE = (1200, 870)                                       # how wide the lines of a subtitle may be (the address is in the corner)
PURPLE = "#8f35e6"
EYES = {"front": (0, 32), "left": (-28, 30)}
FRONT = EYES["front"]                                              # the eye: degrees to the right, degrees up
STEPS = ("1a", "1b", "over", "2a", "2b", "3")
SOLVE = dict(l.split(" ", 1) for l in (HERE / "solve.txt").read_text().splitlines())
CASES = {c[0]: c[1:] for c in (l.split(" | ") for l in (HERE / "cases.txt").read_text().splitlines())}

# what is in colour; the first end is where the pieces with home y = 1 belong
FIRST, TOPC, LAST = ({p for p in M.PIECES if p[1] == 1}, {p for p in M.CORNERS if p[1] == 1}, {p for p in M.EDGES if p[1] == -1})
MODES = {"none": set(), "1a": TOPC, "1b": FIRST, "2a": FIRST | set(M.CORNERS), "2b": set(M.PIECES) - LAST, "all": set(M.PIECES),
         "corners": set(M.CORNERS), "long": G.LONG, "ends": {p for p in M.EDGES if p[1]}}
GOALS = {"1a": ("none", "1a"), "1b": ("1a", "1b"), "2a": ("1b", "2a"), "2b": ("2a", "2b"), "3": ("2b", "all")}


def in_colour(mode):
    step, _, colour = mode.partition(" ")
    if step in M.COLUMN.values(): return {p for p in M.PIECES if M.COLOUR[p] == step}
    return MODES[step] | {p for p in M.EDGES if p[1] and M.COLOUR[p] == colour}


@functools.lru_cache(None)
def font(size, bold=False):
    return ImageFont.truetype(str(TOOLS / "beginner-3x3/video/fonts" / ("Inter-Bold.otf" if bold else "Inter-Regular.otf")), size * SS)


def soft(t): return t * t * (3 - 2 * t)
def between(a, b, t): return tuple(x + (y - x) * soft(t) for x, y in zip(a, b))


# ---- one barrel ----------------------------------------------------------------------------------
def spin(axis, degrees):
    """The matrix of a turn about an axis, clockwise for who looks at its end."""
    k = np.array(axis) / np.linalg.norm(axis); t = -math.radians(degrees)
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K


Y_WAY = next(a for a in (90, -90) if np.allclose(spin((0, 1, 0), a), M.Y))


def moved(st, move, part):
    """The state in the middle of a move: 1, 1i; y, or "y y" as one move; flip; round = once all round."""
    if not move: return st
    if move[0].isdigit():
        return G.part_turn(st, M.NUMBER[move[0]], part * (-120 if move.endswith("i") else 120))
    T = spin((0, 0, 1), 180 * part) if move == "flip" else spin((0, 1, 0), Y_WAY * part * (4 if move == "round" else short(move)))
    return {p: T @ np.array(r) for p, r in st.items()}


def short(move):
    """Three quarter turns one way are one the other way."""
    n = len(move.split()); return -1 if n == 3 else n


@functools.lru_cache(6)
def _labels(key, eye, scale, part):
    return D.labels({p: np.array(key[9 * i:9 * i + 9]).reshape(3, 3) for i, p in enumerate(M.PIECES)}, B.View(*eye), scale, part)


def labels(st, eye, scale, part=None): return _labels(tuple(round(float(x), 5) for p in M.PIECES for row in st[p] for x in row), eye, scale, part)


SHADE = {c: [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in hs] for c, hs in G.SHADES.items()}


def grown(mask, px):
    """The dots of the mask, and all that are at most px beside or above them."""
    k = max(1, round(px)); big = np.pad(mask, k).astype(np.int32).cumsum(0); big = np.vstack([np.zeros((1, big.shape[1]), np.int32), big])
    big = (big[2 * k + 1:] - big[:-2 * k - 1]).cumsum(1); big = np.hstack([np.zeros((big.shape[0], 1), np.int32), big])
    return big[:, 2 * k + 1:] > big[:, :-2 * k - 1]


def barrel(im, state, mode, place, eye=FRONT, pink=(), cyan=(), part=None, **_):
    """One barrel on the picture im (which has the size of the film). pink: (piece, only its flat side?); cyan: places."""
    cx, cy, r = place; scale = r * UP * 2
    lab = labels(state, eye, scale, part); who = np.where(lab >= 0, lab // 4, -1); colour = in_colour(mode)
    table = np.zeros((128, 4), np.uint8); table[B.BLACK] = (23, 23, 26, 255)
    for p, i in B.ID.items():
        for k in range(3): table[i * 4 + k] = (*SHADE[M.COLOUR[p] if p in colour else "grey"][k], 255)
    px = table[lab]; u = r / 100 * UP * 2                              # u: a hundredth of the radius
    line = np.zeros(lab.shape, bool); thin = line.copy()
    for a, b, c, d in ((who[1:], who[:-1], lab[1:], lab[:-1]), (who[:, 1:], who[:, :-1], lab[:, 1:], lab[:, :-1])):
        k = (slice(None, a.shape[0]), slice(None, a.shape[1]))
        line[k] |= a != b; thin[k] |= (a == b) & (c != d)
    thin = grown(thin, .3 * u) & (who >= 0)
    px[thin] = (px[thin] * .62 + np.array((31, 31, 28, 255)) * .38).astype(np.uint8)
    px[grown(line, .85 * u)] = (31, 31, 28, 255)

    def ring(mask, col):
        if mask.any(): px[grown(mask, 1.9 * u) & grown(~mask, 1.9 * u)] = (*(int(col[i:i + 2], 16) for i in (1, 3, 5)), 255)
    if cyan:
        whole = labels(M.start(), eye, scale, part)
        for w in cyan: ring(whole // 4 == B.ID[M.place(w)], CYAN)
    for p, flat in pink: ring(lab == B.ID[p] * 4 + B.END if flat else who == B.ID[p], PINK)
    pic = Image.fromarray(px, "RGBA").reduce(2)
    im.paste(pic, (round(cx * UP - pic.width / 2), round(cy * UP - pic.height / 2)), pic)


def spot(p, place, eye):
    """Where a point of the barrel is on the picture, for the words: W x H, SS times bigger."""
    x, y = B.View(*eye).flat(p); return (place[0] + place[2] * x) * SS, (place[1] - place[2] * y) * SS


# ---- one picture ---------------------------------------------------------------------------------
def frame(sc, move=None, part=0.0):
    """A picture to be drawn later, by any of the processes."""
    return functools.partial(render, {**sc, "goal": sc["goal"] and dict(sc["goal"])}, move, part)


@functools.lru_cache(1)
def background(): return LOOK.background(OW, OH).convert("RGB")


def render(sc, move, part):
    im = background().copy()
    if sc["three"]:
        for k, one in enumerate(sc["three"]): barrel(im, place=one["at"], **{k: v for k, v in one.items() if k != "at"})
    else: barrel(im, moved(sc["state"], move, part), sc["mode"], sc["place"], sc["eye"], sc["pink"], () if move else sc["cyan"])
    for side in sc["shadows"]:
        x, y, r = sc["place"]; dx, dy = BESIDE_IT[side]
        barrel(im, moved(sc["state"], move, part), sc["mode"], (x + dx * r, y + dy * r, r), sc["eye"], sc["pink"], () if move else sc["cyan"], side)
    if sc["goal"]: barrel(im, **sc["goal"])
    words = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(words)
    centred = lambda x, y, s, f, fill=INK: d.text((x * SS, y * SS), s, font=f, fill=fill, anchor="mm")
    if sc["card"]:
        rows = sc["card"].split("|")
        for i, ln in enumerate(rows): d.text((570 * SS, (312 + 76 * (i - (len(rows) - 1) / 2)) * SS), ln, font=font(54, True), fill=INK, anchor="lm")
    else: centred(W / 2, 42, sc["title"], font(36, True))
    if sc["three"]:
        for one in sc["three"]:
            for i, s in enumerate(one["words"].split("|")): centred(one["at"][0], 480 + 34 * i, s, font(24, i == 0))
    else:
        x, y = spot((0, -1, 1), sc["place"], sc["eye"])
        if move != "round": d.text((x, y + 20 * SS), "front", font=font(19), fill=MUTED, anchor="mm")
    if sc["goal"] and sc["goal"]["label"]: centred(sc["goal"]["place"][0], sc["goal"]["place"][1] - 1.38 * sc["goal"]["place"][2] - 18, sc["goal"]["label"], font(24))
    if sc["numbers"] and not sc["three"] and not (move and not move[0].isdigit()):
        for n, w in (("1", "UFR"), ("2", "UFL"), ("3", "DFR"), ("4", "DFL")):
            x, y = spot(G.middle(w), sc["place"], sc["eye"]); q = 16 * SS
            d.ellipse((x - q, y - q, x + q, y + q), fill="#ffffff", outline=INK, width=2 * SS); d.text((x, y), n, font=font(20, True), fill=INK, anchor="mm")
    for side in sc["shadows"]:
        x, y, r = sc["place"]; dx, dy = BESIDE_IT[side]
        centred(x + dx * r + (1.12 * r if side == "bottom" else 0), y + dy * r + (1.15 * r if side == "bottom" else 1.38 * r + 18), side + ", seen through", font(19), MUTED) if side == "back" else d.text(
            ((x + 1.05 * r) * SS, (y + dy * r + .85 * r) * SS), "bottom, seen through", font=font(19), fill=MUTED, anchor="lm")
    if not move:
        for w in sc["tick"]:
            x, y = spot(G.middle(w), sc["place"], sc["eye"]); pts = [(x - 15 * SS, y), (x - 4 * SS, y + 11 * SS), (x + 17 * SS, y - 14 * SS)]
            for wide, fill in ((13, "#ffffff"), (7, "#15803d")): thick(d, pts, wide * SS, fill)
        if sc["arrow"]:
            (x0, y0), (x1, y1) = (spot(G.middle(w), sc["place"], sc["eye"]) for w in sc["arrow"]); mx, my = (x0 + x1) / 2 - (y1 - y0) * .16, (y0 + y1) / 2 + (x1 - x0) * .16
            pts = [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * mx + t * t * x1, (1 - t) ** 2 * y0 + 2 * t * (1 - t) * my + t * t * y1) for t in np.linspace(0, .9, 24)]
            t = math.atan2(y1 - pts[-4][1], x1 - pts[-4][0])
            for wide, grow, fill in ((13, 4, "#ffffff"), (7, 0, PURPLE)):
                thick(d, pts, wide * SS, fill); q = (24 + 2 * grow) * SS; a, b = x1 + grow * SS * math.cos(t), y1 + grow * SS * math.sin(t)
                d.polygon([(a, b)] + [(a + q * math.cos(t + z), b + q * math.sin(t + z)) for z in (2.6, -2.6)], fill=fill)
        if sc["hole"]:
            x, y = spot((0, 0, 1), sc["place"], sc["eye"]); q = 15 * SS; d.ellipse((x - q, y - q, x + q, y + q), outline=PINK, width=5 * SS)
    if sc["moves"]:                                                       # the recipe; the turn that is made now is blue
        f, gap = font(34, True), 16 * SS; ws = [d.textlength(t, font=f) for t in sc["moves"]]; x = W / 2 * SS - (sum(ws) + gap * (len(ws) - 1)) / 2
        for i, (t, w) in enumerate(zip(sc["moves"], ws)):
            d.text((x, 590 * SS), t, font=f, fill=HOT if i == sc["at"] else INK if i > sc["at"] else GREY, anchor="lm"); x += w + gap
    for i, ln in enumerate(sc["text"].split("|")): centred(W / 2, 653 + 36 * i, ln, font(28))
    contact.on_video(d, W, H, SS, font); logo_on.video(words, SS)
    words = words.resize((OW, OH), Image.LANCZOS); im.paste(words, (0, 0), words)
    return im.tobytes()


def thick(d, pts, wide, fill):
    """A line with round ends and round corners."""
    d.line(pts, fill=fill, width=round(wide), joint="curve")
    for x, y in (pts[0], pts[-1]): d.ellipse((x - wide / 2, y - wide / 2, x + wide / 2, y + wide / 2), fill=fill)


_drawn = {}


def drawn(pic):
    """The picture, kept while the next ones need it too (a soft change uses the same two all along)."""
    if id(pic) not in _drawn:
        while len(_drawn) > 3: _drawn.pop(next(iter(_drawn)))
        _drawn[id(pic)] = pic()
    return _drawn[id(pic)]


def mix(a, b, t): return Image.blend(*(Image.frombytes("RGB", (OW, OH), drawn(x)) for x in (a, b)), t).tobytes()


WORDS = ("title", "card", "text", "moves", "at")


def fade(a, sc):
    """From picture a to the scene sc. Only the barrels change softly: the words are the new ones at once."""
    while a.func is mix: a = a.args[1]
    was, move, part = a.args; b = frame(sc); a = functools.partial(render, {**was, **{k: sc[k] for k in WORDS}}, move, part)
    return lambda t: functools.partial(mix, a, b, t)


# ---- the script ----------------------------------------------------------------------------------
def state_after(step):
    st = M.run(SOLVE["start"])
    for k in STEPS if step else ():
        st = M.run(SOLVE[k], st)
        if k == step: break
    return st


def joined(moves):
    """Whole turns that follow each other are one move."""
    out = []
    for m in moves:
        if m == "y" and out and out[-1][0] == "y": out[-1] += " y"
        else: out.append(m)
    return out


def followed(step, st):
    """For the moves of a step: what has pink round it, and if the barrel rests after the move. The pieces that the turns take home."""
    moves = joined(SOLVE[step].split()); out = [[m, (), False] for m in moves]; now = st; k = 0
    while k < len(moves):
        if not moves[k][0].isdigit(): now = M.run(moves[k], now); k += 1; continue
        n = k
        while n < len(moves) and moves[n][0].isdigit(): n += 1
        bring = (n - k) % 4 if step in ("1b", "2b", "3") else 0        # the turns before the recipe
        size = 4 if step in ("1b", "2b", "3") else 1
        for a in range(k + bring, n, size):
            after = M.run(" ".join(moves[k:a + size]), now); before = M.run(" ".join(moves[k:a]), now)
            if step in ("1a", "2a"): p = [M.at(after, M.NUMBER[moves[a][0]])]
            elif step == "1b": p = [M.at(after, M.place("UL"))]
            elif step == "2b": p = [q for q in (M.at(after, M.place(w)) for w in ("FL", "FR")) if M.kind(q) == "long edge" and M.app(before[q], q)[1] == 1]
            else: p = [q for q in M.EDGES if M.app(before[q], q) != M.app(after[q], q)]
            for i in range(k if a == k + bring else a, a + size): out[i][1] = tuple((q, False) for q in p)
            if step == "1b" and bring: out[k + bring - 1][2] = True
        now = M.run(" ".join(moves[k:n]), now); k = n
    return out


@functools.lru_cache(None)
def hebrew():
    lines = [x for x in (HERE / "hebrew.txt").read_text().splitlines() if x and x[0] != "#"]; return dict(zip(lines[::2], lines[1::2]))


def guessed(s): return max(0.8 + 0.058 * len(s), 0.3 + 0.085 * len(hebrew()[s]))


def play(script, emit=lambda pic, n: None):
    """Runs the script; emit(picture, frames) gets every picture. Returns (seconds, [(when, command, words)])."""
    sc = dict(title="", text="", card="", mode="all", state=M.start(), moves=[], at=0, pink=(), cyan=(), place=ONE, eye=FRONT, goal=None, numbers=False, three=(), shadows=(), tick=(), arrow=(), hole=False)
    at, log, last, until = 0, [], None, 0                                # at: frames until now; until: the sentence isn't over before this frame

    def put(pic, n=1):
        nonlocal at, last
        emit(pic, n); at += n; last = pic

    def film(secs, pic):
        n = round(secs * FPS)
        for i in range(n): put(pic((i + 1) / n))

    def still(n):
        """Hold the scene n frames; what has changed since the last picture changes softly."""
        if n <= 0: return
        new = frame(sc); old = last
        while old is not None and old.func is mix: old = old.args[1]
        look = lambda pic: repr([(k, v) for k, v in pic.args[0].items() if k not in WORDS])
        if old is not None and (old.args[1] is not None and old.args[2] < 1 or look(old) != look(new)):
            k = min(n // 2, round(.5 * FPS)); change = fade(old, sc)
            for i in range(k): put(change((i + 1) / (k + 1)))
            n -= k
        put(new, n)

    def finish(): still(until - at)
    def rest(secs): still(round(secs * FPS))

    def turn(move, secs):
        n = max(4, round(secs * FPS)); put_all = [min(1, (i + 1) / (n * .88)) for i in range(n)]
        for t in put_all: put(frame(sc, move, soft(t)))
        if move != "round": sc["state"] = M.run(move, sc["state"])

    def merge():
        """Our barrel has reached the goal: the two become one."""
        rest(.9)
        if not sc["shadows"]: film(1.2, lambda t: frame({**sc, "place": between(BESIDE, ONE, t), "goal": {**sc["goal"], "place": between(SMALL, ONE, t), "label": ""}})); sc["place"] = ONE
        sc.update(goal=None, moves=[]); rest(.3)

    for no, line in enumerate((HERE / script).read_text().splitlines(), 1):
        line = line.strip()
        if not line or line[0] == "#": continue
        cmd, _, arg = line.partition(" "); args = arg.split()
        stop = lambda why: sys.exit(f"{script} line {no}: {why}")  # noqa: E731, B023
        if cmd == "title": finish(); sc["title"] = arg; log.append((at / FPS, cmd, arg)); sc.update(moves=[], pink=(), cyan=(), tick=(), arrow=(), hole=False)
        elif cmd == "text":
            finish()
            for wide, row in zip(SUB_WIDE, arg.split("|")):
                if font(28).getlength(row) / SS > wide: stop(f"too wide: {row!r}")
            sc.update(text=arg, moves=[]); until = at + round((guessed(arg) + .7) * FPS); log.append((at / FPS, cmd, arg))
            sc.update(cyan=(), tick=(), arrow=(), hole=False)               # pink stays on a piece that travels, until the script changes it
        elif cmd == "card": finish(); sc["card"], sc["place"] = ("", ONE) if arg == "off" else (arg, CARD)
        elif cmd == "colour": in_colour(arg); sc["mode"] = arg
        elif cmd == "show":
            finish(); sc.update(pink=(), cyan=(), moves=[], tick=(), arrow=(), hole=False, goal=None, place=SHADOW[sc["shadows"]] if sc["shadows"] else CARD if sc["card"] else ONE)
            sc["state"] = M.start() if arg == "solved" else M.run(CASES[args[1]][0]) if args[0] == "case" else state_after(args[1] if args[1:] else None)
            if arg == "solve" or arg == "solved": sc["mode"] = "all"
        elif cmd == "outline":
            pieces = [] if arg == "off" else [(M.at(sc["state"], M.place(w.split(":")[0])), w) for w in args if w != "hole"]
            for p, w in pieces:
                if ":" in w and M.app(sc["state"][p], (0, p[1], 0)) != M.place(w.split(":")[1]): stop(f"the flat side of {w} isn't there")
            sc["pink"] = tuple((p, ":" in w) for p, w in pieces); sc["hole"] = arg == "hole"
        elif cmd == "cyan": sc["cyan"] = tuple(args)
        elif cmd == "numbers": sc["numbers"] = arg == "on"
        elif cmd == "wait": still(round(float(arg) * FPS))                # while the sentence is said; it is always heard to its end
        elif cmd == "picture":
            finish()
            if arg == "off": sc["three"] = ()
            elif arg == "story":
                for k, (step, mode, words) in enumerate((("1b", "1b", "1. The first end"), ("2b", "2b", "2. The long edges"), ("3", "all", "3. The last end"))):
                    sc["three"] = (*sc["three"], dict(state=state_after(step), mode=mode, words=words, at=THREE[k])); rest(1.4)
            elif arg == "long": sc["three"] = four_recipes()
            else: stop(f"no picture {arg} yet")
        elif cmd == "look":
            finish(); a, b = sc["eye"], EYES[arg]; film(.8, lambda t: frame({**sc, "eye": between(a, b, t)})); sc["eye"] = b
        elif cmd == "tick": sc["tick"] = tuple(args)
        elif cmd == "arrow": sc["arrow"] = tuple(args)
        elif cmd == "shadows":
            finish(); was, sc["moves"] = sc["place"], []; now = ONE if arg == "off" else SHADOW[tuple(args)]
            sc["shadows"] = (); film(.8, lambda t: frame({**sc, "place": between(was, now, t)})); sc.update(place=now, shadows=() if arg == "off" else tuple(args))
        elif cmd == "goal":
            if sc["shadows"]: stop("shadows off before a goal")
            # split; on the right the new pieces fade in at their goal places; the goal shrinks; the same pieces get their colour on the left
            step, secs = args; old, mode = GOALS[step]
            if old == "none": sc["mode"] = mode                          # the first step: all that doesn't matter turns grey
            rest(.9 if old == "none" else .4)
            end = M.run(SOLVE[step], sc["state"]); sc.update(pink=(), cyan=())
            film(1, lambda t: frame({**sc, "place": between(ONE, LEFT, t), "goal": dict(state_(sc["state"], sc["mode"]), place=between(ONE, RIGHT, t))}))
            sc.update(place=LEFT, goal=dict(state_(end, old), place=RIGHT, label="the goal")); rest(.9)
            new = tuple((p, False) for p in in_colour(mode) - in_colour(old)) if step != "3" else ()
            sc["goal"] = dict(state_(end, mode), place=RIGHT, label="the goal", pink=new); rest(float(secs))
            film(1, lambda t: frame({**sc, "place": between(LEFT, BESIDE, t), "goal": {**sc["goal"], "place": between(RIGHT, SMALL, t)}}))
            sc.update(place=BESIDE, goal={**sc["goal"], "place": SMALL, "pink": ()}, mode=mode); rest(1.2)
        elif cmd in ("do", "demo", "hold"):
            if cmd == "do" or cmd == "demo" and sc["numbers"]: sc["moves"], sc["at"] = args, -1; log.append((at / FPS, cmd, arg))
            finish()
            for m in joined(args): sc["at"] += 1; turn(m, 2 if m == "flip" else .7 if m[0].isdigit() else .9 if m in ("y", "y y y") else 1.3)
            sc["at"] += 1; sc["cyan"] = ()
            if sc["goal"] and sc["state"] == sc["goal"]["state"]: merge()
        elif cmd == "turn": rest(.5) if until - at < 15 else None; turn("round", 4)
        elif cmd == "play":
            finish(); plan = followed(args[0], sc["state"]) if args[0] != "over" else [["flip", (), False]]; total = float(args[1])
            corner = sum(m[0].isdigit() for m, _, _ in plan); whole = sum(m[0] == "y" for m, _, _ in plan)
            each = max(.3, (total - .8 * whole) / corner) if corner else 0
            for m, pink, stops in plan:
                sc["pink"] = pink; turn(m, total if m == "flip" else each if m[0].isdigit() else .8)
                if stops: sc["cyan"] = ("UL",); rest(.9); sc["cyan"] = ()
            sc["pink"] = ()
            if sc["goal"]:
                if sc["state"] != sc["goal"]["state"]: stop("the barrel did not reach the goal")
                merge()
        elif cmd == "same": finish(); sc["pink"] = ()                     # reached; check.py tests it
        elif cmd == "see": pass                                           # check.py tests it
        else: stop(f"{cmd!r} isn't made yet")
    finish()
    print(f"{script}: {at / FPS:.1f} s; the barrel at the end: {'solved' if M.solved(sc['state']) else 'not solved'}", flush=True)
    return at / FPS, log


def four_recipes():
    """The four recipes of 2b, each on the barrel of our solve that it was made on, in the order of the page."""
    st, moves, out = state_after("2a"), joined(SOLVE["2b"].split()), {}
    while moves:
        if not moves[0][0].isdigit(): st = M.run(moves.pop(0), st); continue
        q, moves = " ".join(moves[:4]), moves[4:]; after = M.run(q, st)
        goal = next(w for w in ("FL", "FR") if M.app(st[M.at(after, M.place(w))], M.at(after, M.place(w)))[1] == 1); p = M.at(after, M.place(goal))
        place = M.name(M.app(st[p], p)); words = {"UR": "edge: top right", "UL": "edge: top left", "UF": "edge: top, in front"}[place]
        out[goal, place] = dict(state=st, mode="2b", pink=((p, False),), cyan=(goal,), words=f"{q}|corners: front {'left' if goal == 'FL' else 'right'}|{words}"); st = after
    return tuple({**out[k], "at": FOUR[i]} for i, k in enumerate((("FL", "UR"), ("FL", "UF"), ("FR", "UL"), ("FR", "UF"))))


def state_(st, mode): return dict(state=st, mode=mode, label="", pink=())


FRAMES = []                                                              # (picture, how many frames it stays)


def draw_some(first): return [pic() for pic, _ in FRAMES[first:first + 8]]


def in_order(pool, ahead):
    """All the pictures, in order; only a few are drawn ahead, or a fast computer fills its memory."""
    waiting = collections.deque(); todo = iter(range(0, len(FRAMES), 8))
    while True:
        while len(waiting) < ahead and (k := next(todo, None)) is not None: waiting.append(pool.apply_async(draw_some, (k,)))
        if not waiting: return
        yield from waiting.popleft().get()


def cut(parts):
    """Only the frames of these seconds: "0-24 60-80"."""
    at, out = 0, []; spans = [tuple(round(float(x) * FPS) for x in p.split("-")) for p in parts.split()]
    for pic, n in FRAMES:
        for a, b in spans:
            k = min(b, at + n) - max(a, at)
            if k > 0: out.append((pic, k))
        at += n
    return out


def main():
    script = sys.argv[1]
    if "--check" in sys.argv:
        _, log = play(script)
        for when, kind, words in log: print(f"{int(when) // 60}:{when % 60:04.1f}  {kind:5}  {words}")
        return
    out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); name = pathlib.Path(script).stem
    play(script, lambda pic, n: FRAMES.append((pic, n)))
    if "--parts" in sys.argv: FRAMES[:] = cut(sys.argv[sys.argv.index("--parts") + 1]); name += "-sample"
    D.borders(); background()                                             # before the processes begin: they have them too
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out / f"{name}.mp4")], stdin=subprocess.PIPE)
    with multiprocessing.get_context("fork").Pool(os.cpu_count()) as pool:
        for im, (_, n) in zip(in_order(pool, os.cpu_count() + 3), FRAMES):
            for _ in range(n): ff.stdin.write(im)
    ff.stdin.close()
    if ff.wait(): sys.exit("ffmpeg failed")
    print("wrote", out / f"{name}.mp4", f"{sum(n for _, n in FRAMES) / FPS:.1f} s")


if __name__ == "__main__":
    main()
