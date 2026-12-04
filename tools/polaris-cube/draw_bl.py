import os
import math
INK, STAR, BLUE, RED, GREEN = "#1f1f1c", "#f2c230", "#1d5fd0", "#d62828", "#1f8a4c"
W, H = 680, 860
o = []
def text(x, y, s, size=20, bold=False, anchor="middle", fill=INK):
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{fill}">{s}</text>')
def star(cx, cy, R, lab):
    pts = []
    for k in range(8):
        r = R if k % 2 == 0 else R * 0.25
        a = math.radians(k * 45 - 90)
        pts.append(f"{cx + r*math.cos(a):.1f},{cy + r*math.sin(a):.1f}")
    o.append(f'<polygon points="{" ".join(pts)}" fill="{STAR}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    text(cx, cy + 7, lab, 21, True)
text(24, 40, "Point the BL corner at you. You now see 3 stars around it:", 21, True, "start")
cx, cy, d = 340, 370, 175
P = {"front": (cx + d*math.cos(math.radians(-30)), cy + d*math.sin(math.radians(-30))),
     "left": (cx + d*math.cos(math.radians(210)), cy + d*math.sin(math.radians(210))),
     "down": (cx, cy + d)}
for k, (x, y) in P.items():
    star(x, y, 95, k)
hexp = " ".join(f"{cx + 52*math.cos(math.radians(60*j+30)):.1f},{cy + 52*math.sin(math.radians(60*j+30)):.1f}" for j in range(6))
o.append(f'<polygon points="{hexp}" fill="{RED}" stroke="{INK}" stroke-width="3"/>')
text(cx, cy + 9, "BL", 26, True, fill="#ffffff")
def arc(a0, a1, r, col, sweep):
    x0, y0 = cx + r*math.cos(math.radians(a0)), cy + r*math.sin(math.radians(a0))
    x1, y1 = cx + r*math.cos(math.radians(a1)), cy + r*math.sin(math.radians(a1))
    o.append(f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 0 {sweep} {x1:.1f},{y1:.1f}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>')
    t = math.radians(a1 + (90 if sweep else -90))
    n = math.radians(a1)
    ax, ay = math.cos(t), math.sin(t)
    o.append(f'<polygon points="{x1+ax*22:.1f},{y1+ay*22:.1f} {x1+math.cos(n)*14:.1f},{y1+math.sin(n)*14:.1f} {x1-math.cos(n)*14:.1f},{y1-math.sin(n)*14:.1f}" fill="{col}"/>')
arc(0, 70, 290, BLUE, 1)       # clockwise: front -> down
arc(-60, -130, 290, GREEN, 0)  # anticlockwise: front -> left
text(24, 720, "Blue = clockwise: the front star goes down.", 21, True, "start", BLUE)
text(24, 752, "Green = anticlockwise: the front star goes left.", 21, True, "start", GREEN)
text(24, 800, "The up and right stars are not in this half,", 20, False, "start")
text(24, 830, "so turning BL can only send the front star down or left.", 20, False, "start")
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="system-ui,sans-serif">'
       f'<rect width="{W}" height="{H}" fill="#fbfaf7"/>' + "".join(o) + "</svg>")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "bl.svg"), "w").write(svg)
