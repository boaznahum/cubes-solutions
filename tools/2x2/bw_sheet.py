"""Make the black-and-white cheat sheet of the 2x2 guide: guides/2x2/cheat-sheet-bw.html and its pictures img/bw/.

One picture before each sequence, with an arrow for where the corner goes. Letters are colours; what doesn't matter is
light grey. The states and moves come from the guide's model.py, the drawing's geometry from its figures.py. Change this
file, never the page. Run it after a change of a sequence:

    python3 tools/2x2/bw_sheet.py
"""
import math
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "2x2")
sys.path.insert(0, ROOT)
sys.dont_write_bytecode = True
import figures as F                                                                                   # noqa: E402
import model as M                                                                                     # noqa: E402

V = "1227e"
OUT = os.path.join(ROOT, "img", "bw")
pos, proj = F.pos, F.proj
TINT = {(0, 1, 0): "#f3f3f3", (0, 0, 1): "#e9e9e9", (1, 0, 0): "#dcdcdc", (-1, 0, 0): "#eee", (0, -1, 0): "#eee"}
S = 50                                                  # half the cube's edge
widths = {}


class Pic:
    def __init__(self):
        self.p, self.box = [], [1e9, 1e9, -1e9, -1e9]

    def see(self, *points):
        for x, y in points:
            b = self.box
            self.box = [min(b[0], x), min(b[1], y), max(b[2], x), max(b[3], y)]

    def text(self, x, y, s, size, bold=True, anchor="middle"):
        self.p.append(f'<text x="{x:.1f}" y="{y + size * .36:.1f}" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{s}</text>')

    def poly(self, q, fill, line="#888", w=1.2):
        self.see(*q)
        self.p.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in q)}" fill="{fill}" stroke="{line}" stroke-width="{w}" stroke-linejoin="round"/>')

    def arrow(self, a, b, bow):
        """Dashed, from a to b, bowed to its left by bow (part of its length)."""
        (x0, y0), (x1, y1) = a, b
        qx, qy = (x0 + x1) / 2 + (y1 - y0) * bow, (y0 + y1) / 2 - (x1 - x0) * bow
        t = math.atan2(y1 - qy, x1 - qx)
        ex, ey = x1 - 13 * math.cos(t), y1 - 13 * math.sin(t)
        d = f"M{x0:.1f},{y0:.1f} Q{qx:.1f},{qy:.1f} {ex:.1f},{ey:.1f}"
        head = f"M{x1:.1f},{y1:.1f} L" + " L".join(f"{x1 - 19 * math.cos(t + k):.1f},{y1 - 19 * math.sin(t + k):.1f}" for k in (.45, -.45)) + " Z"
        self.p.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="10"/><path d="{head}" fill="#fff" stroke="#fff" stroke-width="5"/>'
                      f'<path d="{d}" fill="none" stroke="#000" stroke-width="4.5" stroke-dasharray="9 5"/><path d="{head}" fill="#000"/>')

    def save(self, name, label):
        x0, y0, x1, y1 = self.box
        w, h = x1 - x0 + 8, y1 - y0 + 8
        widths[name] = w
        with open(os.path.join(OUT, name + ".svg"), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0 - 4:.1f} {y0 - 4:.1f} {w:.1f} {h:.1f}" role="img" aria-label="{label}">'
                    '<style>text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;fill:#000}</style>\n' + "\n".join(self.p) + "</svg>\n")
        print("wrote img/bw/" + name + ".svg")


def letter(st, p, n):
    return M.col(st, p, n)[0].upper()


