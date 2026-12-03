"""Draw the pictures for the centre-orientation page into img/*.svg.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.
Stickers carry arrows, like an arrows cube: when solved, every arrow on a face
points the same way.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ln{stroke:#1f1f1c}.ink{fill:#1f1f1c}.grey{fill:#cfcdc6}.arrow{stroke:#1f62c8;fill:none}.head{fill:#1f62c8}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media (prefers-color-scheme: dark){
.ln{stroke:#ecebe6}.ink{fill:#ecebe6}.grey{fill:#55544f}.arrow{stroke:#8fb6f0}.head{fill:#8fb6f0}}
</style>"""
COL = {"W": "#f4f4f0", "R": "#d8312c", "O": "#f08236", "G": "#2fa35f", "B": "#2f7fd0"}
C = 54   # sticker pitch


class Fig:
    def __init__(self, w, h, label):
        self.w, self.h, self.label, self.p = w, h, label, []

    def text(self, x, y, s, size=16, bold=False):
        b = ' font-weight="600"' if bold else ""
        self.p.append(f'<text x="{x}" y="{y}" font-size="{size}"{b} class="ink" text-anchor="middle">{s}</text>')

    def mark(self, cx, cy, deg, s):
        """Sticker arrow (always dark on a light/coloured sticker)."""
        self.p.append(f'<g transform="translate({cx},{cy}) rotate({deg})"><path d="M0,{-s} L{s*.7:.1f},{-s*.1:.1f} '
                      f'L{s*.25:.1f},{-s*.1:.1f} L{s*.25:.1f},{s} L{-s*.25:.1f},{s} L{-s*.25:.1f},{-s*.1:.1f} '
                      f'L{-s*.7:.1f},{-s*.1:.1f} Z" fill="#1f1f1c"/></g>')

    def face(self, x, y, cells, deg):
        """3x3 face; 'K' = grey (doesn't matter here). Coloured stickers get arrows."""
        for r in range(3):
            for k in range(3):
                c = cells[r][k]
                fill = 'class="grey ln"' if c == "K" else f'fill="{COL[c]}" class="ln"'
                self.p.append(f'<rect x="{x+k*C}" y="{y+r*C}" width="{C-4}" height="{C-4}" rx="6" {fill} stroke-width="2"/>')
                if c != "K":
                    self.mark(x + k*C + 25, y + r*C + 25, deg, 22 if (r, k) == (1, 1) else 14)

    def step(self, x0, x1, y, label):
        self.p.append(f'<path d="M{x0},{y} L{x1-12},{y}" class="arrow" stroke-width="5"/>'
                      f'<path d="M{x1},{y} L{x1-16},{y-10} L{x1-16},{y+10} Z" class="head"/>')
        self.text((x0 + x1) / 2, y - 16, label, 22, True)

    def save(self, name):
        with open(os.path.join(OUT, name), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                    f'aria-label="{self.label}">{STYLE}' + "\n".join(self.p) + "</svg>\n")
        print("wrote img/" + name)


def fig_fix_side():
    """R face seen from the right: park the UR edge, turn only the R centre, bring it back."""
    f = Fig(900, 560, "Six R faces: R2 D R D' R2 takes the UR edge off the R face, turns only the R centre, "
                      "and brings the edge back. At the end both arrows point up")
    K = "K"
    steps = [("top", 0, 270, "1. start", "edge right, centre 90° off"),
             ("bottom", 180, 90, "2. R2", "edge goes down to DR"),
             ("away", 0, 90, "3. D", "edge leaves the R face"),
             ("away", 0, 180, "4. R", "turns only the centre; edge is safe"),
             ("bottom", 180, 180, "5. D'", "edge comes back to DR"),
             ("top", 0, 0, "6. R2", "edge home, both arrows up")]
    for i, (edge, earr, carr, title, sub) in enumerate(steps):
        x, y = 70 + 300 * (i % 3), 80 + 280 * (i // 3)
        for r in range(3):
            for k in range(3):
                blue = (r, k) == (1, 1) or (edge == "top" and (r, k) == (0, 1)) or \
                       (edge == "bottom" and (r, k) == (2, 1))
                fill = f'fill="{COL["B"]}" class="ln"' if blue else 'class="grey ln"'
                f.p.append(f'<rect x="{x+k*C}" y="{y+r*C}" width="{C-4}" height="{C-4}" rx="6" {fill} stroke-width="2"/>')
        f.mark(x + C + 25, y + C + 25, carr, 22)
        if edge == "top":
            f.mark(x + C + 25, y + 25, earr, 14)
        if edge == "bottom":
            f.mark(x + C + 25, y + 2*C + 25, earr, 14)
        f.text(x + 80, y - 40, title, 18, True)
        f.text(x + 80, y - 18, sub, 14)
        if edge == "away":
            f.text(x + 80, y + 3*C + 22, "(edge parked at DB, off this face)", 13)
    f.save("fix-side.svg")


def fig_icon():
    f = Fig(64, 64, "Centre orientation")
    f.p.append('<rect x="2" y="2" width="60" height="60" rx="10" fill="#1f1f1c"/>')
    for r in range(3):
        for k in range(3):
            f.p.append(f'<rect x="{7+k*17.5}" y="{7+r*17.5}" width="15" height="15" rx="3" fill="#d8312c"/>')
    f.p.append('<g transform="translate(32,32)"><path d="M0,-6.5 L5,-0.5 L1.8,-0.5 L1.8,6.5 L-1.8,6.5 '
               'L-1.8,-0.5 L-5,-0.5 Z" fill="#ffffff"/></g>')
    with open(os.path.join(OUT, "icon.svg"), "w") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" '
                 'aria-label="Centre orientation">\n' + "\n".join(f.p) + "\n</svg>\n")
    print("wrote img/icon.svg")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig_fix_side()
    fig_icon()
