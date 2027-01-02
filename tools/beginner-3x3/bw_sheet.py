"""Make the 3x3 beginner guide's black-and-white cheat sheet: its pictures (img/bw/) and the page (cheat-sheet-bw.html).

Boaz, 2026-12-25: one page (two at most), small and packed like the bandaged 5x5's. He prints in black and white: no
colours, a colour is its letter, light grey is what doesn't matter (how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md, section 5). One picture for
each case, before the moves, with an arrow to where the piece goes (the empty thick frame); mirrors have their own.

The moves are model.py's, and every picture is checked: the moves really bring the piece to the frame.

    python3 tools/beginner-3x3/bw_sheet.py [OUTDIR]     # then: node tools/cheat-sheet-fit.js beginner-3x3

OUTDIR: another folder than guides/beginner-3x3, for a preview.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.abspath(os.path.join(HERE, "..", "..", "guides", "beginner-3x3"))
sys.path.insert(0, GUIDE)
sys.path.append(os.path.join(HERE, ".."))
import contact  # noqa: E402
import figures as F  # noqa: E402
import model as M  # noqa: E402

OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else GUIDE
VERSION = "0101bw4"                 # in the page's picture links: a new one when the pictures change
S = 30                              # one sticker, in the pictures' own units
FAR = 3.05                          # how far out a hidden face floats
SHADE = {(0, 1, 0): "#f3f3f3", (0, 0, 1): "#e6e6e6", (1, 0, 0): "#d9d9d9"}
HIDDEN = {"left": (-1, 0, 0), "back": (0, 0, -1), "bottom": (0, -1, 0)}
LABEL_AT = {"front": (-2.0, 2.75), "left": (-4.0, .72), "back": (4.0, .72), "bottom": (2.2, 5.75)}      # in stickers
UP, FRONT, RIGHT, LEFT, BACK, DOWN = (M.NORMAL[k] for k in "UFRLBD")
CROSS = ("UF", "UR", "UB", "UL")


def letter(st, p, n):
    return M.col(st, p, n)[0].upper()


class Pic:
    """Drawn round (0, 0); save() cuts the paper to fit."""

    def __init__(self):
        self.p, self.over, self.box = [], [], []

    def poly(self, q, fill, stroke, width):
        self.box += q
        self.p.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in q)}" fill="{fill}" stroke="{stroke}" '
                      f'stroke-width="{width}" stroke-linejoin="round"/>')

    def letter(self, x, y, s, size=.72):
        self.over.append(f'<text x="{x:.1f}" y="{y + .355 * size * S:.1f}" font-size="{size * S:.0f}" class="l">{s}</text>')

    def word(self, x, y, s, size=.6):
        self.box += [(x - .3 * size * S * len(s), y - .5 * size * S), (x + .3 * size * S * len(s), y + .5 * size * S)]
        self.over.append(f'<text x="{x:.0f}" y="{y + .35 * size * S:.0f}" font-size="{size * S:.0f}" class="w">{s}</text>')

    def arrow(self, a, b, bend, cut=(.5, .3), fine=False):
        """From a to b, bowed by `bend` stickers to the left of a -> b; it starts and ends `cut` stickers off. fine: thin and whole, for several in one picture."""
        (x0, y0), (x1, y1) = a, b
        dx, dy = x1 - x0, y1 - y0
        ln = math.hypot(dx, dy)
        qx, qy = (x0 + x1) / 2 + dy / ln * bend * S, (y0 + y1) / 2 - dx / ln * bend * S
        ends = []
        for x, y, k in ((x0, y0, cut[0]), (x1, y1, cut[1])):
            dl = math.hypot(qx - x, qy - y)
            ends.append((x + (qx - x) * k * S / dl, y + (qy - y) * k * S / dl))
        (x0, y0), (x1, y1) = ends
        h, t = 13 if fine else 17, math.atan2(y1 - qy, x1 - qx)
        side = " ".join(f"{x1 - h * math.cos(t + k):.1f},{y1 - h * math.sin(t + k):.1f}" for k in (-.45, .45))
        path = f'<path d="M{x0:.1f},{y0:.1f} Q{qx:.1f},{qy:.1f} {x1 - .75 * h * math.cos(t):.1f},{y1 - .75 * h * math.sin(t):.1f}" fill="none" '
        self.over.append(path + f'stroke="#fff" stroke-width="{6 if fine else 8}"/>' + path + ('stroke="#000" stroke-width="2.6"/>' if fine else 'stroke="#000" stroke-width="4" stroke-dasharray="9 4.5"/>')
                         + f'<polygon points="{x1:.1f},{y1:.1f} {side}" fill="#000" stroke="#fff" stroke-width="1.5"/>')
        for k in range(11):                                  # the bow, for the paper's size
            t = k / 10
            self.box.append(tuple((1 - t) ** 2 * p + 2 * t * (1 - t) * q + t * t * r for p, q, r in ((x0, qx, x1), (y0, qy, y1))))

    def save(self, name, alt):
        xs, ys = [x for x, _ in self.box], [y for _, y in self.box]
        x0, y0, w, h = min(xs) - 4, min(ys) - 4, max(xs) - min(xs) + 8, max(ys) - min(ys) + 8
        style = ("<style>text{font-family:system-ui,-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;text-anchor:middle;fill:#000}"
                 ".l{font-weight:700}.w{fill:#333}</style>")
        with open(os.path.join(OUT, "img", "bw", name), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {y0:.0f} {w:.0f} {h:.0f}" role="img" aria-label="{alt}">'
                    f'{style}<rect x="{x0:.0f}" y="{y0:.0f}" width="{w:.0f}" height="{h:.0f}" fill="#fff"/>' + "\n".join(self.p + self.over) + "</svg>\n")
        return f'<img src="img/bw/{name}?v={VERSION}" style="--w:{w / S:.2f}" alt="{alt}">'


class Cube(Pic):
    """The cube, front = left half, with the named hidden faces floating beside it."""

    def __init__(self, st, only=()):
        super().__init__()
        self.st = st
        self.off = {HIDDEN[n]: tuple(FAR * k for k in HIDDEN[n]) for n in only} | {n: (0, 0, 0) for n in F.VIEW}
        for n in self.off:
            for p in M.PIECES:
                if n in M.normals(p):
                    self.sticker(p, n, SHADE.get(n, "#eeeeee"), "#8a8a8a", 1.2, .5)
            u, v = F.axes(n)
            self.poly([self.xy(q, n) for q in F.quad(tuple(1.5 * k for k in n), u, v, 1.5)], "none", "#000", 2)
        for n in ["front", *only]:
            self.word(*(k * S for k in LABEL_AT[n]), n)

    def xy(self, v, n):
        return F.proj(tuple(v[i] + self.off[n][i] for i in range(3)), 0, 0, S)

    def at(self, p, n):
        return self.xy(tuple(p[i] + .5 * n[i] for i in range(3)), n)

    def sticker(self, p, n, fill, stroke, width, d=.47):
        u, v = F.axes(n)
        self.poly([self.xy(q, n) for q in F.quad(tuple(p[i] + .5 * n[i] for i in range(3)), u, v, d)], fill, stroke, width)

    def show(self, *places, bold=False):
        """The colours' letters of the pieces at these places, on every face that is drawn."""
        for p in places:
            for n in M.normals(p):
                if n in self.off:
                    self.sticker(p, n, "#fff", "#000", 4.5 if bold else 1.4, .46)
                    self.letter(*self.at(p, n), letter(self.st, p, n))

    def goal(self, p):
        for n in M.normals(p):
            if n in self.off:
                self.sticker(p, n, "#fff", "#000", 5)


