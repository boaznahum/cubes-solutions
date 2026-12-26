"""The picture of the sessions of all cubes (HOW-TO-MAKE-A-GUIDE.md, "The sessions of a cube").

    python3 tools/sessions/structure.py OUT.svg
    python3 tools/sessions/structure.py OUT.svg --prompts "hw,Bandaged 5x5 Video,Bandaged 5x5 Guide" --missing "3x3 Video"

The second line is for the chat: a red number on each session that waits for a prompt from Boaz, in this order; grey for one that doesn't exist yet.
"""
import argparse

INK, HW = "#334", "#8a3fb0"
DASH = 'stroke-dasharray="10 8"'
out = []
args = argparse.ArgumentParser()
args.add_argument("out")
args.add_argument("--prompts", default="")
args.add_argument("--missing", default="")
args = args.parse_args()
PROMPTS, MISSING = ([n for n in v.split(",") if n] for v in (args.prompts, args.missing))


def box(x, y, w, h, title, text="", fill="#fff", edge=INK, ink="#1a1a2e", dash="", size=30):
    lines = [t for t in text.split("|") if t]
    top = y + h / 2 - len(lines) * 13
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{edge}" stroke-width="3" {dash}/>')
    out.append(f'<text x="{x + w / 2}" y="{top + 10}" font-size="{size}" font-weight="700" fill="{ink}" text-anchor="middle">{title}</text>')
    for i, t in enumerate(lines):
        out.append(f'<text x="{x + w / 2}" y="{top + 40 + i * 27}" font-size="21" fill="{ink}" text-anchor="middle">{t}</text>')


def badge(name, x, y):
    if name in PROMPTS:
        out.append(f'<circle cx="{x}" cy="{y}" r="24" fill="#d62828" stroke="#fff" stroke-width="4"/>')
        out.append(f'<text x="{x}" y="{y + 10}" font-size="28" font-weight="700" fill="#fff" text-anchor="middle">{PROMPTS.index(name) + 1}</text>')


def line(*points, colour=INK, dash=""):
    out.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in points)}" fill="none" stroke="{colour}" stroke-width="4" {dash}/>')


line((500, 130), (500, 180))
line((500, 300), (500, 345))
line((240, 390), (240, 345), (760, 345), (760, 390))
box(350, 30, 300, 100, "Boaz", "decides", "#1f3a5f", "#1f3a5f", "#fff")
box(240, 180, 520, 120, "Manager", "this session, one for all cubes|the only one that asks Boaz", "#cfe3ff", "#1f5fbf")
for x, name in ((20, "3x3"), (540, "Bandaged 5x5")):
    out.append(f'<rect x="{x}" y="390" width="440" height="390" rx="20" fill="#f6f7fa" stroke="#aab" stroke-width="2"/>')
    out.append(f'<text x="{x + 220}" y="428" font-size="28" font-weight="700" fill="#556" text-anchor="middle">Cube: {name}</text>')
    for at in (220, 358):
        line((x + at, 760), (x + at, 805), colour=HW, dash=DASH)
    line((x + 220, 565), (x + 220, 620))
    line((x + 82, 620), (x + 82, 590), (x + 358, 590), (x + 358, 620))
    box(x + 30, 445, 380, 120, "QA", "gives the work to the three,|tests it, reports to the manager", "#d9f2d9", "#2e8b40")
    for at, title, text in ((20, "Guide", "page,|pictures,|sheets"), (158, "App", "builds|the app"), (296, "Video", "makes|the videos")):
        if f"{name} {title}" in MISSING:
            box(x + at, 620, 124, 140, title, "not there|yet", "#eee", "#999", "#777", DASH, size=27)
        else:
            box(x + at, 620, 124, 140, title, text, "#fff3d6", "#c98a00", size=27)
        badge(f"{name} {title}", x + at + 112, 624)
box(60, 850, 600, 120, "Hardware session", "one for all cubes, on the computer at home; keeps the|queue; two cubes in the queue: it asks who goes first", "#efdcf8", HW)
line((240, 805), (898, 805), colour=HW, dash=DASH)
line((360, 805), (360, 850), colour=HW, dash=DASH)
badge("hw", 648, 854)
box(700, 850, 240, 120, "Reserve", "in Google Cloud, if the|one at home fails", "#fff", HW, dash=DASH, size=27)
line((660, 910), (700, 910), colour=HW, dash=DASH)
box(90, 1000, 820, 100, "A new cube", "Boaz activates it; the Manager creates the same four sessions", "#fff", "#889", dash=DASH)
for y, colour, dash, text in ((1150, INK, "", "work and answers go down, reports and questions go up"), (1190, HW, DASH, "App and Video order pictures and videos")):
    line((120, y - 7), (180, y - 7), colour=colour, dash=dash)
    out.append(f'<text x="200" y="{y}" font-size="22" fill="#445">{text}</text>')
if PROMPTS:
    out.append('<circle cx="150" cy="1223" r="16" fill="#d62828"/><text x="200" y="1230" font-size="22" fill="#445">waits for a prompt from Boaz, in this order</text>')
H = 1260 if PROMPTS else 1220
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 ' f'{H}" width="1000" height="{H}" font-family="Arial, sans-serif">'
       f'<rect width="1000" height="{H}" fill="#fff"/>' + "".join(out) + "</svg>\n")
open(args.out, "w", encoding="utf-8").write(svg)
