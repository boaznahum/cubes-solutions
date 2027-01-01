"""The films of the whole Polaris video: a script (part1-story.txt ...) -> its pictures (Blender) -> the film with its voice.

    python3 film.py PART                                   # checks the script, says how many pictures and about how long; draws nothing
    python3 film.py PART draw FOLDER 1080 64 [--part 1/3] [--stills]     # the pictures of the puzzle; one FOLDER for all parts, nothing twice
    python3 film.py PART sheet FOLDER 540 OUT.jpg          # stills of every scene on one picture, to look at
    python3 film.py PART join FOLDER 1080 OUT.mp4 [CRF]    # the film with the English voice, and OUT.srt, OUT.json (when what is said)
    CUBE_GPU=1 python3 film.py ...                         # with the NVIDIA card

PART: part1-story, part2-step1, part3-step2, part4-step3. The look is that of intro.py and clips.py: pale or grey is what doesn't matter, the
hidden faces float beside the puzzle and move with it, pink: the piece to look at, cyan: its place. Every sentence has room for the longer
one of its two voices (hebrew.txt). The commands of a script: the functions `c_...` of Film.
"""
import hashlib
import json
import os
import subprocess
import sys

import numpy as np

import intro as I
import clips as C
import solve as V
from intro import AXIS, FPS, G, M, P, corner, smooth
import real3d_guide as GUIDE

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = dict(yellow="F", orange="U", blue="L", green="R", white="B", red="D")       # a colour -> the home side of its star
TURN, WHOLE, QUICK, ZOOM = 36, 48, 8, 20                                  # pictures of a move, of a turn of the whole puzzle, of a move in the story
STARS, CORNERS, LEAVES = ({q for q in P.OUTLINES if q[0] == k} for k in ("star", "corner", "leaf"))
WHITES = {q for q in CORNERS if "B" in {f for f, _ in P.OUTLINES[q]}}
ALL = frozenset(P.OUTLINES)
VIEWS = {"1": (-0.1, 5.3, *G.FRONT), "2": C.WIDE, "3": (0.62, 6.0, *G.FRONT), "": I.NEAR}        # Step 3: the back above, and the arrow of f below
FLOAT = {"1": ("right", "bottom"), "2": ("back", "right"), "3": ("back", "right"), "": ("right",)}


def rotation(hold):
    """The matrix of `hold:T,F`."""
    r = V.HOLDS[hold]
    return np.array([r(v) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))], float).T


def way(mat):
    """(axis, degrees) of a rotation matrix."""
    deg = np.degrees(np.arccos(np.clip((np.trace(mat) - 1) / 2, -1, 1)))
    if deg > 179:
        w = np.linalg.eigh((mat + np.eye(3)) / 2)[1][:, -1]
    else:
        w = np.array([mat[2, 1] - mat[1, 2], mat[0, 2] - mat[2, 0], mat[1, 0] - mat[0, 1]])
    return w / max(np.linalg.norm(w), 1e-9), deg


def step(pose, m):
    """(the pose at the share t of the move m, its pieces)"""
    if m.startswith("hold"):
        axis, deg = way(rotation(m))
        return lambda t: {q: P.spin(axis, deg * t) @ a for q, a in pose.items()}
    return I.part_of(pose, m)[0]


def after(pose, moves):
    for m in moves.split():
        pose = pose if m == "/" else step(pose, m)(1)
    return pose


def twisted(pose, share):
    """All corners on their way back to the cube shape, clockwise: share 0 to 1."""
    return {q: P.spin(M.cap(a, q), -60 * share) @ a if q[0] != "star" else a for q, a in pose.items()}


SOLVE = V.read()
OPEN = P.matrices(60)
POSES = {"solved open": OPEN, "after-mix": after(OPEN, SOLVE["mix"])}
for k in "123":
    POSES[f"after-{k}"] = after(POSES["after-mix" if k == "1" else f"after-{int(k) - 1}"], SOLVE[k])
POSES["hidden"] = after(POSES["solved open"], "hold:F,D y R' y2 R' y2")


def corner_piece(colours):
    return next(q for q in CORNERS if {f for f, _ in P.OUTLINES[q]} == {NAME[c] for c in colours})