class Top(Pic):
    """The top layer from above, front at the bottom; each side's top row as a strip."""
    C, G = 1.0 * S, .74 * S

    def __init__(self, st):
        super().__init__()
        self.st = st
        for p in M.layer(1):
            for n in M.normals(p):
                self.square(p, n, "#e9e9e9", "#8a8a8a", 1.2)
        q = 1.5 * self.C
        self.poly([(-q, -q), (q, -q), (q, q), (-q, q)], "none", "#000", 2.4)
        self.last = q + self.G

    def at(self, p, n):
        far = 1.5 * self.C + self.G / 2
        return tuple(far * n[i] if n[i] else p[i] * self.C for i in (0, 2))

    def square(self, p, n, fill, stroke, width):
        x, y = self.at(p, n)
        a, b = (self.G if n[0] else self.C) / 2 - 1, (self.G if n[2] else self.C) / 2 - 1
        self.poly([(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)], fill, stroke, width)

    def show(self, p, n, bold=False):
        self.square(p, n, "#fff", "#000", 3.6 if bold else 1.4)
        self.letter(*self.at(p, n), letter(self.st, p, n), .72 if n == UP else .66)

    def centres(self):                                       # each side's centre: a letter in a ring, next to its strip
        r = .42 * S
        for n in (FRONT, RIGHT, BACK, LEFT):
            x, y = ((self.last + r + 3) * n[i] for i in (0, 2))
            self.box += [(x - r, y - r), (x + r, y + r)]
            self.p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#fff" stroke="#000" stroke-width="1.4"/>')
            self.letter(x, y, letter(self.st, n, n), .62)
        self.last += 2 * r + 3

    def front(self):
        self.word(0, self.last + .42 * S, "front")