def cube(name, label, st, show, thick, to=None, shadows=(), arrow=None):
    """show: corners with their letters. thick: corners with a thick outline. to: the corner's place, an empty thick box."""
    f = Pic()
    faces = [(F.HIDDEN[k], F.SHADOW_D, k) for k in shadows] + [(n, 0, None) for n in F.VIEW]
    mid = lambda p, n, d: tuple(.5 * p[i] + (.5 + d) * n[i] for i in range(3))
    hole = lambda n, d: [tuple((1 + d) * n[i] + .16 * (a * u[i] + b * v[i]) for i in range(3)) for u, v in [F.axes(n)] for a, b in ((-1, 0), (0, -1), (1, 0), (0, 1))]
    at = lambda q: [proj(v, 0, 0, S) for v in q]
    for n, d, word in faces:
        f.poly(at(hole(n, d)), "#555", "none", 0)
        for p in F.CORNERS:
            if F.on(p, n):
                f.poly(at(F.tile(p, n, d)), "#fff" if p in show or p == to else TINT[n])
        f.poly(at(F.quad(tuple((1 + d) * k for k in n), *F.axes(n), 1)), "none", "#000", 2)
        if word:
            x, y = proj(tuple((1 + d) * k for k in n), 0, 0, S)
            dx, dy = {"left": (.45, 1.45), "bottom": (1.15, .85)}[word]
            f.text(x + dx * S, y + dy * S, word, 15, False)
            f.see((x + dx * S, y + dy * S + 9))
    for n, d, _ in faces:
        for p in F.CORNERS:
            if F.on(p, n):
                if p in thick or p == to:
                    f.poly(at(F.tile(p, n, d, .03)), "none", "#000", 5.5)
                if p in show:
                    f.text(*proj(mid(p, n, d), 0, 0, S), letter(st, p, n), 27)
    x, y = -S * F.C30 - 12, 1.75 * S
    f.text(x, y, "front", 15, False)
    f.see((x - 20, y + 8))
    if arrow:
        a, b, bow = arrow
        f.arrow(proj(a, 0, 0, S), proj(b, 0, 0, S), bow)
    f.save(name, label)


def top(name, label, st, good, seq=None, swap=False):
    """From above, with the two rows of the sides folded out. seq: draw where it takes the corners. swap: the two
    others change places."""
    f, c, g = Pic(), 56, 26
    f.poly([(-9, 0), (0, -9), (9, 0), (0, 9)], "#555", "none", 0)              # the hole
    for p in [q for q in F.CORNERS if q[1] == 1]:
        x, y = p[0] * c / 2, p[2] * c / 2
        rect = lambda a, b, w, h, fill, line="#888", k=1.2: f.poly(
            [(a - w / 2, b - h / 2), (a + w / 2, b - h / 2), (a + w / 2, b + h / 2), (a - w / 2, b + h / 2)], fill, line, k)
        f.poly([(a * c, b * c) for a, b in F.rounded(p[0], p[2])], "#fff" if p in good else TINT[(0, 1, 0)])
        for n in ((p[0], 0, 0), (0, 0, p[2])):
            for k, q in enumerate((p, (p[0], -1, p[2]))):
                r = c / 2 + g / 2 + k * g
                a, b = x + n[0] * r, y + n[2] * r
                rect(a, b, g if n[0] else c, g if n[2] else c, "#fff")
                f.text(a, b, letter(st, q, n), 18, k == 0)
        if p in good:
            f.p.append(f'<path d="M{x - 13},{y + 1} l9,10 l17,-21" fill="none" stroke="#000" stroke-width="6"/>')
        elif not seq and not swap:
            f.text(x, y, letter(st, p, (0, 1, 0)), 22)
    f.poly([(-c, -c), (c, -c), (c, c), (-c, c)], "none", "#000", 4)
    if swap:                                                # one arrow with two heads: two halves from the middle
        for k in (-1, 1):
            (x0, y0), (x1, y1) = [(q[0] * c / 2, q[2] * c / 2) for q in F.CORNERS if q[1] == 1 and q not in good]
            mx, my, far = (x0 + x1) / 2, (y0 + y1) / 2, 1.1 if x0 != x1 and y0 != y1 else 1.44
            f.arrow((mx, my), (mx + k * far * (x1 - x0) / 2, my + k * far * (y1 - y0) / 2), 0)
    if seq:
        end = M.run(seq)
        for b in [pos(k) for k in M.TOP]:
            a = end[b][0]
            if a != b:
                (x0, y0), (x1, y1) = ((q[0] * c * .5, q[2] * c * .5) for q in (a, b))
                long = a[0] != b[0] and a[2] != b[2]
                k = 0 if long else .16 * c              # the short ones a little outwards
                ox, oy = (0, k * a[2]) if a[2] == b[2] else (k * a[0], 0)
                t = math.atan2(y1 - y0, x1 - x0)
                i, o = -7 * math.cos(t), -7 * math.sin(t)
                side = (x1 - x0) * (-28 - (y0 + y1) / 2) - (y1 - y0) * (-28 - (x0 + x1) / 2)      # the long one bows away from the corner that stays
                f.arrow((x0 + ox + i, y0 + oy + o), (x1 + ox - i, y1 + oy - o), (.16 if side < 0 else -.16) if long else 0)
    f.text(0, c + 2 * g + 14, "front", 15, False)
    f.see((0, c + 2 * g + 21))
    f.save(name, label)


