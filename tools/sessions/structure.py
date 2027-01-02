"""The picture of the sessions of all cubes (how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md, "The sessions of a cube"), tall, to be read on a phone.

    python3 tools/sessions/structure.py tools/sessions/structure.svg
    python3 tools/sessions/structure.py OUT.svg --open "2x2 QA,2x2 Video,Skewb QA"

The second line is for the chat: the sessions that are not named there are grey, "closed".
"""
import argparse

args = argparse.ArgumentParser()
args.add_argument("out")
args.add_argument("--open", default=None)
args = args.parse_args()
OPEN = None if args.open is None else {n.strip() for n in args.open.split(",")}
INK, HW = "#334", "#8a3fb0"
out = []


def text(x, y, t, size=22, ink="#1a1a2e", weight=400):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{ink}" text-anchor="middle">{t}</text>')


def box(x, y, w, h, title, lines=(), fill="#fff", edge=INK, ink="#1a1a2e", key=None, size=28):
    closed = OPEN is not None and key is not None and key not in OPEN
    if closed:
        fill, edge, ink, lines = "#ececec", "#999", "#6a6a6a", ("closed",)
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{edge}" stroke-width="3"/>')
    top = y + h / 2 - len(lines) * 12 + 9
    text(x + w / 2, top, title, size, ink, 700)
    for i, t in enumerate(lines):
        text(x + w / 2, top + 28 + i * 24, t, 19, ink)


def line(*points, colour=INK):
    out.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in points)}" fill="none" stroke="{colour}" stroke-width="4"/>')


CUBES = (("3x3", ("Guide", "App", "Video")), ("2x2", ("Guide", "App", "Video")), ("Bandaged 5x5", ("Guide", "App", "Video")),
         ("Skewb", ("Guide", "App", "Video")), ("Polaris", ("Guide", "App", "Video")), ("Five Axis 5x5", ("Guide",)))
W, TOP, ROW = 470, 390, 280
line((500, 110), (500, 150))
line((500, 260), (500, TOP + 2 * ROW + 85))                     # the trunk: the manager to every QA
line((760, 205), (790, 205))
box(350, 20, 300, 90, "Boaz", ("decides",), "#1f3a5f", "#1f3a5f", "#fff")
box(240, 150, 520, 110, "Manager", ("opens the QAs; the only one that asks Boaz",), "#cfe3ff", "#1f5fbf", key="Manager")
box(790, 150, 190, 110, "Infra", ("shared code",), "#d5f3f1", "#148f87", key="Infra")
out.append('<rect x="230" y="295" width="540" height="38" fill="#fff"/>')
text(500, 320, "each QA opens its own team, and tests its work", 22, "#445")
for i, (cube, team) in enumerate(CUBES):
    x, y = 10 + (i % 2) * (W + 40), TOP + (i // 2) * ROW
    line((500, y + 85), (x + W if i % 2 == 0 else x, y + 85))
    out.append(f'<rect x="{x}" y="{y}" width="{W}" height="250" rx="18" fill="#f6f7fa" stroke="#aab" stroke-width="2"/>')
    text(x + W / 2, y + 34, cube, 27, "#334", 700)
    step, first = 155, x + (W - len(team) * 155 + 10) / 2
    line((x + W / 2, y + 130), (x + W / 2, y + 150))
    if len(team) > 1:
        line((first + 72, y + 165), (first + 72, y + 150), (first + 72 + 2 * step, y + 150), (first + 72 + 2 * step, y + 165))
    line((x + W / 2, y + 150), (x + W / 2, y + 165))
    box(x + 60, y + 48, W - 120, 82, "QA", (), "#d9f2d9", "#2e8b40", key=f"{cube} QA")
    for k, job in enumerate(team):
        box(first + k * step, y + 165, 145, 72, job, (), "#fff3d6", "#c98a00", key=f"{cube} {job}", size=25)
Y = TOP + 3 * ROW + 40
box(10, Y, 580, 110, "Computer at home", ("draws pictures and videos; App and Video order,", "through the git inbox"), "#efdcf8", HW, key="Home")
box(640, Y, 350, 110, "Google reserve", ("if the home one fails",), "#fff", HW, key="Google")
line((590, Y + 55), (640, Y + 55), colour=HW)
H = Y + 140
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {H}" width="1000" height="{H}" font-family="Arial, sans-serif">'
       f'<rect width="1000" height="{H}" fill="#fff"/>' + "".join(out) + "</svg>\n")
open(args.out, "w", encoding="utf-8").write(svg)
