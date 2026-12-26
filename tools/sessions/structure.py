"""The picture of the sessions of all cubes (HOW-TO-MAKE-A-GUIDE.md, "The sessions of a cube").

    python3 tools/sessions/structure.py OUT.svg
"""
import sys

INK, HW = "#334", "#8a3fb0"
DASH = 'stroke-dasharray="10 8"'
out = []


def box(x, y, w, h, title, text="", fill="#fff", edge=INK, ink="#1a1a2e", dash="", size=30):
    lines = [t for t in text.split("|") if t]
    top = y + h / 2 - len(lines) * 13
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{edge}" stroke-width="3" {dash}/>')
    out.append(f'<text x="{x + w / 2}" y="{top + 10}" font-size="{size}" font-weight="700" fill="{ink}" text-anchor="middle">{title}</text>')
    for i, t in enumerate(lines):
        out.append(f'<text x="{x + w / 2}" y="{top + 40 + i * 27}" font-size="21" fill="{ink}" text-anchor="middle">{t}</text>')


def line(*points, colour=INK, dash=""):
    out.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in points)}" fill="none" stroke="{colour}" stroke-width="4" {dash}/>')


line((500, 130), (500, 180))
line((500, 300), (500, 345))
line((240, 390), (240, 345), (760, 345), (760, 390))
box(350, 30, 300, 100, "Boaz", "decides", "#1f3a5f", "#1f3a5f", "#fff")
box(240, 180, 520, 120, "Manager", "this session, one for all cubes|the only one that asks Boaz", "#cfe3ff", "#1f5fbf")
for x, name, side, lane in ((20, "3x3", 410, 485), (540, "Bandaged 5x5", 30, 515)):
    out.append(f'<rect x="{x}" y="390" width="440" height="390" rx="20" fill="#f6f7fa" stroke="#aab" stroke-width="2"/>')
    out.append(f'<text x="{x + 220}" y="428" font-size="28" font-weight="700" fill="#556" text-anchor="middle">Cube: {name}</text>')
    line((x + side, 505), (lane, 505), (lane, 850), colour=HW, dash=DASH)
    line((x + 220, 565), (x + 220, 620))
    line((x + 82, 620), (x + 82, 590), (x + 358, 590), (x + 358, 620))
    box(x + 30, 445, 380, 120, "QA", "gives the work to the three,|tests it, reports to the manager", "#d9f2d9", "#2e8b40")
    for at, title, text in ((20, "Guide", "page,|pictures,|sheets"), (158, "App", "builds|the app"), (296, "Video", "makes|the videos")):
        box(x + at, 620, 124, 140, title, text, "#fff3d6", "#c98a00", size=27)
box(90, 850, 820, 120, "Hardware session", "one for all cubes, on the computer at home|realistic pictures and videos, each made only once", "#efdcf8", HW)
box(90, 1000, 820, 100, "A new cube", "Boaz activates it; the Manager creates the same four sessions", "#fff", "#889", dash=DASH)
for y, colour, dash, text in ((1150, INK, "", "work and answers go down, reports and questions go up"), (1190, HW, DASH, "the QA orders pictures and videos for its App and Video")):
    line((120, y - 7), (180, y - 7), colour=colour, dash=dash)
    out.append(f'<text x="200" y="{y}" font-size="22" fill="#445">{text}</text>')
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1220" width="1000" height="1220" font-family="Arial, sans-serif">'
       '<rect width="1000" height="1220" fill="#fff"/>' + "".join(out) + "</svg>\n")
open(sys.argv[1], "w", encoding="utf-8").write(svg)