def pictures():
    os.makedirs(OUT, exist_ok=True)
    up = F.WHITE_UP
    first, place, below = pos("UFL"), pos("UFR"), pos("DFR")
    before = lambda q: M.run(M.inverse(q), up)
    into = ((1, -.15, 1), (1, .45, 1), 0)
    for name, st in (("corner-front", before(M.WHITE_FRONT)), ("corner-right", before(M.WHITE_RIGHT))):
        assert F.where(st, F.NEXT) == below
        cube(name, "The next corner below its place; an arrow to its place beside the done corner", st, {first, below}, {below}, to=place, arrow=into)
    st = next(s for s in (before(f"{M.WHITE_DOWN} {q}") for q in (M.WHITE_FRONT, M.WHITE_RIGHT)) if F.mark(s, F.where(s, F.NEXT), "white")[1] == (0, -1, 0))
    cube("corner-down", "The next corner below its place, white facing down", st, {first, below}, {below}, shadows=("bottom",))
    st = M.run(M.TWIST, up)
    down = F.where(M.run(M.TAKE_DOWN, st), F.NEXT)
    assert down == pos("DFL")
    cube("corner-stuck", "The next corner on top, but wrong; an arrow to the bottom front left", st, {first, place}, {place}, to=down,
         arrow=((.03, .3, 1), (-.45, -.45, 1), 0))
    turned = lambda s: F.mark(s, place, "yellow")[1] == (0, 0, 1)
    column = {place, below}
    cube("in-place", "In its place, but turned: yellow, red, blue above white, red, blue", F.pick(lambda s: turned(s) and "UFR" in F.right(s)), column, {place}, shadows=("bottom",))
    cube("not-in-place", "Not in its place: yellow, red, green above white, red, blue",
         F.pick(lambda s: turned(s) and M.colours(s, place) == {"yellow", "red", "green"}), column, {place}, shadows=("bottom",))
    once, twice = M.CYCLE, f"{M.CYCLE} {M.CYCLE}"
    for name, seq in (("cycle-once", once), ("cycle-twice", twice)):
        st = M.run(M.inverse(seq), F.PLACES_GOAL)
        assert F.right(st) == {"UFR"} and len(F.right(M.run(seq, st))) == 4
        top(name, "From above: the front right corner is in its place; arrows show where the other three go", st, [place], seq)
    for name, seq, start, words in (("beside", M.SWAP_LEFT, F.PLACES_GOAL, "the two at the right are in their places; the two at the left"),
                                    ("across", M.SWAP_ACROSS, F.PLACES_GOAL, "two across from each other are in their places; the other two"),
                                    ("swap", M.SWAP_FRONT, M.SOLVED, "the two at the back are in their places; the two in front")):
        st = M.run(M.inverse(seq), start)
        good = [pos(k) for k in M.TOP if k in F.right(st)]
        assert len(good) == 2 and len(F.right(M.run(seq, st))) == 4
        top(name, f"From above: {words} change places", st, good, swap=True)
    for name, n, seq in (("twist-right", (1, 0, 0), M.TWIST), ("twist-front", (0, 0, 1), f"{M.TWIST} {M.TWIST}")):
        st = M.run(M.inverse(seq))
        assert F.mark(st, place, "yellow")[1] == n
        cube(name, "The top front right corner, yellow " + ("on the right" if n[0] else "in front"), st, {place}, {place})


