"""Draw the pictures for the Star Square-1 page into img/*.svg.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.
"""
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ink{fill:#161614}.quiet{fill:#3f3e3a}.edge{stroke:#3a3935}.tint{fill:#dcdad2}.cut{stroke:#161614}
.c1{fill:#3d7fe0}.c2{fill:#ef6a3c}.s1{stroke:#1d5fd0}.s2{stroke:#d9481c}
.arrow{stroke:#161614;fill:none}.head{fill:#161614}.bad{stroke:#d32020}
.pc{fill:#161614}.discA{fill:#1f9e63}.discB{fill:#d23f7a}.topc{fill:#4f8fe6}.botc{fill:#f2a33a}.hand{fill:#c99a6e;fill-opacity:.6}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media (prefers-color-scheme: dark){
.ink{fill:#f2f1ec}.quiet{fill:#c9c7be}.edge{stroke:#c9c7be}.tint{fill:#45443f}.cut{stroke:#f2f1ec}
.arrow{stroke:#f2f1ec}.head{fill:#f2f1ec}}
</style>"""

ANG = {"RU": 30, "R": 90, "RD": 150, "LD": 210, "L": 270, "LU": 330}


def pt(cx, cy, r, d):
    a = math.radians(d)
    return cx + r * math.sin(a), cy - r * math.cos(a)


class Fig:
    def __init__(self, w, h, title):
        self.w, self.h, self.parts = w, h, []
        self.text(24, 30, title, size=15, bold=True)  # -> 17

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=12.5, bold=False, cls="ink", anchor="start"):
        size = {12.5: 14, 11.5: 13, 15: 17}.get(size, size)
        s = s.replace("&", "&amp;").replace("<", "&lt;")
        w = ' font-weight="600"' if bold else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}"{w} class="{cls}" '
                 f'text-anchor="{anchor}">{s}</text>')

    def wedge(self, cx, cy, R, a, cls, extra=""):
        p, q = pt(cx, cy, R, a - 30), pt(cx, cy, R, a + 30)
        sw = "" if "stroke-width" in extra else ' stroke-width="2"'
        self.add(f'<path d="M{cx} {cy}L{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}Z" '
                 f'class="{cls}"{sw} {extra}/>')

    def layer(self, cx, cy, R, hl1=(), hl2=(), dash1=(), dash2=(), off=0,
              labels=True, cut="cut", ext=8):
        for n, a in ANG.items():
            if n in hl1:
                cls = "c1 edge"
            elif n in hl2:
                cls = "c2 edge"
            elif off == 0 and a < 180:
                cls = "tint edge"
            else:
                cls = "edge"
            extra = 'fill-opacity="0.8"' if (n in hl1 or n in hl2) else ""
            if cls == "edge":
                extra = 'fill="none"'
            self.wedge(cx, cy, R, a + off, cls, extra)
        for n in dash1:
            self.wedge(cx, cy, R - 6, ANG[n], "s1", 'fill="none" stroke-width="3.5" stroke-dasharray="6 4"')
        for n in dash2:
            self.wedge(cx, cy, R - 6, ANG[n], "s2", 'fill="none" stroke-width="3.5" stroke-dasharray="6 4"')
        self.add(f'<line x1="{cx}" y1="{cy - R - ext}" x2="{cx}" y2="{cy + R + ext}" '
                 f'class="{cut}" stroke-width="3" stroke-dasharray="7 4"/>')
        if labels:
            for n, a in ANG.items():
                x, y = pt(cx, cy, 0.64 * R, a)
                self.text(x, y + 4, n, bold=True, anchor="middle")

    def arc(self, cx, cy, r, a, b, cw=True, both=False):
        p, q = pt(cx, cy, r, a), pt(cx, cy, r, b)
        st = ' marker-start="url(#h)"' if both else ""
        self.add(f'<path d="M{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 0 {1 if cw else 0} {q[0]:.1f} {q[1]:.1f}" '
                 f'class="arrow" stroke-width="2.5" marker-end="url(#h)"{st}/>')

    def path(self, d):
        self.add(f'<path d="{d}" class="arrow" stroke-width="2.5" marker-end="url(#h)"/>')

    def key(self, y, more=""):
        self.text(24, y, "RU right-up · R right · RD right-down · LD left-down · "
                         "L left · LU left-up", size=11.5, cls="quiet")

    def save(self, fname):
        head = ('<marker id="h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="4.5" '
                'markerHeight="4.5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="head"/></marker>')
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
               f'role="img">{STYLE}<defs>{head}</defs>' + "".join(self.parts) + "</svg>\n")
        with open(os.path.join(OUT, fname), "w") as f:
            f.write(svg)
        print("wrote", os.path.join("img", fname))


def star_points(cx, cy, R, r):
    """Six-pointed star: points at the piece centres (30, 90, ...), dents on the slice line."""
    pts = []
    for k in range(12):
        pts.append(pt(cx, cy, R if k % 2 else r, 30 * k))
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"


def hold():
    """How to hold the puzzle: star face towards you, slice up and down."""
    f = Fig(760, 450, "How to hold it: star face towards you, slice line up and down")
    cx, cy, R, r = 230, 235, 120, 74
    # back layer peeks out behind, up and to the right
    f.add(f'<path d="{star_points(cx + 20, cy - 16, R, r)}" class="botc edge" stroke-width="2"/>')
    f.add(f'<path d="{star_points(cx, cy, R, r)}" class="topc edge" stroke-width="2.5"/>')
    for k in range(6):                      # piece edges from the dents to the centre disc
        x, y = pt(cx, cy, r, 60 * k)
        x0, y0 = pt(cx, cy, 30, 60 * k)
        f.add(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x:.1f}" y2="{y:.1f}" class="edge" stroke-width="2"/>')
    f.add(f'<path d="M{cx} {cy - 30}A30 30 0 0 0 {cx} {cy + 30}Z" class="discA edge" stroke-width="2"/>')
    f.add(f'<path d="M{cx} {cy - 30}A30 30 0 0 1 {cx} {cy + 30}Z" class="discA edge" stroke-width="2"/>')
    f.add(f'<line x1="{cx}" y1="{cy - R - 22}" x2="{cx}" y2="{cy + R + 22}" class="cut" '
          f'stroke-width="3" stroke-dasharray="7 4"/>')
    for n, a in ANG.items():
        x, y = pt(cx, cy, 0.7 * R, a)
        f.text(x, y + 5, n, bold=True, cls="pc", anchor="middle")
    # hands
    for hx, txt1, txt2 in ((cx - R - 8, "left hand", "holds still"),
                           (cx + R + 8, "right hand", "turns /")):
        f.add(f'<rect x="{hx - 30}" y="{cy - 62}" width="60" height="124" rx="30" class="hand"/>')
        f.text(hx, cy + 92, txt1, size=11.5, bold=True, anchor="middle")
        f.text(hx, cy + 108, txt2, size=11.5, cls="quiet", anchor="middle")
    f.text(cx, cy - R - 32, "up", size=11.5, cls="quiet", anchor="middle")
    f.text(cx, cy + R + 40, "down", size=11.5, cls="quiet", anchor="middle")
    f.text(cx + 8, cy - R - 8, "slice", size=11.5, cls="quiet")
    f.text(cx, 430, "What you see. Blue = front layer, orange = back layer behind it.",
           size=11.5, cls="quiet", anchor="middle")
    # seen from above
    x0 = 470
    f.text(x0, 72, "The same, seen from above", bold=True)
    f.add(f'<rect x="{x0}" y="100" width="240" height="44" class="botc edge" stroke-width="2"/>')
    f.add(f'<rect x="{x0}" y="144" width="240" height="44" class="topc edge" stroke-width="2"/>')
    f.text(x0 + 120, 127, "back layer (B)", bold=True, cls="pc", anchor="middle")
    f.text(x0 + 120, 171, "front layer (F): star face", bold=True, cls="pc", anchor="middle")
    f.path(f"M{x0 + 120} 262L{x0 + 120} 204")
    f.text(x0 + 120, 284, "you", bold=True, anchor="middle")
    for i, s in enumerate(["F turns the layer facing you.",
                           "B turns the layer behind it.",
                           "/ rolls the right half over,",
                           "so its front and back pieces trade."]):
        f.text(x0, 322 + 18 * i, s, size=11.5, cls="ink" if i % 2 == 0 else "quiet")
    f.save("hold.svg")


def notation():
    f = Fig(760, 410, "Six positions per layer; the slice turns the right half")
    cx, cy, R = 190, 200, 100
    f.layer(cx, cy, R, ext=12)
    names = {"RU": "right-up", "R": "right", "RD": "right-down",
             "LD": "left-down", "L": "left", "LU": "left-up"}
    for n, a in ANG.items():
        x, y = pt(cx, cy, R + 16, a)
        f.text(x, y + 4, names[n], anchor="start" if a < 180 else "end")
    f.text(cx, cy - R - 26, "up", size=11.5, cls="quiet", anchor="middle")
    f.text(cx + 8, cy - R - 4, "slice", size=11.5, cls="quiet")
    f.text(cx, cy + R + 34, "down", size=11.5, cls="quiet", anchor="middle")
    f.text(cx, cy + R + 60, "Front layer as you see it; shaded = right half", size=11.5,
           cls="quiet", anchor="middle")
    # seen from above
    f.text(440, 72, "Seen from above", bold=True)
    f.add('<rect x="440" y="90" width="120" height="96" fill="none" class="edge" stroke-width="2"/>')
    f.add('<rect x="560" y="90" width="120" height="96" class="tint edge" stroke-width="2"/>')
    f.add('<line x1="440" y1="138" x2="680" y2="138" class="edge" stroke-width="2"/>')
    for x in (500, 620):
        f.text(x, 118, "back", anchor="middle")
        f.text(x, 166, "front", anchor="middle")
    f.path("M684 102C726 102 726 174 684 174")
    f.text(722, 143, "/", size=15, bold=True)
    f.text(440, 212, "/ turns the right half 180°:", size=11.5)
    f.text(440, 228, "its 3 front pieces go to the back", size=11.5, cls="quiet")
    f.text(440, 244, "and its 3 back pieces come to the front.", size=11.5, cls="quiet")
    # F
    f.layer(470, 330, 44, labels=False)
    f.arc(470, 330, 58, -50, 50)
    for i, s in enumerate(["F: front layer one click (60°)", "clockwise, as you see it",
                           "F' turns the other way", "B, B': the back layer,",
                           "clockwise seen from behind", "(it looks anticlockwise to you)"]):
        f.text(540, 312 + 16 * i, s, size=11.5, cls="ink" if i == 0 else "quiet")
    f.save("notation.svg")


def step1():
    f = Fig(760, 320, "Start with the cut clear and the disc one colour")
    cy, R = 160, 72

    def disc(cx, left, right):
        f.add(f'<path d="M{cx} {cy - 20}A20 20 0 0 0 {cx} {cy + 20}Z" class="{left} edge" stroke-width="2"/>')
        f.add(f'<path d="M{cx} {cy - 20}A20 20 0 0 1 {cx} {cy + 20}Z" class="{right} edge" stroke-width="2"/>')

    views = [(130, 0, "cut", "discB", "Ready: the cut runs between pieces", "/ can turn"),
             (380, 30, "bad", "discB", "Blocked: a layer is between clicks", "finish the turn with F or B"),
             (630, 0, "cut", "discA", "Disc split: two colours in front", "do one / before Step 2")]
    for cx, off, cut, right, a, b in views:
        f.layer(cx, cy, R, off=off, labels=False, cut=cut, ext=12)
        disc(cx, "discA", "discA" if right == "discB" else "discB")
        f.text(cx, cy + R + 44, a, size=11.5, bold=True, anchor="middle")
        f.text(cx, cy + R + 62, b, size=11.5, cls="quiet", anchor="middle")
    f.save("step1.svg")


def step2():
    f = Fig(760, 320, "/ F / trades exactly one front piece with one back piece")
    cy, R = 170, 80
    f.text(130, 66, "Front layer", bold=True, anchor="middle")
    f.layer(130, cy, R, hl1=("LU",), dash2=("LD",))
    f.text(380, 66, "Back layer, seen from the front", bold=True, anchor="middle")
    f.layer(380, cy, R, hl2=("RU",), dash1=("RD",))
    f.add('<rect x="500" y="98" width="16" height="16" rx="3" class="c1 edge" stroke-width="1.5" fill-opacity="0.8"/>')
    f.text(526, 111, "Front LU goes back,")
    f.text(526, 128, "lands at back RD (dashed)", size=11.5, cls="quiet")
    f.add('<rect x="500" y="150" width="16" height="16" rx="3" class="c2 edge" stroke-width="1.5" fill-opacity="0.8"/>')
    f.text(526, 163, "Back RU comes forward,")
    f.text(526, 180, "lands at front LD (dashed)", size=11.5, cls="quiet")
    f.text(500, 214, "Front RU, R and RD don't move.", size=11.5, cls="quiet")
    f.text(500, 230, "The rest shift within their layer.", size=11.5, cls="quiet")
    f.key(300, " · shaded = right half")
    f.save("step2.svg")


def step3():
    f = Fig(760, 350, "A swaps two lower pairs; A F' A F cycles three front pieces")
    cy, R = 170, 80
    for cx, sub, cap in [(130, "A: front layer", "RD and LD swap"),
                         (380, "A: back layer", "the two pieces behind them swap")]:
        f.text(cx, 66, sub, bold=True, anchor="middle")
        f.layer(cx, cy, R, hl1=("RD", "LD"), ext=6)
        f.arc(cx, cy, R + 14, 152, 208, both=True)
        f.text(cx, cy + R + 50, cap, size=11.5, cls="quiet", anchor="middle")
    cx = 630
    f.text(cx, 66, "A F' A F: front layer", bold=True, anchor="middle")
    f.layer(cx, cy, R, hl1=("RD", "LD", "L"), ext=6)
    p, c, q = pt(cx, cy, 0.44 * R, 150), pt(cx, cy, 0.12 * R, 210), pt(cx, cy, 0.44 * R, 270)
    f.path(f"M{p[0]:.1f} {p[1]:.1f}Q{c[0]:.1f} {c[1]:.1f} {q[0]:.1f} {q[1]:.1f}")
    f.arc(cx, cy, R + 14, 266, 214, cw=False)
    f.arc(cx, cy, R + 14, 206, 154, cw=False)
    f.text(cx, cy + R + 50, "RD to L, L to LD, LD to RD", size=11.5, cls="quiet", anchor="middle")
    f.key(330, " · back seen from the front")
    f.save("step3.svg")


def step4():
    f = Fig(760, 290, "P swaps two front pieces and nothing else")
    cx, cy, R = 150, 150, 80
    f.layer(cx, cy, R, hl1=("RD", "LD"), ext=6)
    f.arc(cx, cy, R + 14, 152, 208, both=True)
    f.text(290, 96, "Front layer: RD and LD swap.", bold=True)
    f.text(290, 120, "The other 4 front pieces and the whole back layer", size=11.5, cls="quiet")
    f.text(290, 136, "end where they started.", size=11.5, cls="quiet")
    f.text(290, 172, "Swapped pair in the back layer?", bold=True)
    f.text(290, 196, "Turn the whole puzzle over (flip), turn that layer", size=11.5, cls="quiet")
    f.text(290, 212, "so the pair sits at RD and LD, then do P.", size=11.5, cls="quiet")
    f.key(272)
    f.save("step4.svg")


def slice_move():
    """The / move seen from above: before, flipping, after. Back row on top, front row below."""
    f = Fig(760, 330, "How to do / : hold the left half, roll the right half over")
    y0, cw, ch = 96, 92, 58          # top of the block, cell width, cell height

    def block(x, br, fr, flip=False):
        cells = [(x, y0, "botc"), (x + cw, y0, br), (x, y0 + ch, "topc"), (x + cw, y0 + ch, fr)]
        for cx, cy, cls in cells:
            dx = 14 if (flip and cx > x) else 0
            f.add(f'<rect x="{cx + dx}" y="{cy}" width="{cw}" height="{ch}" class="{cls} edge" '
                  f'stroke-width="2"/>')
        f.add(f'<line x1="{x + cw}" y1="{y0 - 14}" x2="{x + cw}" y2="{y0 + 2 * ch + 14}" '
              f'class="cut" stroke-width="3" stroke-dasharray="7 4"/>')

    # 1. before
    x = 24
    f.text(x, 70, "1. Line up the cut", bold=True)
    block(x, "botc", "topc")
    for dx, dy, s in ((0.5, 0.5, "back"), (0.5, 1.5, "front"), (1.5, 0.5, "back"), (1.5, 1.5, "front")):
        f.text(x + dx * cw, y0 + dy * ch + 5, s, cls="pc", anchor="middle")
    f.text(x, y0 + 2 * ch + 44, "Turn F and B until the cut", size=11.5, cls="quiet")
    f.text(x, y0 + 2 * ch + 62, "is one straight line.", size=11.5, cls="quiet")
    # 2. flip
    x = 272
    f.text(x, 70, "2. Roll the right half over", bold=True)
    block(x, "botc", "topc", flip=True)
    f.path(f"M{x + 2 * cw + 20} {y0 + 6}C{x + 2 * cw + 66} {y0 + 6} {x + 2 * cw + 66} "
           f"{y0 + 2 * ch - 6} {x + 2 * cw + 20} {y0 + 2 * ch - 6}")
    f.text(x + cw / 2, y0 + ch / 2 + 5, "hold", bold=True, cls="pc", anchor="middle")
    f.text(x + cw / 2, y0 + 1.5 * ch + 5, "still", bold=True, cls="pc", anchor="middle")
    f.text(x + 14 + 1.5 * cw, y0 + ch / 2 + 5, "roll", bold=True, cls="pc", anchor="middle")
    f.text(x + 14 + 1.5 * cw, y0 + 1.5 * ch + 5, "over", bold=True, cls="pc", anchor="middle")
    f.text(x, y0 + 2 * ch + 44, "Left hand still. Right hand rolls", size=11.5, cls="quiet")
    f.text(x, y0 + 2 * ch + 62, "its half 180° until it clicks.", size=11.5, cls="quiet")
    # 3. after
    x = 528
    f.text(x, 70, "3. After /", bold=True)
    block(x, "topc", "botc")
    for dx, dy, s in ((0.5, 0.5, "back"), (0.5, 1.5, "front"), (1.5, 0.5, "was front"),
                      (1.5, 1.5, "was back")):
        f.text(x + dx * cw, y0 + dy * ch + 5, s, cls="pc", anchor="middle")
    f.text(x, y0 + 2 * ch + 44, "The right half's front and", size=11.5, cls="quiet")
    f.text(x, y0 + 2 * ch + 62, "back pieces traded places.", size=11.5, cls="quiet")
    f.text(24, 316, "Seen from above: back layer at the top, front layer (nearest you) below. "
                    "Blue = front colour, orange = back colour.", size=11.5, cls="quiet")
    f.save("slice.svg")


def walkthrough():
    """/ F / frame by frame, drawn from the model so it can't disagree with it."""
    import model
    f = Fig(760, 440, "/ F / frame by frame: one piece goes back, one comes forward")
    frames = [("Start", ""), ("After /", "/"), ("After / F", "/ F"), ("After / F /", "/ F /")]
    R, xs = 52, (135, 308, 481, 654)
    names = list(ANG)
    for (name, seq), cx in zip(frames, xs):
        s = model.run(seq) if seq else model.START
        f.text(cx, 70, name, bold=True, anchor="middle")
        for cy, base, label in ((165, 0, "front"), (320, 6, "back")):
            for n, a in ANG.items():
                piece = s[base + names.index(n)]
                cls = "topc" if piece < 6 else "botc"
                mark = piece in (5, 6)
                f.wedge(cx, cy, R, a, f"{cls} edge", 'stroke-width="4"' if mark else "")
                if mark:
                    x, y = pt(cx, cy, 0.62 * R, a)
                    f.text(x, y + 5, "a" if piece == 5 else "b", size=15, bold=True, anchor="middle")
            f.add(f'<line x1="{cx}" y1="{cy - R - 8}" x2="{cx}" y2="{cy + R + 8}" class="cut" '
                  f'stroke-width="3" stroke-dasharray="7 4"/>')
            if cx == xs[0]:
                f.text(24, cy + 4, label, size=11.5, bold=True, cls="quiet")
    f.text(24, 410, "Top row: front layer. Bottom row: back layer. Both seen from the front. "
                    "Blue = front colour, orange = back colour.", size=11.5, cls="quiet")
    f.text(24, 428, "Piece a starts at front LU and ends in the back. "
                    "Piece b starts at back RU and ends in front.", size=11.5, cls="quiet")
    f.save("walkthrough.svg")


# ---------------------------------------------------------------- model-drawn pictures

def draw_state(f, cx, cy, R, s, base, label=None, marks=(), names=False):
    """One layer of model state s. base 0 = front, 6 = back (both seen from the front)."""
    order = list(ANG)
    for n, a in ANG.items():
        piece = s[base + order.index(n)]
        cls = "topc" if piece < 6 else "botc"
        thick = piece in marks
        f.wedge(cx, cy, R, a, f"{cls} edge", 'stroke-width="4.5"' if thick else "")
        t = label(piece) if label else None
        if t:
            x, y = pt(cx, cy, 0.62 * R, a)
            f.text(x, y + 5, t, size=15, bold=True, cls="pc", anchor="middle")
        if names:
            x, y = pt(cx, cy, R + 13, a)
            f.text(x, y + 4, n, size=11, cls="quiet", anchor="middle")
    f.add(f'<line x1="{cx}" y1="{cy - R - 8}" x2="{cx}" y2="{cy + R + 8}" class="cut" '
          f'stroke-width="3" stroke-dasharray="7 4"/>')


def step_arrow(f, x1, x2, y, move):
    f.text((x1 + x2) / 2, y - 10, move, size=14, bold=True, anchor="middle")
    f.path(f"M{x1 + 4:.1f} {y}L{x2 - 4:.1f} {y}")


def frames_two_layers(f, frames, xs, R, label=None, marks=(), y_top=165, y_bot=320):
    """frames: [(title, state, move into this frame or None, caption lines)]."""
    for i, ((title, s, move, cap), cx) in enumerate(zip(frames, xs)):
        f.text(cx, 70, title, bold=True, anchor="middle")
        draw_state(f, cx, y_top, R, s, 0, label, marks)
        draw_state(f, cx, y_bot, R, s, 6, label, marks)
        for j, line in enumerate(cap):
            f.text(cx, y_bot + R + 32 + 17 * j, line, size=11.5, cls="ink" if j == 0 else "quiet",
                   anchor="middle")
        if move:
            step_arrow(f, xs[i - 1] + R, cx - R, (y_top + y_bot) / 2, move)
    f.text(24, y_top + 4, "front", size=11.5, bold=True, cls="quiet")
    f.text(24, y_bot + 4, "back", size=11.5, bold=True, cls="quiet")


def number(piece):
    return str(piece % 6 + 1)


def check():
    import model
    s = model.START
    f = Fig(760, 350, "Before you start, count two things")
    cx, cy, R = 150, 175, 70
    f.text(24, 66, "1. Clicks in one full turn of F", bold=True)
    draw_state(f, cx, cy, R, s, 0)
    for k, a in enumerate(range(30, 390, 60)):
        x, y = pt(cx, cy, R + 20, a)
        f.text(x, y + 5, str(k + 1), size=15, bold=True, anchor="middle")
    f.arc(cx, cy, R + 40, 10, 110)
    f.text(24, 306, "6 clicks: 60° steps. This guide is for that.", size=11.5)
    f.text(24, 324, "12 clicks: 30° steps and two piece sizes (see Step 1).", size=11.5, cls="quiet")
    f.text(420, 66, "2. Pieces in each layer", bold=True)
    for x, base, name in ((500, 0, "front: 6 pieces"), (670, 6, "back: 6 pieces")):
        draw_state(f, x, cy, R, s, base, label=number)
        f.text(x, cy + R + 32, name, size=11.5, anchor="middle")
    f.text(420, 306, "Back pieces should be the same 60° shape", size=11.5)
    f.text(420, 324, "as the front ones. Back seen from the front.", size=11.5, cls="quiet")
    f.save("check.svg")


def step2_use():
    import model
    sol = model.EX_STEP2                       # "F2 B' / F /"
    s0 = model.run(model.invert(sol))
    a, b = s0[3], s0[11]                       # wrong piece in front (LD), wrong piece in the back (LU)
    lab = {a: "a", b: "b"}
    frames = [("Start", s0, None, ["a: wrong in front", "b: wrong in back"]),
              ("After F2", model.run("F2", s0), "F2", ["a is at front LU"]),
              ("After B'", model.run("F2 B'", s0), "B'", ["b is at back RU"]),
              ("After / F /", model.run(sol, s0), "/ F /", ["both layers", "one colour"])]
    f = Fig(760, 470, "Using / F /: set up with F and B first")
    frames_two_layers(f, frames, (140, 320, 500, 680), 52, label=lab.get, marks=(a, b))
    f.text(24, 444, "Both layers seen from the front. Blue = front colour, orange = back colour.",
           size=11.5, cls="quiet")
    f.save("step2-use.svg")


def step3_example():
    import model
    sol = model.EX_STEP3                       # F' (A F' A F) F
    s0 = model.run(model.invert(sol))
    A = model.A
    cyc = (3, 4, 5)
    states = [("Start", s0, None, ["LD, L, LU are", "out of order"]),
              ("After F'", model.run("F'", s0), "F'", ["now at RD,", "LD and L"]),
              ("After A F' A F", model.run(f"F' {A} F' {A} F", s0), "A F' A F", ["cycled into", "order"]),
              ("After F", model.run(sol, s0), "F", ["setup undone:", "solved"])]
    f = Fig(760, 330, "A 3-cycle with a setup move (front layer)")
    cy, R, xs = 165, 56, (115, 305, 495, 685)
    for i, ((title, s, move, cap), cx) in enumerate(zip(states, xs)):
        f.text(cx, 70, title, bold=True, anchor="middle")
        draw_state(f, cx, cy, R, s, 0, label=number, marks=cyc, names=(i == 0))
        for j, line in enumerate(cap):
            f.text(cx, cy + R + 44 + 17 * j, line, size=11.5, cls="ink" if j == 0 else "quiet",
                   anchor="middle")
        if move:
            step_arrow(f, xs[i - 1] + R + (24 if i == 1 else 6), cx - R - 6, cy, move)
    f.text(24, 304, "Numbers show where each piece belongs: 1 at RU, 2 at R, and so on clockwise.",
           size=11.5, cls="quiet")
    f.text(24, 321, "The back layer doesn't move.", size=11.5, cls="quiet")
    f.save("step3-example.svg")


def step3_align():
    import model
    s0 = model.run(model.invert(model.EX_ALIGN))
    frames = [("Before", s0, None, ["each layer in order,", "back turned 2 clicks"]),
              ("After B2", model.run(model.EX_ALIGN, s0), "B2", ["each back piece", "behind its partner"])]
    f = Fig(560, 490, "Line up the layers: turn B until the sides match")
    frames_two_layers(f, frames, (170, 420), 60, label=number)
    f.text(24, 470, "Same number = same side colour. Both layers seen from the front.",
           size=11.5, cls="quiet")
    f.save("step3-align.svg")


def step4_both():
    import model
    s0 = model.run(model.A)
    frames = [("Before", s0, None, ["front RD, LD swapped", "and the pair behind them"]),
              ("After A", model.run(model.A, s0), "A", ["both layers fixed"])]
    f = Fig(560, 490, "Both layers have a swapped pair: do A once")
    frames_two_layers(f, frames, (170, 420), 60, label=number, marks=(2, 3, 8, 9))
    f.text(24, 470, "Same number = same side colour. Both layers seen from the front.",
           size=11.5, cls="quiet")
    f.save("step4-both.svg")


def step4_flip():
    import model
    P = model.P
    s0 = model.run(model.invert(model.EX_PARITY))   # back L and LU swapped
    def where(s):                                   # positions of the swapped pair, from the model
        at = sorted(i for i in range(12) if s[i] in (10, 11))
        layer = "front" if at[0] < 6 else "back"
        return layer, " and ".join(model.POS[i % 6] for i in at)
    s1, s2 = model.run("flip", s0), model.run("flip F'", s0)
    assert where(s2) == ("front", "RD and LD")
    frames = [("Start", s0, None, ["pair swapped at", "back %s" % where(s0)[1]]),
              ("Flip", s1, "flip", ["pair now on", "%s at %s" % where(s1)]),
              ("F'", s2, "F'", ["pair at", where(s2)[1]]),
              ("P", model.run(f"flip F' {P}", s0), "P", ["pair fixed"]),
              ("F, flip", model.run(model.EX_PARITY, s0), "F flip", ["solved"])]
    f = Fig(790, 470, "Swapped pair only in the back: turn the puzzle over")
    frames_two_layers(f, frames, (125, 277, 429, 581, 733), 44, label=number, marks=(10, 11),
                      y_top=160, y_bot=300)
    f.text(24, 426, "Flip = roll the whole puzzle over, top edge towards you, so the slice stays on the right.",
           size=11.5, cls="quiet")
    f.text(24, 444, "After the flip the orange pieces face you. Both layers seen from the front.",
           size=11.5, cls="quiet")
    f.save("step4-flip.svg")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    check(); hold(); notation(); slice_move(); step1(); step2(); walkthrough(); step2_use()
    step3(); step3_example(); step3_align(); step4(); step4_both(); step4_flip()