def code(moves, longest=17):
    """The moves on one line, or on two as equal as they go."""
    mv = moves.split(" ")
    k = len(mv) if len(moves) <= longest else (len(mv) + 1) // 2
    return "<br>".join(f"<code>{' '.join(part)}</code>" for part in (mv[:k], mv[k:]) if part)


def figure(title, *shown):
    """The title, then the moves over their picture; a case with its mirror: both, side by side."""
    return (f'<figure class="n{len(shown)}"><p class="t">{title}</p>'
            + "".join(f'<p class="mv">{code(mv)}</p>' for mv, _ in shown) + "".join(img for _, img in shown) + "</figure>")


# ---- step 1: white on top, blue in front
def cross(name, title, seq, hidden, bend):
    st = F.cross_before(seq)
    at, home = M.where(st, F.WB), M.pos("UF")
    assert M.fits(M.run(seq, st), home), name
    p = Cube(st, hidden)
    p.show(FRONT, UP)
    if at != home:
        p.goal(home)
    p.show(at, bold=True)
    if at != home:
        n = next(n for n in (FRONT, RIGHT, LEFT, DOWN, BACK) if n in M.normals(at) and n in p.off)
        p.arrow(p.at(at, n), p.at(home, FRONT), bend)
    return seq, p.save(f"cross-{name}.svg", f"White cross, {title}. {seq}.")


def cross_down():
    """An edge on top in another edge's place: only taken down, to the front right."""
    seq = "U " + M.CROSS_OUT + " U'"
    st = M.run(F.Z2 + " " + M.inverse(seq + " " + M.CROSS_RIGHT_FRONT))
    at, to = M.pos("UB"), M.pos("FR")
    assert M.where(st, F.WB) == at and M.where(M.run(seq, st), F.WB) == to
    p = Cube(st, ["back"])
    p.show(FRONT, UP)
    p.goal(to)
    p.show(at, bold=True)
    p.arrow(p.at(at, UP), p.at(to, RIGHT), 1.0)
    return seq, p.save("cross-down.svg", f"White cross, the edge is on top in a wrong place: take it down. {seq}.")


