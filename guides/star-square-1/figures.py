"""Draw the pictures for the Star Square-1 page into img/*.svg.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.
"""
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ink{fill:#1f1f1c}.quiet{fill:#6b6a64}.edge{stroke:#b9b7ad}.tint{fill:#ecebe6}
.c1{fill:#7aa7e8}.c2{fill:#f0a38a}.s1{stroke:#2f6fd6}.s2{stroke:#e0603a}
.arrow{stroke:#1f1f1c;fill:none}.head{fill:#1f1f1c}.bad{stroke:#d33}
.discA{fill:#2fb37f}.discB{fill:#d8578a}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media (prefers-color-scheme: dark){
.ink{fill:#ecebe6}.quiet{fill:#a6a49b}.edge{stroke:#6b6a64}.tint{fill:#33332f}
.arrow{stroke:#ecebe6}.head{fill:#ecebe6}}
</style>"""

ANG = {"RB": 30, "R": 90, "RF": 150, "LF": 210, "L": 270, "LB": 330}


def pt(cx, cy, r, d):
    a = math.radians(d)
    return cx + r * math.sin(a), cy - r * math.cos(a)


class Fig:
    def __init__(self, w, h, title):
        self.w, self.h, self.parts = w, h, []
        self.text(24, 30, title, size=15, bold=True)

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=12.5, bold=False, cls="ink", anchor="start"):
        s = s.replace("&", "&amp;").replace("<", "&lt;")
        w = ' font-weight="600"' if bold else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}"{w} class="{cls}" '
                 f'text-anchor="{anchor}">{s}</text>')

    def wedge(self, cx, cy, R, a, cls, extra=""):
        p, q = pt(cx, cy, R, a - 30), pt(cx, cy, R, a + 30)
        sw = "" if "stroke-width" in extra else ' stroke-width="1.25"'
        self.add(f'<path d="M{cx} {cy}L{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}Z" '
                 f'class="{cls}"{sw} {extra}/>')

    def layer(self, cx, cy, R, hl1=(), hl2=(), dash1=(), dash2=(), off=0,
              labels=True, cut="edge", ext=8):
        for n, a in ANG.items():
            if n in hl1:
                cls = "c1 edge"
            elif n in hl2:
                cls = "c2 edge"
            elif off == 0 and a < 180:
                cls = "tint edge"
            else:
                cls = "edge"
            extra = 'fill-opacity="0.45"' if (n in hl1 or n in hl2) else ""
            if cls == "edge":
                extra = 'fill="none"'
            self.wedge(cx, cy, R, a + off, cls, extra)
        for n in dash1:
            self.wedge(cx, cy, R - 6, ANG[n], "s1", 'fill="none" stroke-width="2.5" stroke-dasharray="5 4"')
        for n in dash2:
            self.wedge(cx, cy, R - 6, ANG[n], "s2", 'fill="none" stroke-width="2.5" stroke-dasharray="5 4"')
        self.add(f'<line x1="{cx}" y1="{cy - R - ext}" x2="{cx}" y2="{cy + R + ext}" '
                 f'class="{cut}" stroke-width="2" stroke-dasharray="6 4"/>')
        if labels:
            for n, a in ANG.items():
                x, y = pt(cx, cy, 0.64 * R, a)
                self.text(x, y + 4, n, bold=True, anchor="middle")

    def arc(self, cx, cy, r, a, b, cw=True, both=False):
        p, q = pt(cx, cy, r, a), pt(cx, cy, r, b)
        st = ' marker-start="url(#h)"' if both else ""
        self.add(f'<path d="M{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 0 {1 if cw else 0} {q[0]:.1f} {q[1]:.1f}" '
                 f'class="arrow" stroke-width="1.5" marker-end="url(#h)"{st}/>')

    def path(self, d):
        self.add(f'<path d="{d}" class="arrow" stroke-width="1.5" marker-end="url(#h)"/>')

    def key(self, y, more=""):
        self.text(24, y, "RB right-back · R right · RF right-front · LF left-front · "
                         "L left · LB left-back" + more, size=11.5, cls="quiet")

    def save(self, fname):
        head = ('<marker id="h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
                'markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="head"/></marker>')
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
    f.add('<rect x="440" y="90" width="120" height="96" fill="none" class="edge" stroke-width="1.25"/>')
    f.add('<rect x="560" y="90" width="120" height="96" class="tint edge" stroke-width="1.25"/>')
    f.add('<line x1="440" y1="138" x2="680" y2="138" class="edge" stroke-width="1.25"/>')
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
        f.add(f'<path d="M{cx} {cy - 20}A20 20 0 0 0 {cx} {cy + 20}Z" class="{left} edge"/>')
        f.add(f'<path d="M{cx} {cy - 20}A20 20 0 0 1 {cx} {cy + 20}Z" class="{right} edge"/>')

    views = [(130, 0, "edge", "discB", "Ready: the cut runs between pieces", "/ can turn"),
             (380, 30, "bad", "discB", "Blocked: a layer is between clicks", "finish the turn with U or D"),
             (630, 0, "edge", "discA", "Disc split: two colours on top", "do one / before Step 2")]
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
    f.add('<rect x="500" y="98" width="16" height="16" rx="3" class="c1 edge" fill-opacity="0.45"/>')
    f.text(526, 111, "Top LB goes down,")
    f.text(526, 128, "lands at bottom RF (dashed)", size=11.5, cls="quiet")
    f.add('<rect x="500" y="150" width="16" height="16" rx="3" class="c2 edge" fill-opacity="0.45"/>')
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


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    notation(); step1(); step2(); step3(); step4()
