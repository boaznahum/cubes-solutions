"""The picture of the sessions of all cubes, for Boaz (HOW-TO-MAKE-A-GUIDE.md, "The sessions of a cube").

    python3 tools/sessions/structure.py OUT.svg
"""
import sys

INK, HW, GO = "#334", "#8a3fb0", "#d9480f"
out = []


def box(x, y, w, h, title, text="", fill="#fff", edge=INK, ink="#1a1a2e", dash="", size=30):
    lines = [t for t in text.split("|") if t]
    top = y + h / 2 - len(lines) * 13
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{edge}" stroke-width="3" {dash}/>')
    out.append(f'<text x="{x + w / 2}" y="{top + 10}" font-size="{size}" font-weight="700" fill="{ink}" text-anchor="middle">{title}</text>')
    for i, t in enumerate(lines):
        out.append(f'<text x="{x + w / 2}" y="{top + 40 + i * 27}" font-size="21" fill="{ink}" text-anchor="middle">{t}</text>')


def line(*points, colour=INK, dash="", arrow=""):
    out.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in points)}" fill="none" stroke="{colour}" stroke-width="4" {dash} {arrow}/>')


DASH = 'stroke-dasharray="10 8"'
line((500, 130), (500, 180))
line((500, 300), (500, 1010))
line((260, 390), (260, 345), (740, 345), (740, 390))
box(350, 30, 300, 100, "Boaz", "decides", "#1f3a5f", "#1f3a5f", "#fff")
box(240, 180, 520, 120, "Manager", "this session, one for all cubes|the only one that asks Boaz", "#cfe3ff", "#1f5fbf")
for x, name in ((20, "3x3"), (520, "Bandaged 5x5")):
    out.append(f'<rect x="{x}" y="390" width="460" height="540" rx="20" fill="#f6f7fa" stroke="#aab" stroke-width="2"/>')
    out.append(f'<text x="{x + 230}" y="428" font-size="28" font-weight="700" fill="#556" text-anchor="middle">Cube: {name}</text>')
    line((x + 45, 505), (x + 20, 505), (x + 20, 855), (x + 45, 855))
    line((x + 20, 665), (x + 45, 665))
    line((x + 415, 505), (x + 440, 505), (x + 440, 855), (x + 415, 855))
    box(x + 45, 445, 370, 120, "QA", "tests all three,|keeps all three the same", "#d9f2d9", "#2e8b40")
    box(x + 45, 615, 370, 100, "Guide", "page, pictures, cheat sheets", "#fff3d6", "#c98a00")
    for at, t, s in ((x + 45, "App", "builds the app"), (x + 240, "Video", "makes videos")):
        box(at, 800, 175, 100, t, s, "#fff3d6", "#c98a00")
        line((at + 87, 715), (at + 87, 790), colour=GO, arrow='marker-end="url(#go)"')
        line((at + 87, 900), (at + 87, 1010), colour=HW, dash=DASH)
    out.append(f'<text x="{x + 230}" y="764" font-size="20" fill="{GO}" text-anchor="middle">changes</text>')
for x, y, colour, words in ((270, 336, INK, "reports"), (512, 980, INK, "questions"), (165, 980, HW, "orders"), (665, 980, HW, "orders"), (512, 162, INK, "asks, brings the answer")):
    out.append(f'<text x="{x}" y="{y}" font-size="20" fill="{colour}">{words}</text>')
box(90, 1010, 820, 120, "Hardware session", "one for all cubes, on the computer at home|realistic pictures and videos, each made only once", "#efdcf8", HW)
box(90, 1160, 820, 100, "A new cube", "Boaz activates it; the Manager creates the same four sessions", "#fff", "#889", dash=DASH)
for y, colour, dash, t in ((1300, INK, "", "reports and questions go up, answers come down"), (1335, GO, "", "each change in the guide goes on to the app and the videos"), (1370, HW, DASH, "orders for the hardware session")):
    line((120, y - 7), (180, y - 7), colour=colour, dash=dash)
    out.append(f'<text x="200" y="{y}" font-size="22" fill="#445">{t}</text>')
out.append('<text x="500" y="1420" font-size="23" font-weight="700" fill="#445" text-anchor="middle">They all talk by themselves, through the git inbox where messages are blocked.</text>')
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1450" width="1000" height="1450" font-family="Arial, sans-serif">'
       f'<defs><marker id="go" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="{GO}"/></marker></defs>'
       '<rect width="1000" height="1450" fill="#fff"/>' + "".join(out) + "</svg>\n")
open(sys.argv[1], "w", encoding="utf-8").write(svg)
