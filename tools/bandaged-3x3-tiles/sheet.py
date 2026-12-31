"""Writes both cheat sheets of the bandaged 3x3: cheat-sheet.html and cheat-sheet-bw.html (#245). The text is here, every
sequence and every place comes from model.py and figures.py.

    python3 -B tools/bandaged-3x3-tiles/sheet.py        then: node tools/cheat-sheet-fit.js bandaged-3x3-tiles
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "..", "guides", "bandaged-3x3-tiles")
sys.path[:0] = [GUIDE, HERE]
import figures as F  # noqa: E402
import model as M  # noqa: E402
from page import V  # noqa: E402

N, C = F.NUMBER, M.CIRCLES
code = lambda s: f"<code>{s}</code>"
NAME = {"white-green": "White-green", "yellow": "Yellow", "last": "Last"}
named = lambda c: NAME[c.removesuffix(" back")] + (" backwards" if c.endswith("back") else "")
short = lambda p: p.replace("yellow", "Y").replace("white", "W").replace("green", "G").replace("blue", "B").replace("orange", "O").replace("red", "R").replace("-", "")
long = lambda p: f"{p} ({N[p]})"


def ways(step, pair, goal):
    """The table of one part of a step: where the pair lies, the circle, where it is then."""
    out = {}
    for _, want, circle, pairs, _ in F.CASES[step]:
        at, to = want[pair], F.where(M.run(C[circle], F.lying(want)), pair)
        out.setdefault((circle, to), []).append(N[at])
    rows = [(sorted(at), circle, N[to], to == goal) for (circle, to), at in out.items()]
    rows.sort(key=lambda r: (not r[3], r[2] != N[M.YGR], r[0]))
    return "".join(f"<tr><td><b>{', '.join(map(str, at))}</b></td><td>{named(c)}</td><td>{'✓ ' if done else ''}{to}</td></tr>" for at, c, to, done in rows)


def table(rows):
    return f'<table><tr><th>at</th><th>circle</th><th>then at</th></tr>{rows}</table>'


def four(step):
    want, circles, second, _, _ = F.IN_THE_WAY[step]
    return f"<p>At <b>{N[want[second]]}</b>: " + ", ".join(named(c).lower() for c in circles) + f". Then it is at {N[M.YGR if step == '2' else M.YBO]}.</p>"


def last_step():
    return " ".join(f"At <b>{N[want[M.YGR]]}</b>: {named(circle).lower()}." for _, want, circle, _, _ in F.CASES["4"])


def circle_card(c, bw):
    a, b, d = (N[p] for p in F.ROUND[c])
    img = f'<img src="img/{"bw-" if bw else ""}round-{c}.svg?v={V}" alt="The {c} circle sends the pair at {a} to {b}, that one to {d}, that one to {a}">'
    return f'''<section class="cheat-card">
      <h2>{NAME[c]} circle: {a} → {b} → {d} →</h2>
      <p>{code(C[c])}</p>
      {img}
      <p>Backwards:<br>{code(C[c + " back"])}</p>
    </section>'''


def advanced():
    out = []
    for word, (p, rows) in zip(("First", "Second", "Third", "Fourth", "Fifth"), M.JAAP.items()):
        every = {**rows, **{at: s for (q, at), s in M.JAAP_FIRST.items() if q == p}}
        lis = ""
        for at in sorted(every, key=N.get):
            home = {b: b for b in list(M.JAAP)[:list(M.JAAP).index(p)]}
            to = F.where(M.run(every[at], F.lying({**home, p: at})), p)
            lis += f"<li><b>{N[at]}</b> {code(every[at])}{'' if to == p else f' <span>then at {N[to]}</span>'}</li>"
        out.append(f"<div><p><strong>{word}: {short(p)} to {N[p]}.</strong> It lies at:</p><ul>{lis}</ul></div>")
    return "\n        ".join(out)


def sheet(bw):
    pic = lambda n: f'img/{"bw-" if bw else ""}{n}.svg?v={V}'
    colour = lambda f: M.COLOUR[f]
    lists = "".join(f"<tr><td>{who}</td><td>{', '.join(colour(g) for g in M.ARM_LIST[f])}</td></tr>" for who, f in (("white", "U"), ("orange", "R"), ("blue, green", "F")))
    assert M.ARM_LIST["F"] == M.ARM_LIST["B"]
    order = " before ".join(colour(f) for f in M.SIDE_ORDER)
    places = ", ".join(f"<b>{k}</b> {short(p)}" for p, k in N.items())
    legend = ("W white, Y yellow, B blue, G green, R red, O orange. <strong>Grey</strong> = doesn't matter now. "
              "<strong>Arrow</strong> = where a pair goes." if bw else "<strong>Grey</strong> = doesn't matter now. <strong>Purple arrow</strong> = where a pair goes. <strong>WGR</strong> = the white-green-red pair.")
    name = "Bandaged 3x3 with 2x1 tiles cheat sheet"
    file = "cheat-sheet-bw.html" if bw else "cheat-sheet.html"
    other = '<a class="print-btn" href="cheat-sheet.html">In colour</a>' if bw else '<a class="print-btn" href="cheat-sheet-bw.html">Black and white</a>'
    a2, g2, a3, g3 = M.WGR, M.WGO, M.YGO, M.YBR
    return f"""<!doctype html>
