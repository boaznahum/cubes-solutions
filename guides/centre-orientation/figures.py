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


def bottom(f, x, y, edges, deg, title, sub):
    """Bottom face seen from below, with the cross edges' side stickers and the side centres."""
    f.text(x + 80, y - 95, title, 18, True)
    f.text(x + 80, y - 73, sub, 15)
    f.face(x, y, [["K", "W", "K"], ["W", "W", "W"], ["K", "W", "K"]], deg)
    tab = {"N": (x + C, y - 14, C - 4, 10), "S": (x + C, y + 3*C, C - 4, 10),
           "W": (x - 14, y + C, 10, C - 4), "E": (x + 3*C, y + C, 10, C - 4)}
    for p, c in edges.items():
        a, b, w, h = tab[p]
        f.p.append(f'<rect x="{a}" y="{b}" width="{w}" height="{h}" fill="{COL[c]}" class="ln" stroke-width="1.5"/>')
    side = {"N": ("R", x + C, y - 50, C - 4, 28), "E": ("B", x + 3*C + 22, y + C, 28, C - 4),
            "S": ("O", x + C, y + 3*C + 22, C - 4, 28), "W": ("G", x - 50, y + C, 28, C - 4)}
    for c, a, b, w, h in side.values():
        f.p.append(f'<rect x="{a}" y="{b}" width="{w}" height="{h}" rx="4" fill="{COL[c]}" class="ln" '
                   'stroke-width="2" stroke-dasharray="4 3"/>')


def fig_bottom():
    f = Fig(900, 420, "Left: cross built around the bottom centre, all arrows point right. "
                      "After D', all arrows point at the red side and the edges match the sides")
    bottom(f, 110, 175, {"N": "G", "E": "R", "S": "B", "W": "O"}, 90, "a) cross built", "arrows point at the red edge")
    bottom(f, 560, 175, {"N": "R", "E": "B", "S": "O", "W": "G"}, 0, "b) after D'", "edges match the sides")
    f.step(370, 470, 255, "D'")
    f.text(450, 405, "Bottom face seen from below. Dashed: the side centres, which don't move.", 14)
    f.save("bottom.svg")


def fig_side():
    f = Fig(900, 330, "Left: red edge on top, red centre and edge arrows point down. After F2, "
                      "the edge is in the cross and all arrows point up")
    K = "K"
    f.text(200, 70, "a) before: red edge on top,", 16)
    f.text(200, 92, "centre and edge arrows point down", 16)
    f.face(120, 110, [[K, "R", K], [K, "R", K], [K, K, K]], 180)
    f.step(370, 470, 190, "F2")
    f.text(650, 70, "b) after F2: edge in the cross,", 16)
    f.text(650, 92, "all arrows point up", 16)
    f.face(570, 110, [[K, K, K], [K, "R", K], [K, "R", K]], 0)
    f.text(450, 310, "Front face. F2 turns the centre 180°, so start it 180° off.", 14)
    f.save("side.svg")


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
    fig_bottom()
    fig_side()
    fig_icon()