STYLE = """<style>
  .bw { --u: 1px; }
  .bw h1 small { font-size: .6em; font-weight: 600; }
  .bw section { border-top: 2px solid currentColor; margin-top: 12px; padding-top: 5px; line-height: 1.45; }
  .bw h2 { display: inline; margin: 0 5px 0 0; padding: 0; border: 0; font-size: 1.05rem; }
  .bw .say { display: inline; font-size: .92rem; }
  .bw .row { display: flex; flex-wrap: wrap; justify-content: space-around; align-items: flex-start; gap: 12px 16px; margin-top: 8px; }
  .bw figure { margin: 0; text-align: center; }
  .bw figure p { margin: 0; font-size: .88rem; line-height: 1.3; }
  .bw code { background: none; padding: 0; white-space: nowrap; color: inherit; }
  .bw figure .mv code { font-weight: 700; font-size: .95rem; }
  .bw img { display: block; width: calc(var(--w) * var(--u)); max-width: 100%; height: auto; margin: 4px auto 0; background: #fff; }
  .bw .key { display: inline-block; box-sizing: border-box; width: .8em; height: .8em; border: 2px solid currentColor; vertical-align: -.05em; }
  @media (min-width: 700px), print { .bw .duo { display: grid; grid-template-columns: 1.2fr 1fr; gap: 0 5mm; } }
  @media (max-width: 500px) { .bw .row { display: grid; grid-template-columns: 1fr 1fr; } .bw { --u: .85px; } }
  @media (max-width: 350px) { .bw figure .mv code { white-space: normal; } }
  @media print {
    .bw { color: #000; --u: .185mm; }
    .bw .duo { --u: .15mm; }
    .bw .row { display: flex; } .bw .row.six { --u: .126mm; gap: .5mm; flex-wrap: nowrap; justify-content: space-between; }
    .bw .row.six figure p { font-size: 7.6pt; } .bw .row.six .mv code { font-size: 8.4pt; }
    body.cheat .bw h1 { font-size: 12.5pt; margin: 0 0 1mm; }
    .bw > p, .bw .say { font-size: 8.8pt; line-height: 1.28; } .bw > p { margin: 0 0 1mm; }
    .bw section { margin-top: 1.8mm; padding-top: .6mm; border-top-width: 1pt; }
    .bw h2 { font-size: 10pt; }
    .bw .row { gap: 1mm 2mm; margin-top: 1.2mm; }
    .bw section, .bw .row, .bw figure { break-inside: avoid; }
    .bw figure p { font-size: 8pt; line-height: 1.2; }
    .bw figure .mv code { font-size: 9pt; }
    .bw img { margin-top: .6mm; }
  }
</style>"""


def fig(name, title, moves, alt):
    mv = f'<p class="mv"><code>{moves}</code></p>' if moves else ""
    return (f'<figure><p>{title}</p>{mv}<img src="img/bw/{name}.svg?v={V}" style="--w:{widths[name]:.0f}" alt="{alt}"></figure>')


