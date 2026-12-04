import os
import math
STEPS = ["TR", "BL", "TR", "TL", "BL'", "TL'", "TR'", "BL'"]
CORNER = {"TL": (-1, -1), "TR": (1, -1), "BL": (-1, 1), "BR": (1, 1)}
INK, GREY, STAR, BLUE = "#1f1f1c", "#d8d6cf", "#f2c230", "#1d5fd0"
W, H = 680, 1010
o = []
def text(x, y, s, size=18, bold=False, anchor="start", fill=INK):
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{fill}">{s}</text>')
text(24, 40, "Swap front ↔ up (and left ↔ right)", 24, True)
text(24, 70, "Turning position. One star faces you the whole time.", 17)
# big diagram
cx, cy = 340, 330
for k, (qx, qy) in CORNER.items():
    bx, by = cx + qx*105, cy + qy*105
    hexp = " ".join(f"{bx + 62*math.cos(math.radians(60*j)):.1f},{by + 62*math.sin(math.radians(60*j)):.1f}" for j in range(6))
    o.append(f'<polygon points="{hexp}" fill="{GREY}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    text(bx, by + 11, k, 32, True, "middle")
pts = []
for k in range(8):
    r = 185 if k % 2 == 0 else 40
    a = math.radians(k * 45 - 90)
    pts.append(f"{cx + r*math.cos(a):.1f},{cy + r*math.sin(a):.1f}")
o.append(f'<polygon points="{" ".join(pts)}" fill="{STAR}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
text(cx, cy + 7, "front", 20, True, "middle")
for s, (vx, vy), lab in (("↑", (0, -1), "up"), ("↓", (0, 1), "down"), ("←", (-1, 0), "left"), ("→", (1, 0), "right")):
    x, y = cx + vx*250, cy + vy*218
    text(x, y + 10, lab, 22, True, "middle", "#6b6a64")
# rules
y0 = 590
text(24, y0, "TR", 18, True)
text(70, y0, "= point that corner at you, turn the half nearest you one click", 17)
text(70, y0 + 24, "clockwise (as you look at the corner).", 17)
text(24, y0 + 54, "TR'", 18, True, fill=BLUE)
text(70, y0 + 54, "= the same, anticlockwise.", 17)
# algorithm chips
y1, cw, gap = 680, 72, 10
x0 = (W - (8*cw + 7*gap)) / 2
for i, c in enumerate(STEPS):
    x = x0 + i*(cw + gap)
    o.append(f'<rect x="{x}" y="{y1}" width="{cw}" height="100" rx="10" fill="#ffffff" stroke="{INK}" stroke-width="2.5"/>')
    text(x + cw/2, y1 + 24, str(i + 1), 16, False, "middle", "#6b6a64")
    text(x + cw/2, y1 + 72, c, 28, True, "middle", BLUE if "'" in c else INK)
text(W/2, y1 + 150, "TR  BL  TR  TL  BL'  TL'  TR'  BL'", 26, True, "middle")
text(24, y1 + 220, "Result:", 18, True)
text(100, y1 + 220, "front ↔ up and left ↔ right swap.", 18)
text(100, y1 + 248, "Down, back and all corners stay as they were.", 18)
text(24, y1 + 290, "Checked on the computer model; not yet tried on the puzzle.", 15, fill="#6b6a64")
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="system-ui,sans-serif">'
       f'<rect width="{W}" height="{H}" fill="#fbfaf7"/>' + "".join(o) + "</svg>")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "card.svg"), "w").write(svg)