def leaves_home(pose):
    """The leaves that lie at their own corner in their right place."""
    out = set()
    for q in LEAVES:
        c = ("corner", q[1])
        a = np.linalg.inv(OPEN[c]) @ OPEN[q]
        if np.allclose(np.linalg.inv(pose[c]) @ pose[q], a, atol=1e-4):
            out.add(q)
    return out


def travellers():
    """[(leaf, its place as a piece -> pose)] of the eight elevators of Step 3: the leaf in the front star's gap of Right before each B' r B."""
    out, pose = [], POSES["after-2"]
    spot = OPEN[("leaf", corner("URF"), AXIS["F"])] @ P.MIDDLE[("leaf", corner("URF"), AXIS["F"])]
    for part in SOLVE["3"].split("/")[1:-1]:
        before = after(pose, part.split("B'")[0])
        out.append(C.there({q: a for q, a in before.items() if q[0] == "leaf"}, spot))
        pose = after(pose, part)
    return out


class Film:
    """line: a frame each: (look, look, share, view); a look: (picture, letter, floats, move, marks, title, extra)."""
    def __init__(self, part):
        self.part, self.n = part, part[4] if part else ""
        self.step = {"1": "", "2": "1", "3": "2", "4": "3"}[self.n]
        self.pics, self.line, self.said, self.cues = {}, [], [], []
        self.closed, self.pose, self.keep = True, OPEN, ALL
        self.letter, self.title, self.extra, self.marks, self.floats = "", "", (), (), ()
        self.view, self.leaves, self.last = I.NEAR, travellers(), None
        for row in open(os.path.join(HERE, part + ".txt"), encoding="utf-8"):
            what, _, rest = row.strip().partition(" ")
            if what and what[0] != "#":
                getattr(self, "c_" + what)(rest)
        self.rest(1.5)

    # -- pictures and frames
    def picture(self, pose, move=None, go=None, key=None, i=0):
        """The name of a picture; the same picture has the same name in every part."""
        if key is None:
            key = hashlib.sha1(repr((sorted((repr(q), np.round(a, 3).tolist()) for q, a in pose.items()), sorted(map(repr, self.keep)), self.eye())).replace("-0.0", "0.0").encode()).hexdigest()[:12]
        name = f"{key}-{i:03d}"
        self.pics[name] = pose, move, self.keep, go, self.eye()
        return name

    def eye(self):
        return (G.VIEW3["yaw"], G.VIEW3["pitch"]) if self.step == "3" else tuple(P.VIEW)

    def look(self, name=None, move=None):
        if name is None:
            name = self.picture(twisted(self.pose, 1) if self.closed else self.pose)
        return name, self.letter, () if self.closed or any(k == "goal" for k, _ in self.extra) else self.floats, move, self.marks, self.title, self.extra

    def show(self, look, seconds=0.0, frames=0, fade=0.3):
        """Comes to this look, softly if it is another one, and stands."""
        old = self.line[-1][3] if self.line else self.view
        if self.last and (self.last != look and fade or old != self.view):
            n = round(fade * FPS) if old == self.view else ZOOM                       # another view: it goes there smoothly
            for t in (round(smooth(i / n), 4) for i in range(1, n + 1)):
                self.line.append((self.last, look, t, self.view if old == self.view or t == 1 else tuple(a + (b - a) * t for a, b in zip(old, self.view))))
        self.line += [(look, look, 0, self.view)] * (frames or round(seconds * FPS))
        self.last = look

    def rest(self, seconds):
        self.show(self.look(), seconds)

    def setting(self, step):
        """The view and the floating faces of a step."""
        self.step, self.view = step, VIEWS[step]
        far = G.far_for({"1": ["R"], "2": ["R"], "3": ["B", "R"], "": ["R"]}[step])
        self.floats = tuple((f, far.get(f, G.PLACE[f][1]), 1.0) for f in I.NORMAL if f in FLOAT[step])

    def colours(self, step):
        self.keep = {"1": frozenset(CORNERS), "2": frozenset(STARS | CORNERS), "3": frozenset(STARS | CORNERS | leaves_home(self.pose)), "": ALL}[step]

    def c_voice(self, rest):
        pass

    def c_title(self, rest):
        self.title = rest
        self.marks = tuple(m for m in self.marks if m[0] == "pink") if self.step == "3" else ()
        self.extra = tuple(e for e in self.extra if e[0] not in ("map", "arrows", "goal"))
        self.rest(0.5)

    def c_card(self, rest):
        self.extra = () if rest == "off" else (("card", rest),)

    def c_wait(self, rest):
        self.rest(float(rest))

    def c_show(self, rest):
        self.extra = tuple(e for e in self.extra if e[0] == "card")
        self.marks, self.letter = (), ""
        self.closed = rest in ("solved", "mixed")
        self.pose = POSES[{"solved": "solved open", "mixed": "after-mix"}.get(rest, rest)]
        self.setting({"1": "", "2": "1", "3": "2", "4": "3"}[self.n])
        self.colours("" if "solved" in rest or self.n == "1" else self.step)
        self.rest(1.0)

    def c_text(self, rest):
        from_, words = len(self.line), rest
        self.rest(0.3)
        self.said.append((words, from_ + 9))
        self.rest(seconds(words) + 0.45)

    def c_outline(self, rest):
        words = rest.split()
        kinds = {"stars": STARS, "corners": CORNERS, "leaves": LEAVES}
        if rest in kinds:
            own = kinds[rest]
        elif rest in ("none", "wrong-corners"):
            own = {("corner", corner(x.split(":")[0])) for x in SOLVE["close"].split()} if rest != "none" else ()
            own = {C.there({q: a for q, a in self.pose.items() if q[0] == "corner"}, self.spot(k)) for _, k in own}
        elif words[0] == "star":
            own = {("star", AXIS[NAME[words[1]]])}
        else:
            own = {corner_piece([w for w in words if w != "corner"])}
        self.marks = tuple(("pink", q, True) for q in sorted(own, key=repr))
        self.rest(0.3)

    @staticmethod
    def spot(c):
        return OPEN[("corner", c)] @ P.MIDDLE[("corner", c)]

    def c_leaf(self, rest):
        leaf = self.leaves[int(rest) - 1]
        self.goal = C.there({q: a for q, a in self.pose.items() if q[0] == "leaf"}, self.place_of(leaf))
        self.keep = frozenset(STARS | CORNERS | leaves_home(self.pose) | {leaf})
        self.marks = ("pink", leaf, True), ("cyan", self.goal, True)
        self.rest(0.3)

    def place_of(self, leaf):
        """Where the leaf belongs now: beside its own corner."""
        c = ("corner", leaf[1])
        return self.pose[c] @ np.linalg.inv(OPEN[c]) @ OPEN[leaf] @ P.MIDDLE[leaf]

    def c_letters(self, rest):
        self.extra = tuple(e for e in self.extra if e[0] != "letters") + ((("letters", rest),) if rest != "off" else ())
        self.rest(0.4)

    def c_map(self, rest):
        self.extra = tuple(e for e in self.extra if e[0] != "map") + (("map", rest),)
        self.rest(0.4)

    def c_arrows(self, rest):
        self.extra += (("arrows", rest),)
        self.rest(0.6)

    def c_goal(self, rest):
        """The goal beside the puzzle, small; it goes with the next sentence but one, or with the play."""
        pose, keep = self.pose, self.keep
        self.keep = {"corners": frozenset(CORNERS), "stars": frozenset(STARS | CORNERS), "leaves": ALL}[rest]
        step, self.step = self.step, ""
        name = self.picture(P.matrices(0))
        self.pose, self.keep, self.step = pose, keep, step
        self.extra = tuple(e for e in self.extra if e[0] != "goal") + (("goal", name),)
        self.pending_goal = True
        self.rest(0.4)

    def without_goal(self):
        self.extra = tuple(e for e in self.extra if e[0] not in ("goal", "arrows"))

    # -- moves
    def c_play(self, rest):
        """The whole step, fast, without arrows."""
        self.rest(0.5)
        self.without_goal()
        if self.closed:
            self.opening()
        self.setting(rest)
        self.colours(rest)
        self.rest(0.5)
        for m in SOLVE[rest].split():
            if m == "/":
                continue
            part, key = step(self.pose, m), self.key(m, "quick")
            for i in range(1, QUICK + 1):
                self.show(self.look(self.picture(part(i / QUICK), None, None, key, i)), frames=1, fade=0)
            self.pose = part(1)
        if rest == "3":
            self.colours("3")
        self.rest(1.5)

    def key(self, m, kind):
        what = repr((kind, m, sorted((repr(q), np.round(a, 3).tolist()) for q, a in self.pose.items()), sorted(map(repr, self.keep)), self.eye()))
        return hashlib.sha1(what.replace("-0.0", "0.0").encode()).hexdigest()[:12]

    def twisting(self, pose, kind, shares):
        key = self.key("", kind)
        for i, t in enumerate(shares):
            self.show(self.look(self.picture(twisted(pose, t), None, None, key, i)), frames=1, fade=0.3 if i == 0 else 0)

    def opening(self):
        self.twisting(self.pose, "open", [1 - smooth(i / WHOLE) for i in range(WHOLE + 1)])
        self.closed = False                                  # only now the hidden faces come: their drawing is that of the turning position

    def c_do(self, rest):
        if rest == "open":
            return self.opening()
        if rest in ("close", "close-half"):
            self.keep, self.letter, self.closed = ALL, "", True
            self.twisting(self.pose, "close", [smooth(i / WHOLE) for i in range(WHOLE + 1)])
            self.view = I.NEAR
            if rest == "close-half":
                return self.rest(0.5)
        if rest in ("close", "close-clicks"):
            pose = dict(self.pose)
            own = {q: int(x.split(":")[1]) for x in SOLVE["close"].split() for q in pose
                   if q[0] != "star" and np.allclose(M.cap(pose[q], q), corner(x.split(":")[0]))}
            key = self.key("", "clicks")
            at = lambda t: {q: P.spin(M.cap(a, q), -120 * own.get(q, 0) * t) @ a if q in own else a for q, a in pose.items()}      # noqa: E731
            for i in range(WHOLE + 1):
                self.show(self.look(self.picture(twisted(at(smooth(i / WHOLE)), 1), None, None, key, i)), frames=1, fade=0.3 if i == 0 else 0)
            self.pose = at(1)
            return self.rest(1.2)
        self.without_goal()
        for m in rest.split():
            self.move(m)

    def move(self, m):
        hold = m.startswith("hold")
        n = WHOLE if hold or m[0] == "y" else TURN
        self.letter = "" if hold else m
        part, go, key = step(self.pose, m), None if hold else tuple(I.movers(self.pose, m)), self.key(m, "move")
        names = [self.picture(part(smooth(i / n)), None if hold else m, go, key, i) for i in range(n + 1)]
        self.show(self.look(names[0], m), 0.5)
        for name in names[1:]:
            self.show(self.look(name, m), frames=1, fade=0)
        self.show(self.look(names[-1], m), 0.15)
        self.pose = part(1)
        if self.step == "3" and self.marks and self.marks[-1][0] == "cyan":
            leaf = self.marks[0][1]
            if np.allclose(self.place_of(leaf), self.pose[leaf] @ P.MIDDLE[leaf], atol=1e-3):      # it is home: no more outline of a place
                self.keep = frozenset(STARS | CORNERS | leaves_home(self.pose) | {leaf})
                self.marks = self.marks[:1]
        self.rest(0.25)
        self.letter = ""