def page():
    c = M.CYCLE
    two = " ".join(c.split()[:4]) + "<br>" + " ".join(c.split()[4:])
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>2x2 Beginner's Method Cheat Sheet (black and white)</title>
<meta name="description" content="The whole 2x2 beginner's solve on one page, for a black-and-white printer (letters for colours): every case of the three steps with its picture and moves.">
<link rel="canonical" href="https://boaznahum.github.io/cubes-solutions/guides/2x2/cheat-sheet-bw.html">
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/style.css">
<!-- Made by tools/2x2/bw_sheet.py: change that, not this page. -->
{STYLE}
</head>
<body class="cheat phone-fit">
<main class="bw">
  <div class="crumb"><a href="./">← 2x2 beginner's method guide</a><button type="button" class="print-btn" onclick="window.print()">Print</button><a class="print-btn" href="cheat-sheet.html">In colour</a></div>
  <h1>2x2 beginner's method <small>Letters are colours. Grey doesn't matter. <span class="key"></span> it goes here.</small></h1>
  <p><code>U D R L F B</code>: that face a quarter turn clockwise, looking straight at it. <code>'</code>: the other way. <code>2</code>: half a turn. <code>y</code>: the whole cube like <code>U</code> (right face to the front). <code>x2</code>: turn the cube over.</p>
  <section>
    <h2>1. The first layer, the white one</h2><p class="say">White on top. Any white corner at the top front left is the first. <strong>Next: the other corner with white and its front colour</strong> (here blue). It goes beside it. <code>D</code> until it is below its place. On top, wrong: <code>y</code> until it is at the top front right, take it down, turn the cube back. After each corner <code>y</code>.</p>
    <div class="row">{fig("corner-front", "White in front", M.WHITE_FRONT, "White in front. " + M.WHITE_FRONT)}
{fig("corner-right", "White on the right", M.WHITE_RIGHT, "White on the right. " + M.WHITE_RIGHT)}
{fig("corner-down", "White down: turn it first", M.WHITE_DOWN, "White down: turn it first. " + M.WHITE_DOWN)}
{fig("corner-stuck", "On top, wrong: take it down", M.TAKE_DOWN, "On top, wrong: take it down. " + M.TAKE_DOWN)}</div>
  </section>
  <section>
    <h2>2. Yellow corners to their places</h2><p class="say"><code>x2</code>: yellow on top. <strong>In its place: without Y and W, the same two letters as the corner below it.</strong> Count them. None: turn <code>U</code>, count again. One: <code>y</code> until it is at the top front right. Two side by side (parity): hold them at the right. Two across (parity): hold it any way, and at the end <code>U</code> until it fits. All four: step 3.</p>
    <div class="row six">{fig("in-place", "In its place:<br>R B, R B", "", "In its place, although turned: red and blue on both corners")}
{fig("not-in-place", "Not in its place:<br>R G, R B", "", "Not in its place: red and green above red and blue")}
{fig("cycle-once", "One, this way<br>round: once", two, "One corner in its place, the others go anticlockwise. " + c)}
{fig("cycle-twice", "The other way<br>round: twice", f"({two}) ×2", "The others go clockwise: the same sequence twice")}
{fig("beside", "Two side by side,<br>at the right", f"{two} U2<br>{two} U'", "Two in their places at the right, the two at the left are swapped. " + M.SWAP_LEFT)}
{fig("across", "Two across,<br>from any side", f"{two} U'<br>{two}", "Two in their places, across from each other; the other two are swapped. " + M.SWAP_ACROSS)}</div>
  </section>
  <div class="duo">
  <section>
    <h2>3. Orient the yellow corners</h2><p class="say">Don't turn the whole cube. <code>U'</code> until a corner with yellow not on top is at the top front right. After it <code>U'</code> to the next one. The first layer looks broken until the last corner. At the end <code>U</code> until the sides match.</p>
    <div class="row">{fig("twist-right", "Yellow on the right: once", "(R' D' R D) ×2", "Yellow on the right. (R' D' R D) x2")}
{fig("twist-front", "Yellow in front: twice", "(R' D' R D) ×2, twice", "Yellow in front. (R' D' R D) x2, twice")}</div>
  </section>
  <section>
    <h2>Advanced: swap two corners</h2><p class="say">If you like, in place of the sequences in step 2: <code>U</code> until two side by side are in their places, and hold them at the back. Never two side by side or all four: once, then <code>U</code> again.</p>
    <div class="row" style="display:flex">{fig("swap", "The two in front change places", M.SWAP_FRONT, "Two in their places at the back, the two in front change places. " + M.SWAP_FRONT)}</div>
  </section>
  </div>
</main>
<script src="../assets/zoom.js" defer></script>
</body>
</html>
"""
    with open(os.path.join(ROOT, "cheat-sheet-bw.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote cheat-sheet-bw.html")


if __name__ == "__main__":
    pictures()
    page()