def step1():
    def two(title, *cases):
        return figure(title, *(cross(name, title.lower(), seq, hidden, bend) for name, seq, hidden, bend in cases))
    return [
        two("Front, white on the side", ("side", M.CROSS_RIGHT_SIDE, [], -.75), ("side-m", M.CROSS_LEFT_SIDE, ["left"], .75)),
        two("Front, white in front", ("front", M.CROSS_RIGHT_FRONT, [], -.75), ("front-m", M.CROSS_LEFT_FRONT, ["left"], .75)),
        two("Back, white at the back", ("back", M.CROSS_BACK_RIGHT_BACK, ["back"], .9), ("back-m", M.CROSS_BACK_LEFT_BACK, ["left", "back"], -.9)),
        two("Back, white on the side", ("back-side", M.CROSS_BACK_RIGHT_SIDE, ["back"], .9), ("back-side-m", M.CROSS_BACK_LEFT_SIDE, ["left", "back"], -.9)),
        two("Bottom, under its place", ("bottom", M.CROSS_BOTTOM_DOWN, ["bottom"], 1.0), ("bottom-front", M.CROSS_BOTTOM_FRONT, ["bottom"], 1.0)),
        figure("On top: wrong place, or flipped", cross_down(), cross("flipped", "in its place but flipped", M.CROSS_FLIPPED, [], 0))]


# ---- step 2: white on top
def step2():
    home, low, out = M.pos("UFR"), M.pos("DFR"), []
    before = lambda seq: M.run(F.Z2 + " " + M.inverse(seq))
    down = next(st for st in (before(M.CORNER_WHITE_DOWN + " " + nxt) for nxt in (M.CORNER_WHITE_FRONT, M.CORNER_WHITE_RIGHT))
                if M.col(st, low, DOWN) == "white")
    for name, title, st, seq, to in (
            ("front", "White in front", before(M.CORNER_WHITE_FRONT), M.CORNER_WHITE_FRONT, home),
            ("right", "White on the right", before(M.CORNER_WHITE_RIGHT), M.CORNER_WHITE_RIGHT, home),
            ("down", "White down: turn it", down, M.CORNER_WHITE_DOWN, low),
            ("stuck", "On top, wrong", M.run(F.Z2 + " " + M.TWIST), M.CORNER_OUT["UFR"], M.pos("DFL"))):
        cols = M.wanted(st, home)
        at = M.where(st, cols)
        assert M.where(M.run(seq, st), cols) == to, name
        assert to != home or M.fits(M.run(seq, st), home), name
        p = Cube(st, ["bottom"] if name == "down" else [])
        p.show(FRONT, UP, RIGHT)
        if to != at:
            p.goal(to)
        p.show(at, bold=True)
        if to == home:
            n = FRONT if name == "front" else RIGHT
            p.arrow(p.at(at, n), p.at(to, n), 1.0 if n == RIGHT else -1.0, cut=(.45, .3))
        elif to != at:
            p.arrow(p.at(at, FRONT), p.at(to, FRONT), 1.0)
        out.append(figure(title, (seq, p.save(f"corner-{name}.svg", f"White corner. {title}. {seq}."))))
    return out


# ---- step 3: yellow on top
def step3():
    out = []
    for name, title, seq, slot, hidden, bend in (("right", "To the right", M.EDGE_RIGHT, "FR", [], 1.0), ("left", "To the left", M.EDGE_LEFT, "FL", ["left"], -1.0)):
        st, at, to = M.run(M.inverse(seq)), M.pos("UF"), M.pos(slot)
        assert M.where(st, M.wanted(M.SOLVED, to)) == at and M.fits(M.run(seq, st), to)
        p = Cube(st, hidden)
        p.show(FRONT, RIGHT, *([LEFT] if hidden else []))
        p.goal(to)
        p.show(at, bold=True)
        p.arrow(p.at(at, FRONT), p.at(to, FRONT), bend)
        out.append((seq, p.save(f"middle-{name}.svg", f"Second layer, the edge goes {title.lower()}. {seq}.")))
    return [figure("To the right, to the left", *out)]


