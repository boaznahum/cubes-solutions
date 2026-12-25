"""One case of the white cross as a picture for a chat: the case, a cube before each turn with arrows on the layer that turns,
and the end. White on top; the edge of the front colour is the one to solve.

    python3 tools/beginner-3x3/case_picture.py OUT.png "TITLE" "MOVES" [orange|red|green|blue] [WORDS | WORDS ...]

MOVES bring the edge home; the case is found by undoing them on a cube whose cross is done. WORDS: one text per turn.
Pink outline: the edge. Needs Playwright's Chromium.
"""
import math
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "guides", "beginner-3x3"))
import figures as G  # noqa: E402
import model as M  # noqa: E402

out, title, moves = sys.argv[1:4]
front = sys.argv[4] if len(sys.argv) > 4 else "orange"
words = [w.strip() for w in sys.argv[5].split("|")] if len(sys.argv) > 5 else []
turns = moves.split()
hold = next(h for h in ("x2", "x2 y", "x2 y2", "x2 y'") if M.centre(M.run(h), (0, 0, 1)) == front)
edge = frozenset({"white", front})
states = [M.run(hold + " " + M.inverse(moves))]
for t in turns:
    states.append(M.run(t, states[-1]))
assert M.fits(states[-1], M.pos("UF")) and all(M.fits(states[k], M.pos(e)) for k in (0, -1) for e in ("UR", "UB", "UL"))


def turn_arrows(f, mv, x, y, s):
    ax, sg = {**M.FACES, **M.SLICES}[mv[0]]
    w = [0, 0, 0]
    w[ax] = sg if mv.endswith("'") else -sg
    for n in G.VIEW:
        if n[ax]:
            continue
        p = [sg if k == ax else n[k] for k in range(3)]             # the middle sticker of the strip
        c = [p[k] + 0.5 * n[k] for k in range(3)]
        v = (w[1] * c[2] - w[2] * c[1], w[2] * c[0] - w[0] * c[2], w[0] * c[1] - w[1] * c[0])
        k = next(i for i in range(3) if i != ax and not n[i])
        v = [math.copysign(1.05, v[i]) if i == k else 0 for i in range(3)]
        a, b = (G.proj([c[i] + q * v[i] for i in range(3)], x, y, s) for q in (-1, 1))
        t = math.atan2(b[1] - a[1], b[0] - a[0])
        line = f"M{a[0]:.1f},{a[1]:.1f} L{b[0] - 12 * math.cos(t):.1f},{b[1] - 12 * math.sin(t):.1f}"
        head = " L".join(f"{b[0] - r * math.cos(t + d):.1f},{b[1] - r * math.sin(t + d):.1f}" for r, d in ((0, 0), (22, .5), (22, -.5)))
        f.p.append(f'<path d="{line}" stroke="#fff" stroke-width="13" stroke-linecap="round"/><path d="M{head} Z" fill="#fff" stroke="#fff" '
                   f'stroke-width="7" stroke-linejoin="round"/><path d="{line}" stroke="#1f62c8" stroke-width="7"/><path d="M{head} Z" fill="#1f62c8"/>')


G.STYLE = G.STYLE.replace("#f08a24", "#ff2fa0").split("@media")[0] + "</style>"
G.HEX.update(orange="#ff8a1c", grey="#bdbbb4")
W, H, S = 330, 350, 44
f = G.Fig(2 * W, H * G.rows(len(states) + 1, 2) + 60, title)
f.p.append(f'<rect width="{f.w}" height="{f.h}" fill="#fff"/>')
f.text(W, 38, title, 23, True)
for i, st in enumerate([states[0]] + states, -1):
    x, y = G.cell(i + 1, len(states) + 1, 2, W, H)
    y += 60
    last = i == len(turns)
    f.text(x, y + 30, "The case" if i < 0 else "Done" if last else f"{i + 1}.  {turns[i]}", 25, True)
    f.text(x, y + 54, "pink: the edge to solve" if i < 0 else "the edge is in its place" if last else (words[i] if i < len(words) else ""), 16, cls="muted")
    G.cube(f, st, x, y + 200, S, track=(M.where(st, edge),), show=G.white_cross)
    f.text(x - 1.5 * S * G.C30 - 18, y + 200 + 1.5 * S * 1.75, "front", 15, cls="muted")
    if 0 <= i < len(turns):
        turn_arrows(f, turns[i], x, y + 200, S)
with tempfile.TemporaryDirectory() as d:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{f.w}" height="{f.h}">{G.STYLE}' + "".join(f.p) + "</svg>"
    open(d + "/a.html", "w").write(f'<body style="margin:0">{svg}')
    open(d + "/a.cjs", "w").write(f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch(),p=await b.newPage({{viewport:{{width:{f.w},height:{f.h}}},"
                                  f"deviceScaleFactor:2}});await p.goto('file://{d}/a.html');await p.screenshot({{path:{out!r}}});await b.close()}})()")
    subprocess.run(["node", d + "/a.cjs"], check=True)
print("the case from a cube with its cross done:", M.inverse(moves))