<!-- Written by tools/bandaged-3x3-tiles/sheet.py: change the text there. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bandaged 3x3 with 2x1 Tiles Cheat Sheet{" (black and white)" if bw else ""}</title>
<meta name="description" content="The bandaged 3x3 with long 2x1 tiles (Bicube) on one {"page for a black-and-white printer, with letters for the colours" if bw else "printable page"}: the rule for the shape, the three circles, and the 19 sequences of the advanced way.">
<link rel="canonical" href="https://boaznahum.github.io/cubes-solutions/guides/bandaged-3x3-tiles/{file}">
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/style.css">
<style>
  .lead2 {{ font-size: .92rem; margin: 4px 0 10px; }} h1 small {{ font-size: .6em; font-weight: 600; }}
  .cheat-card img {{ max-width: 300px; }}
  .cheat-card ul, .cheat-card ol {{ margin: 4px 0; padding-left: 20px; }}
  .adv {{ margin-top: 10px; }} .adv ul {{ list-style: none; padding: 0; }} .adv li {{ margin: 3px 0; }} .adv li span {{ margin-left: 6px; }}
  .adv .all {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(min(280px, 100%), 1fr)); gap: 4px 16px; }}
  @media print {{
    body.cheat {{ font-size: 8.5pt; }} .lead2 {{ font-size: 8pt; margin: 2px 0 5px; }}
    .cheat-grid {{ display: block; columns: 3; column-gap: 6px; padding-right: 1px; }}
    .cheat-card {{ margin-bottom: 5px; font-size: 8pt; line-height: 1.28; padding: 4px 6px; }}
    .cheat-card h2 {{ font-size: 10pt; margin: 0 0 2px; }} .cheat-card p {{ margin: 2px 0; }} .cheat-card code {{ font-size: 7.2pt; padding: 0 1px; }}
    .cheat-card img {{ max-width: 68%; margin: 1px auto; }}
    .cheat-card ul, .cheat-card ol {{ margin: 2px 0; padding-left: 14px; }}
    .cheat-card td, .cheat-card th {{ padding: 0 4px; }} .cheat-card table {{ margin: 2px 0; }}
    .cheat-card.strip {{ column-span: all; }}
    .adv {{ margin: 0; }} .cheat-card.adv ul {{ padding: 0; }} .adv li {{ margin: 0; }} .adv .all {{ display: block; columns: 3; column-gap: 8px; }} .adv .all div {{ break-inside: avoid; }}
    .adv code {{ font-size: 7pt; padding: 0; background: none; border: 0; white-space: nowrap; }}
  }}