# ---- step 4: from above
def step4a():
    out = []
    seq = M.FUR                                              # the Beginner way: the same every time, dot -> line -> L -> cross
    st = next(st for st in F.ll_states() if not F.shape(st) and len(F.shape(M.run(f"{seq} U {seq} {seq}", st))) == 4)
    for name, title, turn, up in (("dot", "Dot", "", set()), ("line", "Line, left to right", seq + " U", {"UL", "UR"}),
                                  ("l", "L, left and back", seq, {"UL", "UB"})):
        st = M.run(turn, st)
        assert F.shape(st) == up
        p = Top(st)
        p.show(UP, UP)
        end, ways = M.run(seq, st), F.moved_edges(st, seq)
        yellow = lambda s, at: next(n for n in M.normals(at) if M.col(s, at, n) == "yellow")
        for k in CROSS:
            p.show(M.pos(k), yellow(st, M.pos(k)), bold=M.pos(k) in ways)
        signs = []
        for a, b in ways.items():                            # from where the yellow is to where it ends (#277)
            near = .3 * S if a[0] * b[0] + a[2] * b[2] == 0 else 0     # neighbours: a little towards the other one
            (x0, y0), (x1, y1) = ([q + near * c for q, c in zip(p.at(i, yellow(s, i)), (j[0], j[2]))] for s, i, j in ((st, a, b), (end, b, a)))
            out_ = (y1 - y0) * -x0 - (x1 - x0) * -y0          # > 0: the centre is on the left
            bow = math.copysign(.3, -out_) if abs(out_) > 1 else .62
            if yellow(st, a)[1] != yellow(end, b)[1]:        # it turns over
                signs.append(F.turn_sign((x0, y0), (x1, y1), bow * S, .27 * S, "#000"))
            p.arrow((x0, y0), (x1, y1), bow, (.1, 0) if near else (.4, .1), fine=True)
        p.over += signs
        p.front()
        out.append(figure(title, (seq, p.save(f"yellow-{name}.svg", f"Yellow cross, seen from above. {title}. {seq}."))))
    return out


def step4b():
    out, all_fit = [], lambda st: all(M.fits(st, M.pos(k)) for k in CROSS)
    s = M.SWAP
    home = lambda st, k: next(j for j in CROSS if M.pos(j) == M.where(st, M.wanted(st, M.pos(k))))
    for name, title, seq, words in (("left", "Back's edge on the left", f"U' {s} U", "U' swap U"),
                                    ("front", "Back's edge in front", f"{s} U' {s} U", "swap U' swap U"), ("last", "Left ↔ front", s, "swap")):
        st = M.run(M.inverse(seq))
        assert all_fit(M.run(seq, st)) and M.fits(st, M.pos("UR"))
        at = home(st, "UB")
        assert at == {"left": "UL", "front": "UF", "last": "UB"}[name]
        p = Top(st)
        for k in CROSS:
            p.show(M.pos(k), UP)
        for k in CROSS:
            n = next(n for n in M.normals(M.pos(k)) if n != UP)
            p.show(M.pos(k), n, bold=k == at if name != "last" else k in ("UL", "UF"))
        p.centres()
        p.front()
        out.append(figure(title, (words, p.save(f"swap-{name}.svg", f"The cross's side colours, seen from above. {title}. {words}, swap = {s}."))))
    return out


# ---- step 5: from above
def step5():
    out, stays = [], M.pos("UFR")
    for name, title, n in (("once", "This way round", 1), ("twice", "The other way", 2)):
        st = M.run(" ".join([M.CYCLE] * n))
        goes = {st[p][0]: p for p in M.layer(1) if M.kind(p) == "corner" and st[p][0] != p}
        assert len(goes) == 3 and stays not in goes
        p = Top(M.SOLVED)
        p.square(stays, UP, "#fff", "#000", 1.4)
        p.letter(*p.at(stays, UP), "✓", .8)
        for a, b in goes.items():
            (x0, y0), (x1, y1) = p.at(a, UP), p.at(b, UP)
            side = ((x0 + x1) / 2 + S / 3) * (y1 - y0) - ((y0 + y1) / 2 + S / 3) * (x1 - x0)
            p.arrow((x0, y0), (x1, y1), math.copysign(.45, side), cut=(.2, .2))
        p.front()
        out.append(figure(title, ("cycle" + (" ×2" if n == 2 else ""), p.save(f"cycle-{name}.svg", f"Corners to their places, seen from above. {title}. {M.CYCLE}."))))
    return out


