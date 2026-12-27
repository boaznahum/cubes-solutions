"""The picture of the sessions of all cubes (HOW-TO-MAKE-A-GUIDE.md, "The sessions of a cube").

    python3 tools/sessions/structure.py tools/sessions/structure.svg --missing "3x3 Video"
    python3 tools/sessions/structure.py OUT.svg --prompts "hw,Bandaged 5x5 Video,Bandaged 5x5 Guide" --missing "3x3 Video"

The second line is for the chat: a red number on each session that waits for a prompt from Boaz, in this order; grey for one that doesn't exist yet.
"""
import argparse

INK, HW, ASK = "#334", "#8a3fb0", "#d62828"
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


C, W0, STEP = 830, 370, 390                                      # the middle of the manager; a cube: its width, and to the next one
CUBES = [(60 + i * STEP, name) for i, name in enumerate(("3x3", "Bandaged 5x5", "Skewb", "Polaris"))]
MIDS = [x + W0 // 2 for x, _ in CUBES]
line((C, 130), (C, 180))
line((C, 300), (C, 345))
line((MIDS[0], 390), (MIDS[0], 345), (MIDS[-1], 345), (MIDS[-1], 390))
for m in MIDS[1:-1]:
    line((m, 345), (m, 390))
line((C + 260, 240), (1230, 240))
line((330, 910), (25, 910), (25, 240), (C - 260, 240), colour=ASK, dash=DASH)
box(C - 150, 30, 300, 100, "Boaz", "decides", "#1f3a5f", "#1f3a5f", "#fff")
box(C - 260, 180, 520, 120, "Manager", "one for all cubes; the only one that|asks Boaz, and rings the iPhone", "#cfe3ff", "#1f5fbf")
box(1230, 180, 370, 120, "Cube infra", "the shared code of all apps;|every QA tests it", "#d5f3f1", "#148f87")
for x, name in CUBES:
    out.append(f'<rect x="{x}" y="390" width="{W0}" height="390" rx="20" fill="#f6f7fa" stroke="#aab" stroke-width="2"/>')
    out.append(f'<text x="{x + W0 / 2}" y="428" font-size="28" font-weight="700" fill="#556" text-anchor="middle">Cube: {name}</text>')
    for at in (185, 305):
        line((x + at, 760), (x + at, 805), colour=HW, dash=DASH)
    line((x + 185, 565), (x + 185, 620))
    line((x + 65, 620), (x + 65, 590), (x + 305, 590), (x + 305, 620))
    box(x + 15, 445, 340, 120, "QA", "gives the work to the three,|tests it, reports to the manager", "#d9f2d9", "#2e8b40")
    for at, title, text in ((10, "Guide", "page,|pictures,|sheets"), (130, "App", "builds|the app"), (250, "Video", "makes|the videos")):
        if f"{name} {title}" in MISSING:
            box(x + at, 620, 110, 140, title, "not there|yet", "#eee", "#999", "#777", DASH, size=27)
        else:
            box(x + at, 620, 110, 140, title, text, "#fff3d6", "#c98a00", size=27)
        badge(f"{name} {title}", x + at + 98, 624)
line((MIDS[0], 805), (CUBES[-1][0] + 305, 805), colour=HW, dash=DASH)
line((640, 805), (640, 850), colour=HW, dash=DASH)
box(330, 850, 620, 120, "Hardware session", "one for all cubes, on the computer at home;|keeps the queue and draws pictures and videos", "#efdcf8", HW)
badge("hw", 938, 854)
box(1030, 850, 300, 120, "Reserve", "in Google Cloud, if the|one at home fails", "#fff", HW, dash=DASH, size=27)
line((950, 910), (1030, 910), colour=HW, dash=DASH)
box(100, 1010, 700, 110, "A new cube", "Boaz activates it; the manager creates|the same four sessions", "#fff", "#889", dash=DASH)
box(830, 1010, 700, 110, "A new session for an old one", "Boaz writes only: You are the 3x3 QA.|It finds its branch, its memory and its talks", "#fff", "#889", dash=DASH)
for y, colour, dash, text in ((1170, INK, "", "work and answers go down, reports and questions go up"),
                              (1210, HW, DASH, "App and Video order pictures and videos (the Polaris guide too)"),
                              (1250, ASK, DASH, "every question of the computer at home for Boaz goes to the manager")):
    line((120, y - 7), (180, y - 7), colour=colour, dash=dash)
    out.append(f'<text x="200" y="{y}" font-size="22" fill="#445">{text}</text>')
if PROMPTS:
    out.append('<circle cx="150" cy="1283" r="16" fill="#d62828"/><text x="200" y="1290" font-size="22" fill="#445">waits for a prompt from Boaz, in this order</text>')
H = 1320 if PROMPTS else 1280
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1630 ' f'{H}" width="1630" height="{H}" font-family="Arial, sans-serif">'
       f'<rect width="1630" height="{H}" fill="#fff"/>' + "".join(out) + "</svg>\n")
open(args.out, "w", encoding="utf-8").write(svg)