def voices(words):
    """(the English sentence, the Hebrew one or "")"""
    return " ".join(words.replace("|", " ").split()), HEBREW.get(words, "").replace("|", " ")


def read_hebrew():
    path = os.path.join(HERE, "hebrew.txt")
    if not os.path.exists(path):
        return {}
    blocks = [b.split("\n") for b in open(path, encoding="utf-8").read().strip().split("\n\n")]
    return {b[0]: b[1] for b in blocks if b[0][0] != "#"}


HEBREW = read_hebrew()
LENGTHS = os.path.join(HERE, "voice_lengths.json")            # {sentence: seconds}, English and Hebrew, when they are spoken
KNOWN = json.load(open(LENGTHS, encoding="utf-8")) if os.path.exists(LENGTHS) else {}


def seconds(words):
    """How long a sentence needs, in the longer one of its voices; guessed until it is spoken."""
    return max(KNOWN.get(s, len(s) / 14 + 0.4) for s in voices(words) if s)


BASE = I.Joiner                                            # the main part gives I.Joiner another meaning for `join`


class Joiner(C.Joiner):
    def __init__(self, film, folder, height):
        self.film, self.clip = film, "film"
        self.lines = ({k: (v[0], v[1], v[2] != ALL) for k, v in film.pics.items()},)
        BASE.__init__(self, folder, height, {k: (v[0], v[1]) for k, v in film.pics.items()})
        self.marks, self.fade = (), 1

    def colour(self, name, q, colour, goes):
        return colour if q in self.film.pics[name][2] else C.GREY

    def seen(self, name, marks):
        return [(G.CYAN if what == "cyan" else G.PINK, G.RIM_DARK if what == "cyan" else (255, 255, 255), q, 1) for what, q, _ in marks]

    def puzzle(self, name):
        """A corner's outline goes round every side of it that is seen."""
        from PIL import Image
        marks, self.marks = self.marks, [m for m in self.marks if m[2][0] != "corner"]
        im, self.marks = super().puzzle(name), marks
        own = [m for m in marks if m[2][0] == "corner"]
        if not own:
            return im
        ident = np.array(Image.open(os.path.join(self.folder, name + ".id.png")).convert("RGBA"))
        ident = np.where(ident[..., 3] > 127, ident[..., 0], 0).astype(int)
        clear, k = (ident != GUIDE.BODY) & (ident != GUIDE.EDGE), im.width / I.ROOM
        masks = [(m, ident == i + 1) for m in own for i, (p, _) in enumerate(GUIDE.SIDES) if p == m[2]]
        for m, mask in masks:
            mask = GUIDE.biggest_part(mask) if mask.any() else mask
            if mask.sum() < 0.02 * k * k:
                continue
            for w, c in ((0.056, m[1]), (0.040, m[0])):
                line = GUIDE.grown(mask, max(1, round(w * k))) & ~mask & clear
                im.paste(Image.new("RGBA", im.size, c + (255,)), (0, 0), Image.fromarray((line * 255).astype("uint8")))
        return im

    def look(self, look, view):
        from PIL import Image, ImageDraw, ImageFont
        name, letter, floats, move, marks, title, extra = look
        I.SEEN = I.camera("F", "U", *self.film.pics[name][4])
        self.marks = self.seen(name, marks)
        i, n = int(name[-3:]), WHOLE if move and (move[0] in "hy") else TURN
        self.fade = 1 - min(i, n - i, QUICK) / QUICK if move else 1                  # in a turn the faces leave their names
        im = BASE.look(self, (name, letter, floats, None), view).convert("RGBA")
        d, h, w = ImageDraw.Draw(im), self.h, self.w
        if title:
            d.text((w * 0.022, h * 0.965), title, fill=(60, 59, 56), font=G.bold(round(h * 0.042)), anchor="ls")
        for what, value in extra:
            if what == "letters":
                r = 0.2 * h / view[1]
                for (c, text) in G.STEP3:
                    x, y = self.xy(0.98 * np.array(corner(c)), view, cam=I.SEEN)
                    d.ellipse((x - r, y - r, x + r, y + r), fill="white", outline=G.MARK, width=max(2, round(r / 8)))
                    d.text((x, y), text, fill=(22, 22, 20), font=ImageFont.truetype(I.MONO, round(r * 1.35)), anchor="mm")
            elif what == "goal":
                size = round(h * 0.50)
                p = Image.open(os.path.join(self.folder, value + ".png")).convert("RGBA")
                k = p.width / I.ROOM * 1.75
                p = p.crop((round(p.width / 2 - k), round(p.height / 2 - k), round(p.width / 2 + k), round(p.height / 2 + k))).resize((size, size), Image.LANCZOS)
                im.alpha_composite(p, (round(w * 0.985 - size), round(h * 0.42)))
                d.text((w * 0.985 - size / 2, h * 0.40), "the goal", fill=(140, 139, 134), font=G.bold(round(h * 0.036)), anchor="mm")
            elif what == "map":
                self.map(d, value)
            elif what == "card":
                y = h * 0.42
                for row in value.split("|"):
                    d.text((w * 0.965, y), row, fill=G.INK, font=G.bold(round(h * 0.048)), anchor="rm")
                    y += h * 0.075
            elif what == "arrows":
                y = h * 0.44
                for row in ("back star \u2192 top", "top star \u2192 front", "front star \u2192 back"):
                    d.text((w * 0.022, y), row, fill=(60, 59, 56), font=G.bold(round(h * 0.036)), anchor="lm")
                    y += h * 0.065
        return im.convert("RGB")

    def map(self, d, value):
        """The simple cube, held as our puzzle: the corner just done at the bottom front left, white at the bottom."""
        order = ["blue", "red", "green", "orange"]                    # round white, from left to right as you walk round it
        words = [c for c in value.split() if c in order]
        k = next((i for i in range(4) if {order[i], order[(i + 1) % 4]} == set(words)), 0)
        left, front, top = order[k], order[(k + 1) % 4], "yellow"
        cam, unit = I.camera("F", "U", *P.VIEW), self.h * 0.098
        x0, y0 = self.w * 0.9, self.h * 0.76
        at = lambda v: (x0 + (cam @ v)[0] * unit, y0 - (cam @ v)[1] * unit)      # noqa: E731
        for side, colour in (("L", left), ("U", top), ("F", front)):
            n = np.array(AXIS[side], float)
            a = np.array((0, 0, 1.0)) if side == "L" else np.array((1.0, 0, 0))
            b = np.array((0, 1.0, 0)) if side != "U" else np.array((0, 0, 1.0))
            for i in (-1, 1):
                for j in (-1, 1):
                    mid = n + a * i / 2 + b * j / 2
                    d.polygon([at(mid + a * s / 2 + b * t / 2) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))],
                              fill=tuple(P.COLOUR[NAME[colour]]), outline=G.BODY, width=max(2, round(unit * 0.05)))
        for text, v in (("1", (-0.5, -0.5, 1)), ("2", (0.5, -0.5, 1))):
            x, y = at(np.array(v, float))
            r = unit * 0.27
            d.ellipse((x - r, y - r, x + r, y + r), fill="white", outline=G.MARK, width=max(2, round(r / 8)))
            d.text((x, y), text, fill=(22, 22, 20), font=G.bold(round(r * 1.3)), anchor="mm")
        d.text((self.w * 0.925, self.h * 0.55), "the map", fill=(140, 139, 134), font=G.bold(round(self.h * 0.036)), anchor="mm")

    def word(self, d, x, y, text, unit, shown=255):
        if round(shown * self.fade):                                                 # (letters of no ink would cut a hole)
            BASE.word(d, x, y, text, unit, round(shown * self.fade))


