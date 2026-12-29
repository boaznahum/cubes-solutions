#!/usr/bin/env python3
"""Logo ideas for Cube Solutions (Boaz, 2026-12-29).

Draws the logo ideas as SVG files and one preview page that shows each
idea big, in a circle (the Gmail crop), small, and next to the name.

    python3 tools/logo/make_logo.py OUT_DIR

Writes OUT_DIR/logo-<id>.svg and OUT_DIR/sheet.html.
"""
import math
import sys
from pathlib import Path

RED, ORANGE, YELLOW = "#ee3f3a", "#ff8c1a", "#ffd21f"
GREEN, BLUE, WHITE = "#3fcf52", "#1c74d9", "#f6f5f0"
PURPLE = "#6a35c9"
INK = "#16171c"
S = 512  # canvas; the art stays inside the circle of radius 256


def svg(body, bg=INK):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}">'
            f'<rect width="{S}" height="{S}" fill="{bg}"/>{body}</svg>')


def tile(x, y, w, h, fill, r=(16, 16, 16, 16)):
    """Rectangle with its own radius per corner: top-left, top-right,
    bottom-right, bottom-left."""
    tl, tr, br, bl = r
    return (f'<path fill="{fill}" d="M{x + tl},{y} H{x + w - tr} '
            f'A{tr},{tr} 0 0 1 {x + w},{y + tr} V{y + h - br} '
            f'A{br},{br} 0 0 1 {x + w - br},{y + h} H{x + bl} '
            f'A{bl},{bl} 0 0 1 {x},{y + h - bl} V{y + tl} '
            f'A{tl},{tl} 0 0 1 {x + tl},{y} Z"/>')


def idea_a():
    """The top of his 2x2: four tiles, round inner corners, the screw."""
    t, g, c = 138, 12, S / 2
    big, out, mid = 62, 26, 14
    x0, x1 = c - g / 2 - t, c + g / 2
    body = (tile(x0, x0, t, t, RED, (out, mid, big, mid)) +
            tile(x1, x0, t, t, ORANGE, (mid, out, mid, big)) +
            tile(x0, x1, t, t, WHITE, (mid, big, mid, out)) +
            tile(x1, x1, t, t, BLUE, (big, mid, out, mid)))
    body += (f'<circle cx="{c}" cy="{c}" r="23" fill="#c9ccd3"/>'
             f'<path d="M{c - 11},{c} H{c + 11} M{c},{c - 11} V{c + 11}" '
             f'stroke="#5b5e66" stroke-width="7" stroke-linecap="round"/>')
    return svg(body)


def poly(points, fill, shrink=0.86, round_=10):
    cx = sum(p[0] for p in points) / len(points)
    cy = sum(p[1] for p in points) / len(points)
    pts = " ".join(f"{cx + (x - cx) * shrink:.1f},{cy + (y - cy) * shrink:.1f}"
                   for x, y in points)
    return (f'<polygon points="{pts}" fill="{fill}" stroke="{fill}" '
            f'stroke-width="{round_}" stroke-linejoin="round"/>')


def idea_b():
    """One cube, three puzzles: 2x2 on top, 3x3 in front, skewb at the
    right. Every face one colour: all of them solved."""
    c, s = S / 2, 178
    k = s * math.sqrt(3) / 2
    T, R, RB = (c, c - s), (c + k, c - s / 2), (c + k, c + s / 2)
    B, LB, L, O = (c, c + s), (c - k, c + s / 2), (c - k, c - s / 2), (c, c)

    def at(o, a, b, u, v):
        return (o[0] + (a[0] - o[0]) * u + (b[0] - o[0]) * v,
                o[1] + (a[1] - o[1]) * u + (b[1] - o[1]) * v)

    def grid(o, a, b, n, fill, shrink):
        out = ""
        for i in range(n):
            for j in range(n):
                q = [at(o, a, b, (i + di) / n, (j + dj) / n)
                     for di, dj in ((0, 0), (1, 0), (1, 1), (0, 1))]
                out += poly(q, fill, shrink, 8)
        return out

    hexagon = " ".join(f"{x:.1f},{y:.1f}" for x, y in (T, R, RB, B, LB, L))
    body = (f'<polygon points="{hexagon}" fill="#2b2c33" stroke="#2b2c33" '
            f'stroke-width="18" stroke-linejoin="round"/>')
    body += grid(L, T, O, 2, YELLOW, 0.87)
    body += grid(L, O, LB, 3, BLUE, 0.82)
    m = [at(O, R, B, u, v) for u, v in ((.5, 0), (1, .5), (.5, 1), (0, .5))]
    body += poly(m, RED, 0.84, 8)
    for corner, i in (((0, 0), 0), ((1, 0), 1), ((1, 1), 2), ((0, 1), 3)):
        tri = [at(O, R, B, *corner), m[i - 1], m[i]]
        body += poly(tri, RED, 0.70, 8)
    return svg(body, "#f6f5f0")