</style>
</head>
<body class="cheat phone-fit">
<main>
  <div class="crumb"><a href="./">← Bandaged 3x3 guide</a><button type="button" class="print-btn" onclick="window.print()">Print</button>{other}</div>
  <div class="title"><img class="logo" src="../assets/logo/logo-round-{"gray-" if bw else ""}96.png" width="30" height="30" alt=""><h1>{name}{" <small>(black and white)</small>" if bw else ""}</h1></div>
  <p class="lead2">{legend} Beside the cube: the back, seen through it.</p>

  <div class="cheat-grid">
    <section class="cheat-card strip">
      <h2>Hold it and the turns</h2>
      <p><strong>White on top, blue in front, orange on the right,</strong> all the time. {code("U F R B")}: top, front, right, back, clockwise as you look at that side. {code("'")} the other way, {code("2")} twice. Red and yellow never turn.</p>
    </section>

    <section class="cheat-card">
      <h2>Step 1: the shape</h2>
      <p><strong>Goal:</strong> the tile pattern of the solved cube, colours mixed. The white and the green arm point at red, blue at yellow, orange at green.</p>
      <img src="{pic("goal-1")}" alt="The goal of step 1: the pattern of the solved cube, the pairs grey">
      <ol>
        <li>Only sides at the single corner turn. Take one, not the one just turned. Two: {order}.</li>
        <li>Stop where another side can turn too. Pattern right: ready. More than one stop: the first in this list where its arm points at:
          <table><tr><th>side</th><th>its arm points at</th></tr>{lists}</table></li>
        <li>No stop: turn it back, take the other free side.</li>
      </ol>
    </section>

    <section class="cheat-card">
      <h2>The seven places</h2>
      <img src="{pic("places")}" alt="The seven places of the pairs, numbered; 7 is on the back">
      <p>Home of: {places}.</p>
    </section>

    {circle_card("white-green", bw)}

    {circle_card("yellow", bw)}

    {circle_card("last", bw)}

    <section class="cheat-card">
      <h2>Step 2: {short(a2)} and {short(g2)}</h2>
      <p><strong>{short(a2)} to 2.</strong> It lies:</p>
      {table(ways("2a", a2, M.WGO))}
      <p><strong>Then {short(g2)} to 7.</strong> It lies:</p>
      {table(ways("2b", g2, M.YGR))}
      {four("2")}
      <p><strong>Then the white-green circle:</strong> both home.</p>
    </section>

    <section class="cheat-card">
      <h2>Step 3: {short(a3)} and {short(g3)}</h2>
      <p><strong>{short(a3)} to 4.</strong> It lies:</p>
      {table(ways("3a", a3, M.YBR))}
      <p><strong>Then {short(g3)} to 5.</strong> It lies:</p>
      {table(ways("3b", g3, M.YBO))}
      {four("3")}
      <p><strong>Then the yellow circle:</strong> both home.</p>
    </section>

    <section class="cheat-card">
      <h2>Step 4: the last three</h2>
      <p>{short(M.YGR)} at <b>7</b>: solved. {last_step()}</p>
    </section>
  </div>

  <section class="cheat-card adv">
    <h2>The advanced way, in place of steps 2 to 4 (by Jaap Scherphuis, jaapsch.net)</h2>
    <div class="all">
        {advanced()}
    </div>
  </section>
  <p class="contact">Comments, fixes or ideas? <a href="mailto:boaznahumcubes@gmail.com">boaznahumcubes@gmail.com</a></p>
</main>
<script src="../assets/zoom.js" defer></script>
</body>
</html>
"""


if __name__ == "__main__":
    for bw in (False, True):
        with open(os.path.join(GUIDE, "cheat-sheet-bw.html" if bw else "cheat-sheet.html"), "w", encoding="utf-8") as f:
            f.write(sheet(bw))
    print("wrote both cheat sheets")