# ---- step 6
def step6():
    out, at = [], M.pos("UFR")
    for name, title, n, face in (("right", "Yellow on the right", 1, RIGHT), ("front", "Yellow in front: the same, twice", 2, FRONT)):
        seq = " ".join([M.TWIST] * n)
        st = M.run(M.inverse(seq))
        assert M.col(st, at, face) == "yellow" and M.fits(M.run(seq, st), at)
        p = Cube(st)
        p.show(UP)
        p.show(at, bold=True)
        out.append(figure(title, ("(R' D' R D) ×2", p.save(f"twist-{name}.svg", f"Turn the corners. {title}. (R' D' R D) x2."))))
    return out


PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>3x3 Beginner's Method Cheat Sheet (black and white)</title>
<meta name="description" content="The whole 3x3 beginner's (layer by layer) solve on one small page, for a black-and-white printer (letters for colours): every case of the six steps with its picture and moves.">
<link rel="canonical" href="https://boaznahum.github.io/cubes-solutions/guides/beginner-3x3/cheat-sheet-bw.html">
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/style.css?v=1229c">
<!-- Made by tools/beginner-3x3/bw_sheet.py: change that, not this page. -->
<style>
  .bw { --u: 17px; }
  .bw h1 small { font-size: .6em; font-weight: 600; }
  .bw section { border-top: 2px solid currentColor; margin-top: 10px; padding-top: 4px; line-height: 1.4; }
  .bw h2 { display: inline; margin: 0 5px 0 0; padding: 0; border: 0; font-size: 1.05rem; }
  .bw .say { display: inline; font-size: .9rem; }
  .bw .row { display: flex; flex-wrap: wrap; justify-content: space-around; align-items: flex-start; gap: 10px 14px; margin-top: 6px; }
  .bw figure { margin: 0; text-align: center; }
  .bw figure p { margin: 0; font-size: .85rem; line-height: 1.3; }
  .bw figure .mv code { font-weight: 700; font-size: .95rem; }
  .bw code { background: none; padding: 0; white-space: nowrap; color: inherit; }
  .bw img { display: block; width: calc(var(--w) * var(--u)); max-width: none; height: auto; margin: 3px auto 0; background: #fff; }
  .bw .n2 { display: grid; grid-template-columns: auto auto; justify-content: center; align-content: start; align-items: end; gap: 0 14px; }
  .bw .n2 .t { grid-column: 1 / -1; }
  .bw .title .logo { width: 30px; height: 30px; margin: 4px 0 0; background: none; }
  .bw .key { display: inline-block; box-sizing: border-box; width: .8em; height: .8em; border: 2px solid currentColor; vertical-align: -.05em; }
  @media (max-width: 500px) { .bw { --u: 3.6vw; } }
  @media print {
    .bw { color: #000; --u: 3.2mm; } .bw .top { --u: 3.7mm; }
    body.cheat .bw h1 { font-size: 11pt; margin: 0 0 .8mm; }
    .bw > p, .bw .say, .bw section { font-size: 7.8pt; line-height: 1.25; } .bw > p { margin: 0 0 1mm; }
    .bw section { margin-top: 1.4mm; padding-top: .5mm; border-top-width: 1pt; }
    .bw h2 { font-size: 9.5pt; }
    .bw .row { gap: 1mm 1.5mm; margin-top: 1mm; }
    .bw .two { display: flex; gap: 4mm; } .bw .two section { flex: 1 1 0; } .bw .two section.wide { flex: 1.75 1 0; }
    .bw section, .bw .row, .bw figure { break-inside: avoid; }
    .bw .n2 { gap: 0 2mm; }
    body.cheat .bw .title .logo { width: 6mm; height: 6mm; margin: 0; }
    .bw .key { border-width: 1.2px; }
    .bw figure p { font-size: 7.2pt; line-height: 1.2; }
    .bw figure .mv code { font-size: 8.4pt; }
    .bw img { margin-top: .5mm; }
  }
</style>
</head>
<body class="cheat phone-fit">
<main class="bw">
  <div class="crumb"><a href="./">← 3x3 beginner's method guide</a><button type="button" class="print-btn" onclick="window.print()">Print</button><a class="print-btn" href="cheat-sheet.html">In colour</a></div>
  <div class="title"><img class="logo" src="../assets/logo/logo-round-gray-96.png" width="30" height="30" alt=""><h1>3x3 beginner's method <small>Letters are colours. Grey doesn't matter. <span class="key"></span> it goes here.</small></h1></div>
  <p><code>U D R L F B</code>: that face a quarter turn clockwise, looking straight at it. <code>'</code>: the other way. <code>2</code>: half a turn. <code>y</code>: the whole cube like <code>U</code> (right face to the front). <code>x2</code>: turn the cube over.</p>
  <section>
    <h2>1. White cross</h2><p class="say">White on top. One edge at a time: <code>y</code> until its side colour's centre is in front (here blue). On the bottom: <code>D</code> until it is under its place. On top, wrong place: <code>U</code> until it is on the right, <code>R'</code>, top back.</p>
    <div class="row">@S1A@</div>
    <div class="row">@S1B@</div>
  </section>
  <div class="two">
  <section class="wide">
    <h2>2. White corners</h2><p class="say"><code>y</code> until its place is top front right, <code>D</code> until it is below. On top, wrong: <code>y</code> until the corner is there, take it down.</p>
    <div class="row">@S2@</div>
  </section>
  <section>
    <h2>3. Second layer</h2><p class="say"><code>x2</code>: yellow on top. An edge on top with no yellow: <code>y</code> and <code>U</code> until its side colour fits in front. None on top: a wrong one to the front right, "to the right" once.</p>
    <div class="row">@S3@</div>
  </section>
  </div>
  <div class="two">
  <section>
    <h2>4a. Yellow cross</h2><p class="say">From above. <code>U</code> until it looks like this. Again, until the cross.</p>
    <div class="row top">@S4A@</div>
  </section>
  <section>
    <h2>4b. Its side colours</h2><p class="say"><code>U</code> until the right edge fits. <b>swap</b> = <code>@SWAP@</code></p>
    <div class="row top">@S4B@</div>
  </section>
  </div>
  <div class="two">
  <section>
    <h2>5. Corners to their places</h2><p class="say">They may be turned. <code>y</code> until one that is in its place (✓) is at the front right. None: any side, once. <b>cycle</b> = <code>@CYCLE@</code></p>
    <div class="row top">@S5@</div>
  </section>
  <section>
    <h2>6. Turn the corners</h2><p class="say">No <code>y</code> any more. <code>U'</code> until a wrong corner is at the front right. Repeat. End: <code>U</code>. The layers below look broken between corners: keep going.</p>
    <div class="row">@S6@</div>
  </section>
  </div>
</main>
<script src="../assets/zoom.js?v=1229" defer></script>
<script src="../assets/logo.js" defer></script>
</body>
</html>
"""


def main():
    os.makedirs(os.path.join(OUT, "img", "bw"), exist_ok=True)
    s1, page = step1(), PAGE.replace("@SWAP@", M.SWAP).replace("@CYCLE@", M.CYCLE)
    for key, figs in (("S1A", s1[:2] + s1[4:5]), ("S1B", s1[2:4] + s1[5:]), ("S2", step2()), ("S3", step3()), ("S4A", step4a()), ("S4B", step4b()), ("S5", step5()), ("S6", step6())):
        page = page.replace(f"@{key}@", "\n".join(figs))
    with open(os.path.join(OUT, "cheat-sheet-bw.html"), "w") as f:
        f.write(contact.placed(page, f.name))
    print("wrote cheat-sheet-bw.html and", page.count("<img "), "pictures")


if __name__ == "__main__":
    main()