def idea_c():
    """The letter B made of bandaged tiles, like his bandaged 5x5."""
    u, g = 62, 11
    x0, y0 = S / 2 - (4 * u + 3 * g) / 2 + 8, S / 2 - (5 * u + 4 * g) / 2
    p = lambda i: i * (u + g)
    span = lambda n: n * u + (n - 1) * g
    r = 15
    body = tile(x0, y0, u, span(5), BLUE, (r, r, r, r))
    for row, colour in ((0, RED), (2, YELLOW), (4, GREEN)):
        body += tile(x0 + p(1), y0 + p(row), span(2), u, colour, (r, r, r, r))
    half = (span(5) - g) / 2  # two tall tiles close the bowls of the B
    body += tile(x0 + p(3), y0, u, half, ORANGE, (r, 56, 56, r))
    body += tile(x0 + p(3), y0 + half + g, u, half, WHITE, (r, 56, 56, r))
    return svg(body)


IDEAS = [
    ("a", "Your 2x2", "The top of your own 2x2, with its round corners and "
     "the screw in the middle.", idea_a, INK, "#f6f5f0"),
    ("b", "Three puzzles", "One cube with a 2x2 on top, a 3x3 in front and "
     "a skewb on the side. All solved.", idea_b, "#f6f5f0", INK),
    ("c", "Bandaged B", "The letter B built from joined tiles, like your "
     "bandaged 5x5.", idea_c, INK, "#f6f5f0"),
]

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Logo ideas</title>
<meta name="claude:search" content="Three logo ideas for a site of twisty-puzzle solutions. Each idea is shown big, cropped to a circle as a profile picture, small, and next to the name. Pick one to refine.">
<style>
:root{--page:#eceae4;--card:#fbfaf7;--ink:#16171c;--soft:#6c6a63;--line:#d9d6cd;
 --display:"Rubik",system-ui,sans-serif;--body:"Rubik",system-ui,sans-serif;
 color-scheme:light}
/* layout: one card per idea, stacked; inside, the square, then crops, then the name */
*{box-sizing:border-box}
body{margin:0;background:var(--page);color:var(--ink);font-family:var(--body);
 padding:24px 16px 40px}
main{max-width:760px;margin:0 auto;display:flex;flex-direction:column;gap:20px}
h1{font:700 28px/1.15 var(--display);margin:0;text-wrap:balance}
.lead{margin:6px 0 0;color:var(--soft);font-size:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;
 padding:18px;display:flex;flex-direction:column;gap:16px}
h2{font:700 21px/1.2 var(--display);margin:0}
h2 span{display:inline-block;background:var(--ink);color:#fff;border-radius:8px;
 padding:2px 10px;margin-right:8px}
.card p{margin:4px 0 0;color:var(--soft);font-size:15px;max-width:60ch}
.row{display:flex;flex-wrap:wrap;gap:18px;align-items:flex-end}
.row figure{margin:0;display:flex;flex-direction:column;gap:6px;align-items:center}
figcaption{font-size:12px;color:var(--soft)}
svg{display:block}
.sq svg{width:200px;height:200px;border-radius:26px}
.c1 svg{width:120px;height:120px;border-radius:50%}
.c2 svg{width:44px;height:44px;border-radius:50%}
.c3 svg{width:28px;height:28px;border-radius:50%}
.wide{display:flex;align-items:center;gap:14px;border-radius:14px;padding:14px 20px;
 font:700 30px/1 var(--display);letter-spacing:-.01em;flex-wrap:wrap}
.wide svg{width:64px;height:64px;border-radius:14px}
</style>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;700&display=swap">
</head><body><main>
<header><h1>Logo ideas</h1>
<p class="lead">Three directions. The circles show how Gmail will crop it.</p></header>
__CARDS__
</main></body></html>
"""

CARD = """<section class="card"><div><h2><span>__ID__</span>__NAME__</h2><p>__TEXT__</p></div>
<div class="row"><figure class="sq">__SVG__<figcaption>Square</figcaption></figure>
<figure class="c1">__SVG__<figcaption>Gmail</figcaption></figure>
<figure class="c2">__SVG__<figcaption>Small</figcaption></figure>
<figure class="c3">__SVG__<figcaption>Tiny</figcaption></figure></div>
<div class="wide" style="background:__BG__;color:__FG__">__SVG__Cube Solutions</div>
</section>"""


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    cards = ""
    for id_, name, text, draw, bg, fg in IDEAS:
        art = draw()
        (out / f"logo-{id_}.svg").write_text(art)
        card = CARD
        for key, val in (("__ID__", id_.upper()), ("__NAME__", name),
                         ("__TEXT__", text), ("__SVG__", art),
                         ("__BG__", bg), ("__FG__", fg)):
            card = card.replace(key, val)
        cards += card
    (out / "sheet.html").write_text(PAGE.replace("__CARDS__", cards))


if __name__ == "__main__":
    main()
