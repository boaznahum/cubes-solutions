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
.pc{fill:#161614}.discA{fill:#1f9e63}.discB{fill:#d23f7a}.topc{fill:#4f8fe6}.botc{fill:#f2a33a}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media (prefers-color-scheme: dark){
.ink{fill:#f2f1ec}.quiet{fill:#c9c7be}.edge{stroke:#c9c7be}.tint{fill:#45443f}.cut{stroke:#f2f1ec}
.arrow{stroke:#f2f1ec}.head{fill:#f2f1ec}}
</style>"""

ANG = {"RB": 30, "R": 90, "RF": 150, "LF": 210, "L": 270, "LB": 330}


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
        self.text(24, y, "RB right-back · R right · RF right-front · LF left-front · "
                         "L left · LB left-back", size=11.5, cls="quiet")

    def save(self, fname):
        head = ('<marker id="h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="4.5" '
                'markerHeight="4.5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="head"/></marker>')
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
               f'role="img">{STYLE}<defs>{head}</defs>' + "".join(self.parts) + "</svg>\n")
        with open(os.path.join(OUT, fname), "w") as f:
            f.write(svg)
        print("wrote", os.path.join("img", fname))


def notation():
    f = Fig(760, 410, "Six positions per layer; the slice turns the right half")
    cx, cy, R = 190, 200, 100
    f.layer(cx, cy, R, ext=12)
    names = {"RB": "right-back", "R": "right", "RF": "right-front",
             "LF": "left-front", "L": "left", "LB": "left-back"}
    for n, a in ANG.items():
        x, y = pt(cx, cy, R + 16, a)
        f.text(x, y + 4, names[n], anchor="start" if a < 180 else "end")
    f.text(cx, cy - R - 26, "back", size=11.5, cls="quiet", anchor="middle")
    f.text(cx + 8, cy - R - 4, "slice", size=11.5, cls="quiet")
    f.text(cx, cy + R + 34, "front (facing you)", size=11.5, cls="quiet", anchor="middle")
    f.text(cx, cy + R + 60, "Top layer seen from above; shaded = right half", size=11.5,
           cls="quiet", anchor="middle")
    # side view
    f.text(440, 72, "Seen from the front", bold=True)
    f.add('<rect x="440" y="90" width="120" height="96" fill="none" class="edge" stroke-width="2"/>')
    f.add('<rect x="560" y="90" width="120" height="96" class="tint edge" stroke-width="2"/>')
    f.add('<line x1="440" y1="138" x2="680" y2="138" class="edge" stroke-width="2"/>')
    for x in (500, 620):
        f.text(x, 118, "top", anchor="middle")
        f.text(x, 166, "bottom", anchor="middle")
    f.path("M684 102C726 102 726 174 684 174")
    f.text(722, 143, "/", size=15, bold=True)
    f.text(440, 212, "/ turns the right half 180°:", size=11.5)
    f.text(440, 228, "its 3 top pieces go to the bottom", size=11.5, cls="quiet")
    f.text(440, 244, "and its 3 bottom pieces come up.", size=11.5, cls="quiet")
    # U
    f.layer(470, 330, 44, labels=False)
    f.arc(470, 330, 58, -50, 50)
    for i, s in enumerate(["U: top layer one click (60°)", "clockwise, seen from above",
                           "U' turns the other way", "D, D': the bottom layer,",
                           "clockwise seen from below"]):
        f.text(540, 312 + 16 * i, s, size=11.5, cls="ink" if i == 0 else "quiet")
    f.save("notation.svg")


def step1():
    f = Fig(760, 320, "Start with the cut clear and the disc one colour")
    cy, R = 160, 72

    def disc(cx, left, right):
        f.add(f'<path d="M{cx} {cy - 20}A20 20 0 0 0 {cx} {cy + 20}Z" class="{left} edge" stroke-width="2"/>')
        f.add(f'<path d="M{cx} {cy - 20}A20 20 0 0 1 {cx} {cy + 20}Z" class="{right} edge" stroke-width="2"/>')

    views = [(130, 0, "cut", "discB", "Ready: the cut runs between pieces", "/ can turn"),
             (380, 30, "bad", "discB", "Blocked: a layer is between clicks", "finish the turn with U or D"),
             (630, 0, "cut", "discA", "Disc split: two colours on top", "do one / before Step 2")]
    for cx, off, cut, right, a, b in views:
        f.layer(cx, cy, R, off=off, labels=False, cut=cut, ext=12)
        disc(cx, "discA", "discA" if right == "discB" else "discB")
        f.text(cx, cy + R + 44, a, size=11.5, bold=True, anchor="middle")
        f.text(cx, cy + R + 62, b, size=11.5, cls="quiet", anchor="middle")
    f.save("step1.svg")


def step2():
    f = Fig(760, 320, "/ U / trades exactly one top piece with one bottom piece")
    cy, R = 170, 80
    f.text(130, 66, "Top layer", bold=True, anchor="middle")
    f.layer(130, cy, R, hl1=("LB",), dash2=("LF",))
    f.text(380, 66, "Bottom layer, seen from above", bold=True, anchor="middle")
    f.layer(380, cy, R, hl2=("RB",), dash1=("RF",))
    f.add('<rect x="500" y="98" width="16" height="16" rx="3" class="c1 edge" stroke-width="1.5" fill-opacity="0.8"/>')
    f.text(526, 111, "Top LB goes down,")
    f.text(526, 128, "lands at bottom RF (dashed)", size=11.5, cls="quiet")
    f.add('<rect x="500" y="150" width="16" height="16" rx="3" class="c2 edge" stroke-width="1.5" fill-opacity="0.8"/>')
    f.text(526, 163, "Bottom RB comes up,")
    f.text(526, 180, "lands at top LF (dashed)", size=11.5, cls="quiet")
    f.text(500, 214, "Top RB, R and RF don't move.", size=11.5, cls="quiet")
    f.text(500, 230, "The rest shift within their layer.", size=11.5, cls="quiet")
    f.key(300, " · shaded = right half")
    f.save("step2.svg")


def step3():
    f = Fig(760, 350, "A swaps two front pairs; A U' A U cycles three top pieces")
    cy, R = 170, 80
    for cx, sub, cap in [(130, "A: top layer", "RF and LF swap"),
                         (380, "A: bottom layer", "the two pieces under them swap")]:
        f.text(cx, 66, sub, bold=True, anchor="middle")
        f.layer(cx, cy, R, hl1=("RF", "LF"), ext=6)
        f.arc(cx, cy, R + 14, 152, 208, both=True)
        f.text(cx, cy + R + 50, cap, size=11.5, cls="quiet", anchor="middle")
    cx = 630
    f.text(cx, 66, "A U' A U: top layer", bold=True, anchor="middle")
    f.layer(cx, cy, R, hl1=("RF", "LF", "L"), ext=6)
    p, c, q = pt(cx, cy, 0.44 * R, 150), pt(cx, cy, 0.12 * R, 210), pt(cx, cy, 0.44 * R, 270)
    f.path(f"M{p[0]:.1f} {p[1]:.1f}Q{c[0]:.1f} {c[1]:.1f} {q[0]:.1f} {q[1]:.1f}")
    f.arc(cx, cy, R + 14, 266, 214, cw=False)
    f.arc(cx, cy, R + 14, 206, 154, cw=False)
    f.text(cx, cy + R + 50, "RF to L, L to LF, LF to RF", size=11.5, cls="quiet", anchor="middle")
    f.key(330, " · bottom seen from above")
    f.save("step3.svg")


def step4():
    f = Fig(760, 290, "P swaps two top pieces and nothing else")
    cx, cy, R = 150, 150, 80
    f.layer(cx, cy, R, hl1=("RF", "LF"), ext=6)
    f.arc(cx, cy, R + 14, 152, 208, both=True)
    f.text(290, 96, "Top layer: RF and LF swap.", bold=True)
    f.text(290, 120, "The other 4 top pieces and the whole bottom layer", size=11.5, cls="quiet")
    f.text(290, 136, "end where they started.", size=11.5, cls="quiet")
    f.text(290, 172, "Swapped pair in the bottom layer?", bold=True)
    f.text(290, 196, "Turn the whole puzzle upside down, turn that layer", size=11.5, cls="quiet")
    f.text(290, 212, "so the pair sits at RF and LF, then do P.", size=11.5, cls="quiet")
    f.key(272)
    f.save("step4.svg")


def slice_move():
    """The / move seen from the front: before, flipping, after."""
    f = Fig(760, 330, "How to do / : hold the left half, flip the right half over")
    y0, cw, ch = 96, 92, 58          # top of the block, cell width, cell height

    def block(x, tr, br, flip=False):
        cells = [(x, y0, "topc"), (x + cw, y0, tr), (x, y0 + ch, "botc"), (x + cw, y0 + ch, br)]
        for cx, cy, cls in cells:
            dx = 14 if (flip and cx > x) else 0
            f.add(f'<rect x="{cx + dx}" y="{cy}" width="{cw}" height="{ch}" class="{cls} edge" '
                  f'stroke-width="2"/>')
        f.add(f'<line x1="{x + cw}" y1="{y0 - 14}" x2="{x + cw}" y2="{y0 + 2 * ch + 14}" '
              f'class="cut" stroke-width="3" stroke-dasharray="7 4"/>')

    # 1. before
    x = 24
    f.text(x, 70, "1. Line up the cut", bold=True)
    block(x, "topc", "botc")
    for dx, dy, s in ((0.5, 0.5, "top"), (0.5, 1.5, "bottom"), (1.5, 0.5, "top"), (1.5, 1.5, "bottom")):
        f.text(x + dx * cw, y0 + dy * ch + 5, s, anchor="middle")
    f.text(x, y0 + 2 * ch + 44, "Turn U and D until the cut", size=11.5, cls="quiet")
    f.text(x, y0 + 2 * ch + 62, "is one straight line.", size=11.5, cls="quiet")
    # 2. flip
    x = 272
    f.text(x, 70, "2. Flip the right half", bold=True)
    block(x, "topc", "botc", flip=True)
    f.path(f"M{x + 2 * cw + 20} {y0 + 6}C{x + 2 * cw + 66} {y0 + 6} {x + 2 * cw + 66} "
           f"{y0 + 2 * ch - 6} {x + 2 * cw + 20} {y0 + 2 * ch - 6}")
    f.text(x + cw / 2, y0 + ch / 2 + 5, "hold", bold=True, anchor="middle")
    f.text(x + cw / 2, y0 + 1.5 * ch + 5, "still", bold=True, anchor="middle")
    f.text(x + 14 + 1.5 * cw, y0 + ch / 2 + 5, "flip", bold=True, anchor="middle")
    f.text(x + 14 + 1.5 * cw, y0 + 1.5 * ch + 5, "over", bold=True, anchor="middle")
    f.text(x, y0 + 2 * ch + 44, "Left hand still. Right hand rolls", size=11.5, cls="quiet")
    f.text(x, y0 + 2 * ch + 62, "its half 180° until it clicks.", size=11.5, cls="quiet")
    # 3. after
    x = 528
    f.text(x, 70, "3. After /", bold=True)
    block(x, "botc", "topc")
    for dx, dy, s in ((0.5, 0.5, "top"), (0.5, 1.5, "bottom"), (1.5, 0.5, "was bottom"),
                      (1.5, 1.5, "was top")):
        f.text(x + dx * cw, y0 + dy * ch + 5, s, anchor="middle")
    f.text(x, y0 + 2 * ch + 44, "The right half's top and", size=11.5, cls="quiet")
    f.text(x, y0 + 2 * ch + 62, "bottom pieces traded places.", size=11.5, cls="quiet")
    f.text(24, 316, "Seen from the front. Blue = top-colour pieces, orange = bottom-colour pieces.",
           size=11.5, cls="quiet")
    f.save("slice.svg")


def walkthrough():
    """/ U / frame by frame, drawn from the model so it can't disagree with it."""
    import model
    f = Fig(760, 440, "/ U / frame by frame: one piece goes down, one comes up")
    frames = [("Start", ""), ("After /", "/"), ("After / U", "/ U"), ("After / U /", "/ U /")]
    R, xs = 52, (135, 308, 481, 654)
    names = list(ANG)
    for (name, seq), cx in zip(frames, xs):
        s = model.run(seq) if seq else model.START
        f.text(cx, 70, name, bold=True, anchor="middle")
        for cy, base, label in ((165, 0, "top"), (320, 6, "bottom")):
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
    f.text(24, 410, "Top layer above, bottom layer below, both seen from above. "
                    "Blue = top colour, orange = bottom colour.", size=11.5, cls="quiet")
    f.text(24, 428, "Piece a starts at top LB and ends on the bottom. "
                    "Piece b starts at bottom RB and ends on top.", size=11.5, cls="quiet")
    f.save("walkthrough.svg")


# ---------------------------------------------------------------- model-drawn pictures

def draw_state(f, cx, cy, R, s, base, label=None, marks=(), names=False):
    """One layer of model state s. base 0 = top, 6 = bottom (seen from above)."""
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
    f.text(24, y_top + 4, "top", size=11.5, bold=True, cls="quiet")
    f.text(24, y_bot + 4, "bottom", size=11.5, bold=True, cls="quiet")


def number(piece):
    return str(piece % 6 + 1)


def check():
    import model
    s = model.START
    f = Fig(760, 350, "Before you start, count two things")
    cx, cy, R = 150, 175, 70
    f.text(24, 66, "1. Clicks in one full turn of U", bold=True)
    draw_state(f, cx, cy, R, s, 0)
    for k, a in enumerate(range(30, 390, 60)):
        x, y = pt(cx, cy, R + 20, a)
        f.text(x, y + 5, str(k + 1), size=15, bold=True, anchor="middle")
    f.arc(cx, cy, R + 40, 10, 110)
    f.text(24, 306, "6 clicks: 60° steps. This guide is for that.", size=11.5)
    f.text(24, 324, "12 clicks: 30° steps and two piece sizes (see Step 1).", size=11.5, cls="quiet")
    f.text(420, 66, "2. Pieces in each layer", bold=True)
    for x, base, name in ((500, 0, "top: 6 pieces"), (670, 6, "bottom: 6 pieces")):
        draw_state(f, x, cy, R, s, base, label=number)
        f.text(x, cy + R + 32, name, size=11.5, anchor="middle")
    f.text(420, 306, "Bottom pieces should be the same 60° shape", size=11.5)
    f.text(420, 324, "as the top ones. Bottom seen from above.", size=11.5, cls="quiet")
    f.save("check.svg")


def step2_use():
    import model
    sol = model.EX_STEP2                       # "U2 D' / U /"
    s0 = model.run(model.invert(sol))
    a, b = s0[3], s0[11]                       # wrong piece on top (LF), wrong piece below (LB)
    lab = {a: "a", b: "b"}
    frames = [("Start", s0, None, ["a: wrong on top", "b: wrong below"]),
              ("After U2", model.run("U2", s0), "U2", ["a is at top LB"]),
              ("After D'", model.run("U2 D'", s0), "D'", ["b is at bottom RB"]),
              ("After / U /", model.run(sol, s0), "/ U /", ["both layers", "one colour"])]
    f = Fig(760, 470, "Using / U /: set up with U and D first")
    frames_two_layers(f, frames, (140, 320, 500, 680), 52, label=lab.get, marks=(a, b))
    f.text(24, 444, "Both layers seen from above. Blue = top colour, orange = bottom colour.",
           size=11.5, cls="quiet")
    f.save("step2-use.svg")


def step3_example():
    import model
    sol = model.EX_STEP3                       # U' (A U' A U) U
    s0 = model.run(model.invert(sol))
    A = model.A
    cyc = (3, 4, 5)
    states = [("Start", s0, None, ["LF, L, LB are", "out of order"]),
              ("After U'", model.run("U'", s0), "U'", ["now at RF,", "LF and L"]),
              ("After A U' A U", model.run(f"U' {A} U' {A} U", s0), "A U' A U", ["cycled into", "order"]),
              ("After U", model.run(sol, s0), "U", ["setup undone:", "solved"])]
    f = Fig(760, 330, "A 3-cycle with a setup move (top layer)")
    cy, R, xs = 165, 56, (115, 305, 495, 685)
    for i, ((title, s, move, cap), cx) in enumerate(zip(states, xs)):
        f.text(cx, 70, title, bold=True, anchor="middle")
        draw_state(f, cx, cy, R, s, 0, label=number, marks=cyc, names=(i == 0))
        for j, line in enumerate(cap):
            f.text(cx, cy + R + 44 + 17 * j, line, size=11.5, cls="ink" if j == 0 else "quiet",
                   anchor="middle")
        if move:
            step_arrow(f, xs[i - 1] + R + (24 if i == 1 else 6), cx - R - 6, cy, move)
    f.text(24, 304, "Numbers show where each piece belongs: 1 at RB, 2 at R, and so on clockwise.",
           size=11.5, cls="quiet")
    f.text(24, 321, "The bottom layer doesn't move.", size=11.5, cls="quiet")
    f.save("step3-example.svg")


def step3_align():
    import model
    s0 = model.run(model.invert(model.EX_ALIGN))
    frames = [("Before", s0, None, ["each layer in order,", "bottom turned 2 clicks"]),
              ("After D2", model.run(model.EX_ALIGN, s0), "D2", ["each bottom piece", "under its partner"])]
    f = Fig(560, 490, "Line up the layers: turn D until the sides match")
    frames_two_layers(f, frames, (170, 420), 60, label=number)
    f.text(24, 470, "Same number = same side colour. Both layers seen from above.",
           size=11.5, cls="quiet")
    f.save("step3-align.svg")


def step4_both():
    import model
    s0 = model.run(model.A)
    frames = [("Before", s0, None, ["top RF, LF swapped", "and the pair under them"]),
              ("After A", model.run(model.A, s0), "A", ["both layers fixed"])]
    f = Fig(560, 490, "Both layers have a swapped pair: do A once")
    frames_two_layers(f, frames, (170, 420), 60, label=number, marks=(2, 3, 8, 9))
    f.text(24, 470, "Same number = same side colour. Both layers seen from above.",
           size=11.5, cls="quiet")
    f.save("step4-both.svg")


def step4_flip():
    import model
    P = model.P
    s0 = model.run(model.invert(model.EX_PARITY))   # bottom L and LB swapped
    def where(s):                                   # positions of the swapped pair, from the model
        at = sorted(i for i in range(12) if s[i] in (10, 11))
        layer = "top" if at[0] < 6 else "bottom"
        return layer, " and ".join(model.POS[i % 6] for i in at)
    s1, s2 = model.run("flip", s0), model.run("flip U'", s0)
    assert where(s2) == ("top", "RF and LF")
    frames = [("Start", s0, None, ["pair swapped at", "bottom %s" % where(s0)[1]]),
              ("Flip", s1, "flip", ["pair now on", "%s at %s" % where(s1)]),
              ("U'", s2, "U'", ["pair at", where(s2)[1]]),
              ("P", model.run(f"flip U' {P}", s0), "P", ["pair fixed"]),
              ("U, flip", model.run(model.EX_PARITY, s0), "U flip", ["solved"])]
    f = Fig(790, 470, "Swapped pair only on the bottom: turn the puzzle over")
    frames_two_layers(f, frames, (125, 277, 429, 581, 733), 44, label=number, marks=(10, 11),
                      y_top=160, y_bot=300)
    f.text(24, 426, "Flip = turn the whole puzzle over, front to back, so the slice stays on the right.",
           size=11.5, cls="quiet")
    f.text(24, 444, "After the flip the orange pieces are on top. Both layers seen from above.",
           size=11.5, cls="quiet")
    f.save("step4-flip.svg")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    check(); notation(); slice_move(); step1(); step2(); walkthrough(); step2_use()
    step3(); step3_example(); step3_align(); step4(); step4_both(); step4_flip()
