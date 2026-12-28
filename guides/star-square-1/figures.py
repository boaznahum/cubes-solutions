"""Draw the pictures for the Star Square-1 page into img/*.svg.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.
"""
import math
import os
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ink{fill:#161614}.quiet{fill:#3f3e3a}.edge{stroke:#3a3935}.tint{fill:#dcdad2}.cut{stroke:#161614}
.c1{fill:#3d7fe0}.c2{fill:#ef6a3c}.s1{stroke:#1d5fd0}.s2{stroke:#d9481c}
.arrow{stroke:#161614;fill:none}.head{fill:#161614}.bad{stroke:#d32020}
.pc{fill:#161614}.discA{fill:#1f9e63}.discB{fill:#d23f7a}.topc{fill:#4f8fe6}.botc{fill:#41b36b}.hand{fill:#c99a6e;fill-opacity:.6}.halo{stroke:#ffffff;stroke-opacity:.85}.pair{stroke:#f08a24}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){
.ink{fill:#f2f1ec}.quiet{fill:#c9c7be}.edge{stroke:#c9c7be}.tint{fill:#45443f}.cut{stroke:#f2f1ec}
.arrow{stroke:#f2f1ec}.head{fill:#f2f1ec}.halo{stroke:#1c1b19}}
</style>"""

ANG = {"RU": 30, "R": 90, "RD": 150, "LD": 210, "L": 270, "LU": 330}

# Side colours, one per piece: piece k (front) and piece k + 6 (back, right behind it when solved)
# share SIDE[k]. These are stand-ins chosen by Boaz (2026-12-12), not the real puzzle's colours;
# the page says so. Solved order, clockwise from RU: orange, red, white, yellow, grey, purple.
SIDE = ["#f28c28", "#d62f2f", "#f4f4f0", "#f2d024", "#8c8c8c", "#8e4fc9"]
SIDE_NAMES = ["orange", "red", "white", "yellow", "grey", "purple"]


def band(R):
    return max(5.0, 0.18 * R)


def side_strip(f, cx, cy, R, a, piece, moved=False, tracked=False):
    """The piece's side colour as a strip along its outer edge, like hidden faces in cube guides."""
    b = band(R)
    p1, p2 = pt(cx, cy, R + 1.5, a - 30), pt(cx, cy, R + 1.5, a + 30)
    q2, q1 = pt(cx, cy, R + 1.5 + b, a + 30), pt(cx, cy, R + 1.5 + b, a - 30)
    stroke = "#f08a24" if tracked else "#2a2926"
    w = 3 if (moved or tracked) else 1.2
    f.add(f'<path d="M{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}L{q2[0]:.1f} {q2[1]:.1f}'
          f'L{q1[0]:.1f} {q1[1]:.1f}Z" fill="{SIDE[piece % 6]}" stroke="{stroke}" stroke-width="{w}" '
          f'stroke-linejoin="round"/>')


def pt(cx, cy, r, d):
    a = math.radians(d)
    return cx + r * math.sin(a), cy - r * math.cos(a)


class Fig:
    def __init__(self, w, h, title, wrap=False):
        """wrap=True (narrow pictures for phones): break the title into lines that fit the width;
        self.top is then the extra height the title takes, to push the rest down by."""
        self.w, self.h, self.parts = w, h, []
        lines = textwrap.wrap(title, int((w - 48) / 9.6)) if wrap and title else [title]
        for k, line in enumerate(lines):
            self.text(24, 30 + 22 * k, line, size=15, bold=True)  # -> 17
        self.top = 22 * (len(lines) - 1)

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


def notes(f, y, lines, narrow, size=11.5, step=17, cls="quiet"):
    """Footnote lines at x=24 from y down. Narrow pictures wrap each line to fit the width.
    Returns the y of the next line."""
    for line in lines:
        for part in (textwrap.wrap(line, int((f.w - 48) / 7.3), break_on_hyphens=False) if narrow else [line]):
            f.text(24, y, part, size=size, cls=cls)
            y += step
    return y


def cell(i, n, cols, xs):
    """Picture i of n laid out cols to a row at the x centres xs (one row's worth, evenly spaced).
    Returns (x, row). A short last row is centred."""
    row = i // cols
    in_row = min(cols, n - row * cols)
    gap = xs[1] - xs[0] if len(xs) > 1 else 0
    return xs[i % cols] + gap * (cols - in_row) // 2, row


def group(f, dx, dy):
    """Narrow pictures: draw what follows moved by (dx, dy), up to the next end_group."""
    f.add(f'<g transform="translate({dx} {dy})">')


def end_group(f):
    f.add('</g>')


def hold(narrow=False):
    """How to hold the puzzle: star face towards you, slice up and down.
    Wide: front view and top view side by side (hold-wide.svg). Narrow, for phones: top view under it (hold.svg)."""
    title = "How to hold it: star face towards you, slice line up and down"
    f = Fig(420, 840, title, wrap=True) if narrow else Fig(760, 450, title)
    cx, cy, R, r = 230, 235, 120, 74
    if narrow:
        group(f, -20, f.top)        # front view centred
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
    cap = "What you see. Blue = front layer, green = back layer behind it."
    for k, line in enumerate(textwrap.wrap(cap, 46) if narrow else [cap]):
        f.text(cx, 430 + 17 * k, line, size=11.5, cls="quiet", anchor="middle")
    # seen from above
    x0 = 470
    if narrow:
        end_group(f)
        group(f, -380, f.top + 408)  # under the front view
    f.text(x0, 72, "The same, seen from above", bold=True)
    f.add(f'<rect x="{x0}" y="100" width="240" height="44" class="botc edge" stroke-width="2"/>')
    f.add(f'<rect x="{x0}" y="144" width="240" height="44" class="topc edge" stroke-width="2"/>')
    f.text(x0 + 120, 127, "back layer (H)", bold=True, cls="pc", anchor="middle")
    f.text(x0 + 120, 171, "front layer (F): star face", bold=True, cls="pc", anchor="middle")
    f.path(f"M{x0 + 120} 262L{x0 + 120} 204")
    f.text(x0 + 120, 284, "you", bold=True, anchor="middle")
    for i, s in enumerate(["F turns the layer facing you.",
                           "H turns the layer behind it.",
                           "/ rolls the right half over,",
                           "so its front and back pieces trade."]):
        f.text(x0, 322 + 18 * i, s, size=11.5, cls="ink" if i % 2 == 0 else "quiet")
    if narrow:
        end_group(f)
        f.h = f.top + 408 + 322 + 18 * 3 + 20
    f.save("hold.svg" if narrow else "hold-wide.svg")


def notation(narrow=False):
    """Wide: front view left, top view and F on the right (notation-wide.svg).
    Narrow, for phones: the right column under the front view (notation.svg)."""
    title = "Six positions per layer; the slice turns the right half"
    f = Fig(400, 760, title, wrap=True) if narrow else Fig(760, 410, title)
    cx, cy, R = 190, 200, 100
    if narrow:
        group(f, 10, f.top)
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
    if narrow:
        end_group(f)
        group(f, -400, f.top + 338)  # the right column, under the front view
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
                           "F' turns the other way", "H, H': the back layer,",
                           "clockwise as you see it too", "(H = B' in 3x3 notation)"]):
        f.text(540, 312 + 16 * i, s, size=11.5, cls="ink" if i == 0 else "quiet")
    if narrow:
        end_group(f)
        f.h = f.top + 338 + 312 + 16 * 5 + 20
    f.save("notation.svg" if narrow else "notation-wide.svg")


def step1(narrow=False):
    """Three front views. Wide: one row (step1-wide.svg). Narrow, for phones: 2 + 1 (step1.svg)."""
    title = "Start with the cut clear and the disc one colour"
    f = Fig(520, 560, title, wrap=True) if narrow else Fig(760, 320, title)
    cy, R = 160, 72

    def disc(cx, left, right):
        f.add(f'<path d="M{cx} {cy - 20}A20 20 0 0 0 {cx} {cy + 20}Z" class="{left} edge" stroke-width="2"/>')
        f.add(f'<path d="M{cx} {cy - 20}A20 20 0 0 1 {cx} {cy + 20}Z" class="{right} edge" stroke-width="2"/>')

    views = [(130, 0, "cut", "discB", "Ready: the cut runs between pieces", "/ can turn"),
             (380, 30, "bad", "discB", "Blocked: a layer is between clicks", "finish the turn with F or H"),
             (630, 0, "cut", "discA", "Disc split: two colours in front", "do one / before Step 2")]
    for i, (cx, off, cut, right, a, b) in enumerate(views):
        if narrow:
            cx, row = cell(i, 3, 2, (130, 390))
            cy = 160 + f.top + 240 * row
        f.layer(cx, cy, R, off=off, labels=False, cut=cut, ext=12)
        disc(cx, "discA", "discA" if right == "discB" else "discB")
        f.text(cx, cy + R + 44, a, size=11.5, bold=True, anchor="middle")
        f.text(cx, cy + R + 62, b, size=11.5, cls="quiet", anchor="middle")
    f.save("step1.svg" if narrow else "step1-wide.svg")


def step2(narrow=False):
    """/ F / as a map, from the bad state it fixes to sorted layers. Drawn from the model.
    Wide: the legend beside the map (step2-wide.svg). Narrow, for phones: under it (step2.svg)."""
    import model
    before = model.S_STEP2_MAP
    after = model.run("/ F /", before)
    letter = lambda p: "ABCDEF"[p] if p < 6 else str(p - 5)
    title = "What / F / does: the green in front and the blue in the back swap layers"
    f = Fig(430, 800, title, wrap=True) if narrow else Fig(760, 500, title)
    if narrow:
        group(f, 0, f.top)
    frames = [("Before: one wrong piece in each layer", before, None, []),
              ("After / F /", after, "/ F /", [])]
    wrong = [before[i] for i in range(12) if (before[i] < 6) != (i < 6)]
    frames_two_layers(f, frames, (140, 340), 62, label=letter, marks=tuple(wrong), y_top=170, y_bot=340)
    # legend, worked out from the model
    cross, slide, stay = [], [], []
    for p in range(12):
        i, j = before.index(p), after.index(p)
        a, b = model.name(i), model.name(j)
        if i == j:
            stay.append(a)
        elif (i < 6) != (j < 6):
            cross.append(f"{letter(p)}: {a} → {b}")
        else:
            slide.append(f"{letter(p)}: {a} → {b}")
    x, y = 460, 110
    if narrow:
        end_group(f)
        group(f, -436, f.top + 330)  # the legend, under the map
    f.text(x, y, "Swap layers (thick outline)", bold=True); y += 20
    for t in cross:
        f.text(x, y, t, size=11.5); y += 18
    y += 14
    f.text(x, y, "Move within their own layer", bold=True); y += 20
    for t in slide:
        f.text(x, y, t, size=11.5, cls="quiet"); y += 18
    y += 14
    f.text(x, y, "Don't move at all", bold=True); y += 20
    f.text(x, y, ", ".join(n for n in stay if n.startswith("front")) + ",", size=11.5, cls="quiet"); y += 18
    f.text(x, y, ", ".join(n for n in stay if n.startswith("back")), size=11.5, cls="quiet")
    if narrow:
        end_group(f)
    y = notes(f, f.top + y + 330 + 36 if narrow else 470,
              ["Letters = front pieces, numbers = back pieces. Both layers seen from the front.",
               "Blue = front colour, green = back colour."], narrow, step=18)
    if narrow:
        f.h = y
    f.save("step2.svg" if narrow else "step2-wide.svg")


def before_after(f, x1, x2, cy, R, seq, short, base, cls):
    """One layer before and after seq. Before = the state seq fixes, after = in order.
    Letters follow the pieces; coloured and thick = moves, grey = stays."""
    import model
    before = model.run(model.invert(seq))
    after = model.START
    assert model.run(seq, before) == after
    letter = (lambda p: "ABCDEF"[p]) if base == 0 else (lambda p: str(p - 5))
    order = list(ANG)
    moving = {before[base + k] for k in range(6) if before[base + k] != base + k}
    for cx, st in ((x1, before), (x2, after)):
        for k, n in enumerate(order):
            piece = st[base + k]
            assert (piece < 6) == (base == 0), "piece changed layer"
            c = f"{cls} edge" if piece in moving else "tint edge"
            f.wedge(cx, cy, R, ANG[n], c, 'stroke-width="4.5"' if piece in moving else 'stroke-width="2"')
            side_strip(f, cx, cy, R, ANG[n], piece, moved=piece in moving)
            x, y = pt(cx, cy, 0.6 * R, ANG[n])
            f.text(x, y + 5, letter(piece), size=15, bold=True,
                   cls="pc" if piece in moving else "quiet", anchor="middle")
        f.add(f'<line x1="{cx}" y1="{cy - R - 8}" x2="{cx}" y2="{cy + R + 8}" class="cut" '
              f'stroke-width="2.5" stroke-dasharray="6 4"/>')
    for k, n in enumerate(order):                       # slot names once, round the "before" layer
        x, y = pt(x1, cy, R + 16 + band(R), ANG[n])
        f.text(x, y + 4, n, size=11, cls="quiet", anchor="middle")
    step_arrow(f, x1 + R + band(R) + 28, x2 - R - band(R) - 6, cy, short)
    # where each moving piece goes, in slot names
    src = {before[base + k]: order[k] for k in range(6) if before[base + k] in moving}
    dst = {p: order[p - base] for p in moving}
    return [(src[p], dst[p]) for p in sorted(moving)]


def step3(narrow=False):
    """What A moves (step3-a.svg) and what the two 3-cycles move (step3-cycles.svg). Read from the model.
    Wide (-wide.svg): the two before/after pairs side by side. Narrow, for phones: one pair per row."""
    import model
    A = model.A
    suffix = ".svg" if narrow else "-wide.svg"
    title = "A swaps two neighbours in each layer"
    f = Fig(390, 560, title, wrap=True) if narrow else Fig(760, 318, title)
    GAP = 200                        # narrow: from one pair to the next
    R, cyA = 50, 158
    # (x before, x after, y offset) of each pair
    spots = [(95, 295, f.top), (95, 295, f.top + GAP)] if narrow else [(85, 285, 0), (455, 655, 0)]
    f.text(24, 66 + f.top, "A = / H' / F' H / F /", size=14, bold=True)
    for (x1, x2, dy), base, cls, layer in zip(spots, (0, 6), ("topc", "botc"), ("front", "back")):
        mv = before_after(f, x1, x2, cyA + dy, R, A, "A", base, cls)
        f.text((x1 + x2) / 2, cyA + dy + R + 38, f"{layer}: " + " and ".join(sorted({a for a, _ in mv})) + " swap",
               size=11.5, anchor="middle")
    y = notes(f, cyA + spots[1][2] + R + 64,
              ["A swaps the two pieces at the lower end of the slice, in both layers at once. Nothing else moves.",
               "Letters are front pieces, numbers are back pieces. Back layer seen from the front."], narrow, step=18)
    if narrow:
        f.h = y
    f.save("step3-a" + suffix)

    title = "The two 3-cycles: A, turn F, A, turn F back"
    f = Fig(390, 560, title, wrap=True) if narrow else Fig(760, 300, title)
    GAP = 216
    spots = [(95, 295, f.top), (95, 295, f.top + GAP)] if narrow else [(85, 285, 0), (455, 655, 0)]
    for_cycles = [(f"{A} F' {A} F", "A F' A F", "one step back"), (f"{A} F {A} F'", "A F A F'", "two steps back")]
    for (seq, sh, what), (x1, x2, dy) in zip(for_cycles, spots):
        mv = before_after(f, x1, x2, 140 + dy, R, seq, sh, 0, "topc")
        assert dict(mv)["LD"] == ("RD" if what == "one step back" else "R")
        f.text((x1 + x2) / 2, 140 + dy + R + 38, f"the piece at LD moves {what}", size=11.5, bold=True, anchor="middle")
        f.text((x1 + x2) / 2, 140 + dy + R + 56, ", ".join(f"{a} → {b}" for a, b in mv), size=11.5, anchor="middle")
    y = notes(f, 274 + spots[1][2], ["Coloured = moves, grey = stays put. Letters follow the pieces.",
                                     "Only the front layer changes: the back layer doesn't move."], narrow)
    if narrow:
        f.h = y
    f.save("step3-cycles" + suffix)


def step4_a():
    """The beginner parity fix: (A H') x5 swaps front RD, LD and nothing else. From the model."""
    import model
    seq = " ".join([f"{model.A} H'"] * 5)
    f = Fig(560, 280, "Parity with A only: A H' five times")
    R, cy = 50, 140
    mv = before_after(f, 90, 300, cy, R, seq, "(A H') ×5", 0, "topc")
    assert len(mv) == 2 and model.run(seq)[6:] == model.START[6:]
    f.text(195, cy + R + 38, "front: " + " and ".join(sorted({a for a, _ in mv})) + " swap", size=11.5,
           anchor="middle")
    f.text(24, cy + R + 64, "Only the pair at the lower end of the slice swaps. The back layer ends where it started.",
           size=11.5, cls="quiet")
    f.text(24, cy + R + 82, "Pair in the back? Flip the puzzle first, so the pair is in front.", size=11.5, cls="quiet")
    f.save("step4-a.svg")


def step4(narrow=False):
    """Wide: the text beside the picture (step4-wide.svg). Narrow, for phones: under it (step4.svg)."""
    title = "P swaps two front pieces and nothing else"
    f = Fig(420, 480, title, wrap=True) if narrow else Fig(760, 290, title)
    cx, cy, R = 150, 150, 80
    if narrow:
        group(f, 60, f.top)          # the picture centred
    f.layer(cx, cy, R, hl1=("RD", "LD"), ext=6)
    f.arc(cx, cy, R + 14, 152, 208, both=True)
    if narrow:
        end_group(f)
        group(f, -266, f.top + 188)  # the text, under the picture
    f.text(290, 96, "Front layer: RD and LD swap.", bold=True)
    f.text(290, 120, "The other 4 front pieces and the whole back layer", size=11.5, cls="quiet")
    f.text(290, 136, "end where they started.", size=11.5, cls="quiet")
    f.text(290, 172, "Swapped pair in the back layer?", bold=True)
    f.text(290, 196, "Turn the whole puzzle over (flip), turn that layer", size=11.5, cls="quiet")
    f.text(290, 212, "so the pair sits at RD and LD, then do P.", size=11.5, cls="quiet")
    if narrow:
        end_group(f)
        f.h = notes(f, f.top + 188 + 212 + 36, ["RU right-up · R right · RD right-down · LD left-down · "
                                               "L left · LU left-up"], True)
    else:
        f.key(272)
    f.save("step4.svg" if narrow else "step4-wide.svg")


def slice_move(narrow=False):
    """The / move seen from above: before, flipping, after. Back row on top, front row below.
    Wide: one row (slice-wide.svg). Narrow, for phones: 2 + 1 (slice.svg)."""
    title = "How to do / : hold the left half, roll the right half over"
    f = Fig(540, 600, title, wrap=True) if narrow else Fig(760, 330, title)
    cw, ch = 92, 58                  # cell width, cell height
    # top-left of each panel: wide in one row; narrow 2 on the first row, the third centred below
    if narrow:
        org = [(24, f.top), (284, f.top), (170, f.top + 236)]
    else:
        org = [(24, 0), (272, 0), (528, 0)]

    def block(x, y0, br, fr, flip=False):
        cells = [(x, y0, "botc"), (x + cw, y0, br), (x, y0 + ch, "topc"), (x + cw, y0 + ch, fr)]
        for cx, cy, cls in cells:
            dx = 14 if (flip and cx > x) else 0
            f.add(f'<rect x="{cx + dx}" y="{cy}" width="{cw}" height="{ch}" class="{cls} edge" '
                  f'stroke-width="2"/>')
        f.add(f'<line x1="{x + cw}" y1="{y0 - 14}" x2="{x + cw}" y2="{y0 + 2 * ch + 14}" '
              f'class="cut" stroke-width="3" stroke-dasharray="7 4"/>')

    # 1. before
    x, dy = org[0]
    y0 = 96 + dy                     # top of the block
    f.text(x, 70 + dy, "1. Line up the cut", bold=True)
    block(x, y0, "botc", "topc")
    for dx, ddy, s in ((0.5, 0.5, "back"), (0.5, 1.5, "front"), (1.5, 0.5, "back"), (1.5, 1.5, "front")):
        f.text(x + dx * cw, y0 + ddy * ch + 5, s, cls="pc", anchor="middle")
    f.text(x, y0 + 2 * ch + 44, "Turn F and H until the cut", size=11.5, cls="quiet")
    f.text(x, y0 + 2 * ch + 62, "is one straight line.", size=11.5, cls="quiet")
    # 2. flip
    x, dy = org[1]
    y0 = 96 + dy
    f.text(x, 70 + dy, "2. Roll the right half over", bold=True)
    block(x, y0, "botc", "topc", flip=True)
    f.path(f"M{x + 2 * cw + 20} {y0 + 6}C{x + 2 * cw + 66} {y0 + 6} {x + 2 * cw + 66} "
           f"{y0 + 2 * ch - 6} {x + 2 * cw + 20} {y0 + 2 * ch - 6}")
    f.text(x + cw / 2, y0 + ch / 2 + 5, "hold", bold=True, cls="pc", anchor="middle")
    f.text(x + cw / 2, y0 + 1.5 * ch + 5, "still", bold=True, cls="pc", anchor="middle")
    f.text(x + 14 + 1.5 * cw, y0 + ch / 2 + 5, "roll", bold=True, cls="pc", anchor="middle")
    f.text(x + 14 + 1.5 * cw, y0 + 1.5 * ch + 5, "over", bold=True, cls="pc", anchor="middle")
    f.text(x, y0 + 2 * ch + 44, "Left hand still. Right hand rolls", size=11.5, cls="quiet")
    f.text(x, y0 + 2 * ch + 62, "its half 180° until it clicks.", size=11.5, cls="quiet")
    # 3. after
    x, dy = org[2]
    y0 = 96 + dy
    f.text(x, 70 + dy, "3. After /", bold=True)
    block(x, y0, "topc", "botc")
    for dx, ddy, s in ((0.5, 0.5, "back"), (0.5, 1.5, "front"), (1.5, 0.5, "was front"),
                       (1.5, 1.5, "was back")):
        f.text(x + dx * cw, y0 + ddy * ch + 5, s, cls="pc", anchor="middle")
    f.text(x, y0 + 2 * ch + 44, "The right half's front and", size=11.5, cls="quiet")
    f.text(x, y0 + 2 * ch + 62, "back pieces traded places.", size=11.5, cls="quiet")
    y = notes(f, 316 + dy, ["Seen from above: back layer at the top, front layer (nearest you) below. "
                            "Blue = front colour, green = back colour."], narrow)
    if narrow:
        f.h = y
    f.save("slice.svg" if narrow else "slice-wide.svg")


# ---------------------------------------------------------------- model-drawn pictures

def draw_state(f, cx, cy, R, s, base, label=None, marks=(), names=False, pair=(), side=None):
    """One layer of model state s. base 0 = front, 6 = back (both seen from the front).
    side: draw each piece's side colour on its outer edge (default: when the pieces are numbered)."""
    if side is None:
        side = label is number
    order = list(ANG)
    rank = lambda n: (s[base + order.index(n)] in pair) * 2 + (s[base + order.index(n)] in marks)
    for n, a in sorted(ANG.items(), key=lambda kv: rank(kv[0])):   # outlined pieces drawn last, on top
        piece = s[base + order.index(n)]
        cls = "topc" if piece < 6 else "botc"
        if piece in pair:
            f.wedge(cx, cy, R, a, f"{cls} pair", 'stroke-width="5"')
        else:
            f.wedge(cx, cy, R, a, f"{cls} edge", 'stroke-width="4.5"' if piece in marks else "")
        t = label(piece) if label else None
        if t:
            x, y = pt(cx, cy, 0.62 * R, a)
            f.text(x, y + 5, t, size=13 if side else 15, bold=True, cls="pc", anchor="middle")
        if side:
            side_strip(f, cx, cy, R, a, piece, moved=piece in marks, tracked=piece in pair)
        if names:
            x, y = pt(cx, cy, R + 13 + (band(R) + 2 if side else 0), a)
            f.text(x, y + 4, n, size=11, cls="quiet", anchor="middle")
    f.add(f'<line x1="{cx}" y1="{cy - R - 8}" x2="{cx}" y2="{cy + R + 8}" class="cut" '
          f'stroke-width="3" stroke-dasharray="7 4"/>')


def step_arrow(f, x1, x2, y, move):
    f.text((x1 + x2) / 2, y - 10, move, size=14, bold=True, anchor="middle")
    f.path(f"M{x1 + 4:.1f} {y}L{x2 - 4:.1f} {y}")


def changed(a, b):
    """Pieces that changed place from a to b, not counting whole-layer turns or a flip
    (those move every piece of a layer; bolding them all would hide the real change)."""
    import model
    best = None
    for fl in ("", "flip"):
        for i in range(6):
            for j in range(6):
                mv = " ".join(x for x in (fl, model.turns("F", i), model.turns("H", j)) if x)
                t = model.run(mv, a) if mv else a
                c = tuple(p for p in range(12) if t.index(p) != b.index(p))
                if best is None or len(c) < len(best):
                    best = c
    return best


def frames_two_layers(f, frames, xs, R, label=None, marks="moves", y_top=165, y_bot=320, pair=(),
                      cols=None, row_h=0, row_title=None):
    """frames: [(title, state, move into this frame or None, caption lines)].
    marks="moves": thick = the pieces that moved to get to this frame (first frame: that will move).
    cols (narrow pictures for phones): cols frames to a row at x centres xs, rows row_h apart, below
    the title (f.top). The arrow into the first frame of a row is left out, so its move goes in the
    frame's title instead: row_title(title, move)."""
    if cols is None:
        place = [(cx, 0) for cx in xs]
    else:
        place = [cell(i, len(frames), cols, xs) for i in range(len(frames))]
        place = [(cx, f.top + row_h * row) for cx, row in place]
    for i, ((title, s, move, cap), (cx, dy)) in enumerate(zip(frames, place)):
        first_in_row = cols is not None and i % cols == 0
        if first_in_row and move:
            title = row_title(title, move)
        f.text(cx, 70 + dy, title, bold=True, anchor="middle")
        if marks == "moves":
            m = changed(frames[i - 1][1], s) if i else changed(s, frames[1][1])
        elif marks == "layers":                     # pieces that just changed layer
            m = tuple(p for p in range(12) if i and (s.index(p) < 6) != (frames[i - 1][1].index(p) < 6))
        else:
            m = marks
        draw_state(f, cx, y_top + dy, R, s, 0, label, m, pair=pair)
        draw_state(f, cx, y_bot + dy, R, s, 6, label, m, pair=pair)
        for j, line in enumerate(cap):
            f.text(cx, y_bot + dy + R + 32 + 17 * j, line, size=11.5, cls="ink" if j == 0 else "quiet",
                   anchor="middle")
        if move and not first_in_row:
            step_arrow(f, place[i - 1][0] + R, cx - R, (y_top + y_bot) / 2 + dy, move)
    for dy in sorted({dy for _, dy in place}):
        f.text(24, y_top + dy + 4, "front", size=11.5, bold=True, cls="quiet")
        f.text(24, y_bot + dy + 4, "back", size=11.5, bold=True, cls="quiet")


def number(piece):
    return str(piece % 6 + 1)


def check(narrow=False):
    """Wide: the two counts side by side (check-wide.svg). Narrow, for phones: one above the other (check.svg)."""
    import model
    s = model.START
    title = "Before you start, count two things"
    f = Fig(420, 640, title, wrap=True) if narrow else Fig(760, 350, title)
    cx, cy, R = 150, 175, 70
    f.text(24, 66, "1. Clicks in one full turn of F", bold=True)
    draw_state(f, cx, cy, R, s, 0)
    for k, a in enumerate(range(30, 390, 60)):
        x, y = pt(cx, cy, R + 20, a)
        f.text(x, y + 5, str(k + 1), size=15, bold=True, anchor="middle")
    f.arc(cx, cy, R + 40, 10, 110)
    f.text(24, 306, "6 clicks: 60° steps. This guide is for that.", size=11.5)
    f.text(24, 324, "12 clicks: 30° steps and two piece sizes (see Step 1).", size=11.5, cls="quiet")
    x0, dy, xs = (24, 290, (125, 295)) if narrow else (420, 0, (500, 670))
    f.text(x0, 66 + dy, "2. Pieces in each layer", bold=True)
    for x, base, name in ((xs[0], 0, "front: 6 pieces"), (xs[1], 6, "back: 6 pieces")):
        draw_state(f, x, cy + dy, R, s, base, label=number, side=False)
        f.text(x, cy + dy + R + 32, name, size=11.5, anchor="middle")
    f.text(x0, 306 + dy, "Back pieces should be the same 60° shape", size=11.5)
    f.text(x0, 324 + dy, "as the front ones. Back seen from the front.", size=11.5, cls="quiet")
    f.save("check.svg" if narrow else "check-wide.svg")


def step2_use(narrow=False):
    """Wide: six frames in a row (step2-use-wide.svg). Narrow, for phones: 3 to a row (step2-use.svg)."""
    import model
    s = model.S_STEP2
    caps = {"F' F'": ["greens at", "L and LU"], "H": ["a blue at", "back RU"],
            "/ F /": ["one pair", "swapped"], "H3": ["last blue at", "back RU"]}
    frames = [("Start", s, None, ["2 wrong", "in each layer"])]
    for i, mv in enumerate(model.EX_STEP2_SPLIT):
        s = model.run(mv, s)
        last = i == len(model.EX_STEP2_SPLIT) - 1
        frames.append((str(i + 1), s, mv, ["one colour", "per layer"] if last else caps[mv]))
    assert model.colours_ok(s)
    title = "Example: 2 wrong pieces in each layer"
    if narrow:
        f = Fig(440, 800, title, wrap=True)
        frames_two_layers(f, frames, (105, 227, 349), 40, marks="layers", y_top=160, y_bot=280,
                          cols=3, row_h=345, row_title=lambda t, m: f"{t}: after {m}")
    else:
        f = Fig(760, 450, title)
        frames_two_layers(f, frames, (105, 227, 349, 471, 593, 715), 40, marks="layers",
                          y_top=160, y_bot=280)
    y = notes(f, 404 + f.top + (345 if narrow else 0),
              ["A green piece in front or a blue piece in the back is in the wrong layer. Thick = just changed layer.",
               "Blue = front colour, green = back colour."], narrow, step=18)
    if narrow:
        f.h = y
    f.save("step2-use.svg" if narrow else "step2-use-wide.svg")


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
            step_arrow(f, xs[i - 1] + R + (38 if i == 1 else 14), cx - R - 14, cy, move)
    f.text(24, 304, "Numbers show where each piece belongs: 1 at RU, 2 at R, and so on clockwise.",
           size=11.5, cls="quiet")
    f.text(24, 321, "The back layer doesn't move.", size=11.5, cls="quiet")
    f.save("step3-example.svg")


def adv_example(narrow=False):
    """The advanced rule on one front layer, round by round. From the model.
    Wide: four frames in a row (adv-example-wide.svg). Narrow, for phones: 2 to a row (adv-example.svg)."""
    import model
    s = model.S_ADV
    frames = [("Start", s, None, ["block: 2 3", "(at L, LU)"])]
    goal = list(range(6))
    for k, (r, case) in enumerate(zip(model.EX_ADV, model.EX_ADV_CASES)):
        parts = r.split()
        u = model.run(parts[0], s) if len(parts) > 1 else s
        want = u[3]                                     # the piece set up at LD
        t = model.run(model.adv_round(r), s)
        cap = [short(model.adv_round(r)), f"{number(want)}: {case}"]
        frames.append((f"Round {k + 1}", t, want, cap))
        s = t
    assert model.same_up_to_turns(s, model.START)
    title = "Example: sort the front with 3-cycles"
    f = Fig(430, 700, title, wrap=True) if narrow else Fig(760, 360, title)
    cy0, R = 160, 56
    place = ([cell(i, 4, 2, (115, 305)) for i in range(4)] if narrow else
             [(x, 0) for x in (115, 305, 495, 685)])
    xs = [x for x, _ in place]
    for i, ((title, st, want, cap), (cx, row)) in enumerate(zip(frames, place)):
        dy = f.top + 250 * row
        cy = cy0 + dy
        f.text(cx, 70 + dy, title, bold=True, anchor="middle")
        prev = frames[i - 1][1] if i else None
        # thick = pieces whose place in the layer changed (an F setup alone only turns the layer)
        moved_now = () if not i else tuple(p for p in changed(prev, st) if p < 6)
        draw_state(f, cx, cy, R, st, 0, label=number, marks=moved_now, names=(i == 0),
                   pair=(want,) if want is not None else ())
        for j, line in enumerate(cap):
            f.text(cx, cy + R + 44 + 17 * j, line, size=11.5, cls="ink" if j == 0 else "quiet", anchor="middle")
        if i and place[i - 1][1] == row:          # an arrow from the picture before, in the same row
            step_arrow(f, xs[i - 1] + R + (36 if i == 1 else 16), cx - R - 14, cy, "")
    y = notes(f, 315 + f.top + 250 * place[-1][1],
              ["Orange = the piece that comes next after the block, set up at LD. Thick = the pieces that moved.",
               "F setups are not turned back: the order round the layer is what counts. The back layer doesn't move.",
               "Numbers give the order: 1, 2, 3 … clockwise. Here the layer ends in order."], narrow)
    if narrow:
        f.h = y
    f.save("adv-example.svg" if narrow else "adv-example-wide.svg")


def short(seq):
    import model
    return seq.replace(model.A, "A")


def swapped_numbers(before, after, layer):
    """The two pieces of one layer (0 = front, 6 = back) that changed places, as numbers."""
    r = range(layer, layer + 6)
    return sorted(number(before[i]) for i in r if before[i] != after[i])


def step3a_example(narrow=False):
    """Wide: four frames in a row (step3a-example-wide.svg). Narrow, for phones: 2 to a row (step3a-example.svg)."""
    import model
    s = model.S_STEP3B
    frames = [("Start", s, None, ["1 is the", "reference"])]
    for k, seq in enumerate(model.EX_3A):
        t = model.run(seq, s)
        a, b = swapped_numbers(s, t, 0)
        frames.append((f"Round {k + 1}", t, None, [short(seq), f"{a} and {b} swap"]))
        s = t
    frames[-1] = (frames[-1][0], s, None, frames[-1][3] + ["3 spots filled"])
    title = "Example 3a: fill the spots clockwise from 1"
    f = Fig(430, 700, title, wrap=True) if narrow else Fig(760, 350, title)
    cy0, R = 160, 56
    place = ([cell(i, 4, 2, (115, 305)) for i in range(4)] if narrow else
             [(x, 0) for x in (115, 305, 495, 685)])
    xs = [x for x, _ in place]
    for i, ((title, st, _, cap), (cx, row)) in enumerate(zip(frames, place)):
        dy = f.top + 250 * row
        cy = cy0 + dy
        f.text(cx, 70 + dy, title, bold=True, anchor="middle")
        nxt = frames[1][1] if i == 0 else None
        moved_now = (tuple(st[k] for k in range(6) if st[k] != nxt[k]) if i == 0 else
                     tuple(st[k] for k in range(6) if st[k] != frames[i - 1][1][k]))
        draw_state(f, cx, cy, R, st, 0, label=number, marks=moved_now, names=(i == 0))
        for j, line in enumerate(cap):
            f.text(cx, cy + R + 44 + 17 * j, line, size=11.5, cls="ink" if j == 0 else "quiet", anchor="middle")
        if i and place[i - 1][1] == row:          # an arrow from the picture before, in the same row
            step_arrow(f, xs[i - 1] + R + (36 if i == 1 else 16), cx - R - 14, cy, "")
    last = frames[-1][1]
    assert [number(p) for p in last[4:6]] == ["6", "5"]
    y = notes(f, 322 + f.top + 250 * place[-1][1],
              ["Side colour and number show where a piece belongs: 1 orange at RU, 2 red at R, and so on clockwise.",
               "Thick = the pieces that swap. 5 and 6 are left swapped for 3b. The back layer isn't shown."], narrow)
    if narrow:
        f.h = y
    f.save("step3a-example.svg" if narrow else "step3a-example-wide.svg")


def step3b_example(narrow=False):
    """Wide: six frames in a row (step3b-example-wide.svg). Narrow, for phones: 3 to a row (step3b-example.svg)."""
    import model
    s = model.S_STEP3B
    for seq in model.EX_3A:
        s = model.run(seq, s)
    pair = (s[4], s[5])
    frames = [("After 3a", s, None, ["5, 6 swapped:", "mark them"])]
    s = model.run("flip", s)
    frames.append(("Flip", s, "flip", ["marked pair", "now at the back;", f"{number(s[0])} at RU = reference"]))
    for k, seq in enumerate(model.EX_3B):
        t = model.run(seq, s)
        a, b = swapped_numbers(s, t, 0)
        frames.append((short(seq), t, str(k + 1), [f"{a} and {b} swap,", "marked pair too"]))
        s = t
    t = model.run(model.EX_3B_ALIGN, s)
    assert t == model.run("flip")
    frames.append(("Line up", t, model.EX_3B_ALIGN, ["solved", "(flipped)"]))
    title = "Example 3b: flip, sort the other layer, the marked pair swaps with every A"
    if narrow:
        f = Fig(460, 900, title, wrap=True)
        frames_two_layers(f, frames, (118, 246, 374), 42, label=number, pair=pair, y_top=165, y_bot=300,
                          cols=3, row_h=380, row_title=lambda t, m: f"{m}. {t}")
    else:
        f = Fig(860, 490, title)
        frames_two_layers(f, frames, (118, 246, 374, 502, 630, 758), 42, label=number, pair=pair,
                          y_top=165, y_bot=300)
    y = notes(f, 446 + f.top + (380 if narrow else 0),
              ["Orange = the marked pair from 3a. Thick = the pieces that moved. After the flip the green layer faces you.",
               "Three rounds: the marked pair swaps three times, an odd number, so it ends fixed. Both layers seen from the front."],
              narrow, step=18)
    if narrow:
        f.h = y
    f.save("step3b-example.svg" if narrow else "step3b-example-wide.svg")


def step3_align():
    import model
    s0 = model.run(model.invert(model.EX_ALIGN))
    frames = [("Before", s0, None, ["each layer in order,", "back turned 2 clicks"]),
              (f"After {model.EX_ALIGN}", model.run(model.EX_ALIGN, s0), model.EX_ALIGN,
               ["each back piece", "behind its partner"])]
    f = Fig(560, 490, "Line up the layers: turn H until the sides match")
    frames_two_layers(f, frames, (170, 420), 60, label=number)
    f.text(24, 470, "Same number = same side colour. Both layers seen from the front.",
           size=11.5, cls="quiet")
    f.save("step3-align.svg")


def step3_both():
    import model
    s0 = model.run(model.A)
    frames = [("Before", s0, None, ["front RD, LD swapped", "and the pair behind them"]),
              ("After A", model.run(model.A, s0), "A", ["both layers fixed"])]
    f = Fig(560, 490, "Both layers have a swapped pair: do A once")
    frames_two_layers(f, frames, (170, 420), 60, label=number, marks=(2, 3, 8, 9))
    f.text(24, 470, "Same number = same side colour. Both layers seen from the front.",
           size=11.5, cls="quiet")
    f.save("step3-both.svg")


def step4_flip(narrow=False):
    """Wide: five frames in a row (step4-flip-wide.svg). Narrow, for phones: 3 + 2 (step4-flip.svg)."""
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
    title = "Swapped pair only in the back: turn the puzzle over"
    if narrow:
        f = Fig(480, 860, title, wrap=True)
        frames_two_layers(f, frames, (125, 265, 405), 44, label=number, pair=(10, 11), y_top=160, y_bot=300,
                          cols=3, row_h=350, row_title=lambda t, m: t)
    else:
        f = Fig(790, 470, title)
        frames_two_layers(f, frames, (125, 277, 429, 581, 733), 44, label=number, pair=(10, 11),
                          y_top=160, y_bot=300)
    y = notes(f, 426 + f.top + (350 if narrow else 0),
              ["Flip = roll the whole puzzle over, top edge towards you, so the slice stays on the right.",
               "After the flip the green pieces face you. Both layers seen from the front."], narrow, step=18)
    if narrow:
        f.h = y
    f.save("step4-flip.svg" if narrow else "step4-flip-wide.svg")


# ---------------------------------------------------------------- cheat sheet (cheat-*.svg)

PURPLE, HALO = "#8f35e6", "#ffffff"   # movement arrows: purple with a white edge, as in the apps


def move_arrow(f, d, heads, w=2.6):
    """A purple arrow with a white edge. d: the path of the body; heads: [(tip, unit direction)]."""
    hl, hw = 3.1 * w, 1.9 * w                      # head length, half width
    hp = []
    for (x, y), (ux, uy) in heads:
        bx, by = x - ux * hl, y - uy * hl
        hp.append(f"M{x:.1f} {y:.1f}L{bx - uy * hw:.1f} {by + ux * hw:.1f}L{bx + uy * hw:.1f} {by - ux * hw:.1f}Z")
    for hd in hp:
        f.add(f'<path d="{hd}" fill="{HALO}" stroke="{HALO}" stroke-width="3" stroke-linejoin="round"/>')
    f.add(f'<path d="{d}" fill="none" stroke="{HALO}" stroke-width="{w + 3:.1f}" stroke-linecap="round"/>')
    f.add(f'<path d="{d}" fill="none" stroke="{PURPLE}" stroke-width="{w}" stroke-linecap="round"/>')
    for hd in hp:
        f.add(f'<path d="{hd}" fill="{PURPLE}"/>')


def line_arrow(f, p0, p2, both=False, w=2.6):
    d = math.hypot(p2[0] - p0[0], p2[1] - p0[1])
    u = ((p2[0] - p0[0]) / d, (p2[1] - p0[1]) / d)
    k = 2.6 * w                                      # the body stops inside the head
    e0 = (p0[0] + u[0] * k, p0[1] + u[1] * k) if both else p0
    e2 = (p2[0] - u[0] * k, p2[1] - u[1] * k)
    heads = [(p2, u)] + ([(p0, (-u[0], -u[1]))] if both else [])
    move_arrow(f, f"M{e0[0]:.1f} {e0[1]:.1f}L{e2[0]:.1f} {e2[1]:.1f}", heads, w)


def arc_arrow(f, cx, cy, r, a0, a2, both=False, w=2.6):
    """An arrow along the circle of radius r round (cx, cy), from angle a0 to a2 (degrees, clockwise = +)."""
    sg = 1 if a2 > a0 else -1
    k = math.degrees(2.6 * w / r)                    # the body stops inside the head

    def tan(a):                                      # unit direction of travel at angle a
        t = math.radians(a)
        return sg * math.cos(t), sg * math.sin(t)

    b0 = a0 + sg * k if both else a0
    b2 = a2 - sg * k
    p, q = pt(cx, cy, r, b0), pt(cx, cy, r, b2)
    big = 1 if abs(b2 - b0) > 180 else 0
    d = f"M{p[0]:.1f} {p[1]:.1f}A{r:.1f} {r:.1f} 0 {big} {1 if sg > 0 else 0} {q[0]:.1f} {q[1]:.1f}"
    heads = [(pt(cx, cy, r, a2), tan(a2))]
    if both:
        t = tan(a0)
        heads.append((pt(cx, cy, r, a0), (-t[0], -t[1])))
    move_arrow(f, d, heads, w)


def route_arrow(f, cx, ya, yb, r, a, b, w=2.6):
    """From angle a on the upper layer (centre y ya) round the outside, on a's side, to angle b on the
    lower layer (centre yb): along the upper rim to the side, straight down, along the lower rim to b."""
    side = 270 if a > 180 else 90
    au = lambda x: (x + 180) % 360 - 180             # upper: angles in -180..180 (never through the bottom)
    a0, a1 = au(a), au(side)
    b0, b1 = side, b % 360                           # lower: angles in 0..360 (never through the top)
    sg = 1 if b1 > b0 else -1
    k = math.degrees(2.6 * w / r)
    b1t = b1 - sg * k
    p0, p1 = pt(cx, ya, r, a0), pt(cx, ya, r, a1)
    q0, q1 = pt(cx, yb, r, b0), pt(cx, yb, r, b1t)
    d = (f"M{p0[0]:.1f} {p0[1]:.1f}A{r:.1f} {r:.1f} 0 0 {1 if a1 > a0 else 0} {p1[0]:.1f} {p1[1]:.1f}"
         f"L{q0[0]:.1f} {q0[1]:.1f}A{r:.1f} {r:.1f} 0 {1 if abs(b1t - b0) > 180 else 0} {1 if sg > 0 else 0} "
         f"{q1[0]:.1f} {q1[1]:.1f}")
    t = math.radians(b1)
    move_arrow(f, d, [(pt(cx, yb, r, b1), (sg * math.cos(t), sg * math.sin(t)))], w)


def piece_arrows(f, cx, cys, R, before, after, pieces):
    """Arrows on the before picture from each piece in pieces to where it is after, read from the model.
    cys: {layer base (0 front, 6 back): centre y of that layer's drawing}. A swap = one two-headed arrow.
    Same layer: an arc just outside the rim (neighbours), or a wider one outside that (farther).
    To the other layer: a straight line, number to number."""
    ro = R + band(R) + 6                             # just outside the side strips

    def spot(i):
        return ANG[list(ANG)[i % 6]], cys[i - i % 6]

    done = set()
    for p in pieces:
        i, j = before.index(p), after.index(p)
        if i == j or (i, j) in done:
            continue
        swap = before[j] in pieces and after.index(before[j]) == i
        done |= {(i, j), (j, i)} if swap else {(i, j)}
        (a, ya), (b, yb) = spot(i), spot(j)
        if ya != yb:
            up, dn = (a, b) if ya < yb else (b, a)
            if up in (150, 210) and dn in (30, 330):          # facing each other across the gap
                p0, p2 = pt(cx, ya, 0.62 * R, a), pt(cx, yb, 0.62 * R, b)
                L = math.hypot(p2[0] - p0[0], p2[1] - p0[1])
                u = ((p2[0] - p0[0]) / L, (p2[1] - p0[1]) / L)
                line_arrow(f, (p0[0] + 9 * u[0], p0[1] + 9 * u[1]), (p2[0] - 9 * u[0], p2[1] - 9 * u[1]), both=swap)
            else:
                assert not swap and ya < yb, "only drawn for a piece going from the upper to the lower layer"
                route_arrow(f, cx, ya, yb, ro, a, b)
            continue
        dlt = (b - a + 180) % 360 - 180               # -180 .. 180, + = clockwise
        sg = 1 if dlt > 0 else -1
        if abs(dlt) == 60:
            arc_arrow(f, cx, ya, ro, a + sg * (4 if swap else 7), a + dlt - sg * (4 if swap else 7), both=swap)
        else:
            arc_arrow(f, cx, ya, ro + 9, a + sg * 3, a + dlt - sg * 3, both=swap)


def mini(fname, seq, before, layers=(0, 6), marks="moves", R=30, vg=14, bottom=14, mxl=12, gap=72, start=14,
         only_before=False):
    """A small before -> after picture for the cheat sheet. before = the state seq fixes;
    after must be in order. Thick = pieces that move (or, marks="layers", that change layer).
    Purple arrows on the before picture: where each thick piece goes. Room for them: vg between the
    layers, bottom under the last one, mxl on the left, gap between the pictures, start: where the
    black arrow between the pictures starts, past the before picture's edge.
    only_before: one picture with the arrows, no after (the cheat sheet may do this to save space)."""
    import model
    after = model.run(seq, before)
    assert after == model.START, f"{fname}: after is not in order"
    x1, x2 = mxl + R, mxl + 3 * R + gap
    w = 2 * x1 if only_before else x2 + R + 12
    h = 14 + len(layers) * 2 * R + (len(layers) - 1) * vg + bottom
    f = Fig(w, h, "")
    if marks == "moves":
        m = changed(before, after)
        shown = [i for b in layers for i in range(b, b + 6)]
        assert all(before[i] == after[i] for i in shown if before[i] not in m), f"{fname}: a piece rides along"
    else:
        m = tuple(p for p in range(12) if (before.index(p) < 6) != (after.index(p) < 6))
    cys = {}
    for r, base in enumerate(layers):
        cy = 14 + R + r * (2 * R + vg)
        cys[base] = cy
        draw_state(f, x1, cy, R, before, base, label=number, marks=m)
        if not only_before:
            draw_state(f, x2, cy, R, after, base, label=number, marks=m)
    piece_arrows(f, x1, cys, R, before, after, [p for p in m if before.index(p) // 6 * 6 in cys])
    ya = 14 + (len(layers) * 2 * R + (len(layers) - 1) * vg) / 2
    if not only_before:
        f.add(f'<path d="M{x1 + R + start} {ya}L{x2 - R - 10} {ya}" class="arrow" stroke-width="2.5" marker-end="url(#h)"/>')
    f.save(fname)


def cheat():
    import model
    A, P = model.A, model.P
    mini("cheat-slash.svg", "/ F /", model.S_STEP2_MAP, marks="layers", vg=18, bottom=18, mxl=22)
    mini("cheat-a.svg", A, model.run(A), vg=26, bottom=18)
    ab5 = " ".join([f"{A} H'"] * 5)
    mini("cheat-ab5.svg", ab5, model.run(ab5), layers=(0,), bottom=18)
    # the 3-cycles: one picture each with the arrows (no room for after); the long arrow runs outside the short ones
    for k, seq in enumerate((f"{A} F' {A} F", f"{A} F {A} F'")):
        mini(f"cheat-cyc{k + 1}.svg", seq, model.run(model.invert(seq)), layers=(0,), bottom=26, mxl=26,
             only_before=True)
    mini("cheat-p.svg", P, model.run(P), layers=(0,), bottom=18)


# ---------------------------------------------------------------- animations (anim.js)

def animations():
    """Write anim.js: the states the page's animation player shows, move by move, from the model.
    Each step: t = move as written, g = round, k = kind (F/H = one layer turns, X = pieces change
    layer), d = clicks clockwise as seen from the front (F/H only), s = state after the move."""
    import json
    import model
    A = model.A

    def tokens(seq):
        """Split a round into (move, inside A?) pairs, so the page can show A's moves in brackets."""
        out = []
        while True:
            i = seq.find(A)
            if i < 0:
                return out + [(m, False) for m in seq.split()]
            out += [(m, False) for m in seq[:i].split()] + [(m, True) for m in A.split()]
            seq = seq[i + len(A):]

    def build(start, rounds, caps, marks=()):
        s, steps, groups = tuple(start), [], []
        for g, (seq, cap) in enumerate(zip(rounds, caps)):
            groups.append({"label": seq.replace(A, "A"), "cap": cap,
                           "moves": [[m, inA] for m, inA in tokens(seq)]})
            for m, _ in tokens(seq):
                t = model.run(m, s)
                kind = "X" if m in ("/", "flip") else m[0]
                d = 0
                assert kind != "B", "the page writes back turns as H"
                if kind in "FH":
                    base = 0 if kind == "F" else 6
                    p = s[base]
                    d = (t.index(p) - base) % 6
                    d = d - 6 if d > 3 else d
                steps.append({"t": m, "g": g, "k": kind, "d": d, "s": list(t)})
                s = t
        return {"start": list(start), "marks": list(marks), "side": SIDE, "groups": groups, "steps": steps}, s

    out = {}
    out["a"], end = build(model.run(A), [A], ["Front RD and LD swap back. Back RD and LD too. Nothing else moves."])
    assert end == model.START

    s = model.S_STEP3B
    caps = []
    for seq in model.EX_3A:
        t = model.run(seq, s)
        caps.append("%s and %s swap." % tuple(swapped_numbers(s, t, 0)))
        s = t
    caps[-1] += " Three spots filled; 5 and 6 are left swapped."
    out["3a"], after3a = build(model.S_STEP3B, model.EX_3A, caps)

    pair = (after3a[4], after3a[5])
    rounds = ["flip"] + model.EX_3B + [model.EX_3B_ALIGN]
    caps, s = ["Flipped: the green layer faces you, the marked pair (orange) is at the back."], model.run("flip", after3a)
    for seq in model.EX_3B:
        t = model.run(seq, s)
        caps.append("%s and %s swap, and the marked pair swaps too." % tuple(swapped_numbers(s, t, 0)))
        s = t
    caps.append("The layers line up: solved.")
    out["3b"], end = build(after3a, rounds, caps, marks=pair)
    assert end == model.run("flip")

    rounds = [model.adv_round(r) for r in model.EX_ADV]
    caps, s = [], model.S_ADV
    for r, case in zip(model.EX_ADV, model.EX_ADV_CASES):
        parts = r.split()
        u = model.run(parts[0], s) if len(parts) > 1 else s
        caps.append(f"{number(u[3])} is at LD: {case}.")
        s = model.run(model.adv_round(r), s)
    caps[-1] += " The front is in order."
    out["adv"], end = build(model.S_ADV, rounds, caps)
    assert model.same_up_to_turns(end, model.START)

    seq = " ".join([f"{A} H'"] * 5)
    start = model.run(seq)                              # front RD and LD swapped
    caps = [f"Round {k + 1} of 5." for k in range(5)]
    caps[-1] += " The pair is fixed and the back is home."
    out["4"], end = build(start, [f"{A} H'"] * 5, caps, marks=(2, 3))
    assert end == model.START

    with open(os.path.join(HERE, "anim.js"), "w") as fh:
        fh.write("// Generated by figures.py from model.py. Do not edit by hand.\n")
        fh.write("window.ANIM = " + json.dumps(out, separators=(",", ":")) + ";\n")
    print("wrote anim.js")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    check(); hold(); notation(); slice_move(); step1(); step2(); step2_use()
    step3(); step3a_example(); step3b_example(); adv_example(); step3_align(); step4_a(); step4(); step3_both(); step4_flip()
    # the same multi-picture figures in a narrower layout for phones: NAME.svg (the ones above are NAME-wide.svg)
    for fig in (check, hold, notation, step2, step4, slice_move, step1, step2_use, step3, step3a_example, step3b_example, adv_example, step4_flip):
        fig(narrow=True)
    cheat()
    animations()