def still_frames(line):
    """The end of every rest that differs from the one before, and the middle of every move."""
    out, old = [], None
    for i, (a, b, share, _) in enumerate(line):
        if a != b:
            continue
        end = i + 1 == len(line) or line[i + 1][0] != a or line[i + 1][1] != a
        what = a[:2] + a[4:] if a[3] is None else a[3:] + (a[0][:12],)
        if (a[3] is None and end and i and line[i - 1][0] == a or a[3] and a[0].endswith("-018")) and what != old:
            out.append(i)
            old = what
    return out


class Many:
    """One joiner for the frames of all films, for the full video."""
    def __init__(self, films, folder, height):
        self.joiners = [Joiner(f, folder, height) for f in films]
        self.h, self.w = self.joiners[0].h, self.joiners[0].w
        self.at = {}
        for f, j in zip(films, self.joiners):
            for item in f.line:
                self.at.setdefault(item, j)

    def frame(self, item):
        return self.at[item].frame(item)


def sheet(film, folder, height, out, columns=6, width=640):
    """A still of every scene, with its second; those that aren't drawn yet are left out."""
    from PIL import Image, ImageDraw
    j, h = Joiner(film, folder, height), width * 9 // 16
    there = [n for n in still_frames(film.line) if os.path.exists(os.path.join(folder, film.line[n][0][0] + ".id.png"))]
    there = [n for n in there if all(os.path.exists(os.path.join(folder, v + ".id.png")) for k, v in film.line[n][0][6] if k == "goal")]
    big = Image.new("RGB", (columns * width, -(-len(there) // columns) * h), "white")
    for i, n in enumerate(there):
        small = j.frame(film.line[n]).resize((width, h), Image.LANCZOS)
        d = ImageDraw.Draw(small)
        d.text((width - 8, h - 8), f"{n / FPS:.1f} s", fill="black", font_size=16, anchor="rd")
        d.rectangle((0, 0, width - 1, h - 1), outline="#c8c6c0")
        big.paste(small, (i % columns * width, i // columns * h))
    big.save(out, quality=88)
    print(out, len(there), "of", len(still_frames(film.line)), "stills")


def draw(films, folder, height, samples, part, stills):
    import arrows3d as A
    P.build()
    GUIDE.GPU = gpu = os.environ.get("CUBE_GPU") == "1"
    px = round(height * I.ROOM / I.NEAR[1] / 2) * 2
    os.makedirs(folder, exist_ok=True)
    pics = {}
    for f in films:
        used = {n for i in (still_frames(f.line) if stills else range(len(f.line))) for look in f.line[i][:2]
                for n in [look[0]] + [v for k, v in look[6] if k == "goal"]}
        pics.update({n: f.pics[n] for n in used})
    names, last = sorted(pics), None
    for i, name in enumerate(names):
        path = os.path.abspath(os.path.join(folder, name))
        if i % part[1] != part[0] - 1 or os.path.exists(path + ".png") and os.path.exists(path + ".id.png"):
            continue
        pose, m, keep, go, eye = pics[name]
        key = name[:12]
        if key != last:
            A.clear()
            if m:
                c, turn, wide = G.arrow_of(m)
                A.put((0, 1.3, 0) if c == "y" else corner(c), turn, A.TWIST if wide == "twist" else A.WHOLE if c == "y" else A.TURN,
                      I.camera("F", "U", *eye)[2], G.INK)
            P.paint(P_START, [q for q in pose if q not in keep], ())
            last = key
        M.show(pose)
        view = dict(yaw=eye[0], pitch=eye[1], px=px, scale=I.ROOM)
        P.render(path + ".png", samples=samples, gpu=gpu, **view)
        GUIDE.numbers(path + ".id.png", **view)
        print(f"{name}, {i + 1} of {len(names)}", flush=True)


P_START = I.START


def check(film):
    """What the pictures show is what model.py says: after the whole solve every surface is where the model has it."""
    places = M.surfaces(OPEN)
    home = lambda q, i: (q[1], q[1]) if q[0] == "star" else (q[1], AXIS[P.OUTLINES[q][i][0]]) if q[0] == "corner" else q      # noqa: E731
    for k, state in zip(("after-mix", "after-1", "after-2", "after-3"), V.check()):
        now = M.surfaces(POSES[k])
        for spot, (q, i) in now.items():
            p, j = places[spot]
            assert state[home(p, j)] == I.START[home(q, i)], k
    if film.n in "1234" and film.n != "2":
        assert film.closed or film.n == "3"
    if film.n in "14":                                         # closed and every face in one colour
        end = twisted(film.pose, 1)
        shut = P.matrices(0)
        rel = end[("corner", corner("URF"))] @ np.linalg.inv(shut[("corner", corner("URF"))])
        for q, a in end.items():                               # a star may have turned round itself: it looks the same
            good = np.allclose(rel @ np.array(q[1], float), a @ np.linalg.inv(shut[q]) @ np.array(q[1], float), atol=1e-3) if q[0] == "star" else np.allclose(rel @ shut[q], a, atol=1e-3)
            assert good, f"the film doesn't end solved: {q}"


if __name__ == "__main__":
    args = sys.argv[1:]
    P.check()
    names = ["part1-story", "part2-step1", "part3-step2", "part4-step3"] if args[0] == "all" else [args[0]]
    films = [Film(n) for n in names]
    for n, f in zip(names, films):
        check(f)
        print(f"{n}: ok; {len(f.line) / FPS:.0f} s, {len(f.pics)} pictures, {len(f.said)} sentences", flush=True)
    if args[1:2] == ["draw"]:
        k = tuple(map(int, args[args.index("--part") + 1].split("/"))) if "--part" in args else (1, 1)
        draw(films, args[2], int(args[3]), int(args[4]), k, "--stills" in args)
    elif args[1:2] == ["sheet"]:
        sheet(films[0], args[2], int(args[3]), args[4])
    elif args[1:2] == ["join"]:
        I.story, I.Joiner = (lambda: (None, [x for f in films for x in f.line])), (lambda folder, height: Many(films, folder, height))
        I.join(args[2], int(args[3]), *args[4:])
