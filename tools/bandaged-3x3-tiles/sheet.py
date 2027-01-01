"""Writes both cheat sheets of the bandaged 3x3: cheat-sheet.html and cheat-sheet-bw.html (#245). The text is here, every
sequence and every place comes from model.py and figures.py.

    python3 -B tools/bandaged-3x3-tiles/sheet.py        then: node tools/cheat-sheet-fit.js bandaged-3x3-tiles
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "..", "guides", "bandaged-3x3-tiles")
sys.path[:0] = [GUIDE, HERE]
sys.path.append(os.path.join(HERE, ".."))
import contact  # noqa: E402
import figures as F  # noqa: E402
import model as M  # noqa: E402
from page import V  # noqa: E402

N, L = F.NUMBER, M.LAYER
code = lambda s: f"<code>{s}</code>"
home = lambda p: f"<strong>{p} to {F.AT[p]}.</strong>"


def times(name, goal, skip=()):
    """How often to do the loop or the top circle until the corner lies at the goal: "top back left 2x"."""
    goes, out = dict(F.way_of(name)), []
    for at in goes:
        k, x = 0, at
        while x != goal:
            k, x = k + 1, goes[x]
        if k and N[at] not in skip:
            out.append((k, F.AT[at]))
    return ", ".join(f"<b>{n}</b> {k}×" for k, n in sorted(out))


def round_card(name, title, bw, more=""):
    ring = [F.AT[a] for a, _ in F.way_of(name)]
    return f'''<section class="cheat-card">
      <h2>{title}</h2>
      <p>{code(L[name])}</p>
      <img src="img/{"bw-" if bw else ""}{name}.svg?v={V}" alt="{title}: each corner goes on, {", ".join(ring)}">
      <p>{" → ".join(ring + ring[:1])}.</p>{more}
    </section>'''


CASES = {"blue": ("Blue doesn't turn", "Green turns? Turn it until it looks like 2."),
         "orange": ("Orange and green don't turn", "Outlined: the single corner."),
         "last": ("All three are right, but not ready", "No outline? The single corner is behind.")}


def cases(bw):
    """The 22 cubes of step 1 that need moves, each with its own."""
    out = []
    for part, seqs in M.PARTS.items():
        head, say = CASES[part]
        cubes = "".join(f'<div><b>{k}</b><img src="img/{"bw-" if bw else ""}s-{part}-{k}.svg?v={V}" alt="Cube {k}: {head}">{code(q)}</div>' for k, q in enumerate(seqs, 1))
        out.append(f'<div class="case {part}"><p><strong>{head}.</strong> {say}</p><div class="cubes">{cubes}</div></div>')
    return "\n      ".join(out)


def advanced():
    out = []
    for word, (p, rows) in zip(("First", "Second", "Third", "Fourth", "Fifth"), M.JAAP.items()):
        every = {**rows, **{at: s for (q, at), s in M.JAAP_FIRST.items() if q == p}}
        lis = ""
        for at in sorted(every, key=N.get):
            home = {b: b for b in list(M.JAAP)[:list(M.JAAP).index(p)]}
            to = F.where(M.run(every[at], F.lying({**home, p: at})), p)
            lis += f"<li><b>{F.AT[at]}</b> {code(M.to_hand(every[at]))}{'' if to == p else f' <span>then {F.AT[to]}</span>'}</li>"
        out.append(f"<div><p><strong>{word}: {p} to {F.AT[p]}.</strong></p><ul>{lis}</ul></div>")
    return "\n        ".join(out)


def one_page(bw, pic):
    a, b, c, d = M.LAYER_ORDER
    return f"""  <div class="cheat-grid">
    <div class="col">
    <section class="cheat-card">
      <h2>Step 1: the shape</h2>
      <p><strong>Hold: white on top, blue in front, orange on the right.</strong> Only faces at the single corner turn.</p>
      <img src="{pic("goal-1")}" alt="The goal of step 1: the pattern of the solved cube, the corners grey">
      <ol>
        <li>White centre to the left. White doesn't turn? Turn another face.</li>
        <li>Blue centre down. Blue doesn't turn? Turn orange or green.</li>
        <li>Orange centre to the back. Orange doesn't turn? Turn green.</li>
      </ol>
      <p>Still stuck, or not ready? Do the moves of <a href="#your-cube">your cube below</a>.</p>
    </section>

    <section class="cheat-card">
      <h2>Now hold: orange on top</h2>
      <p><strong>Orange on top, white in front, blue on the right,</strong> until the end. Green is left, red at the bottom, yellow at the back.</p>
      <p><strong>A corner goes home</strong> to where the three centres of its colours meet, as on a 3x3.</p>
    </section>

    </div><div class="col">
    {round_card("loop", "The loop", bw)}

    {round_card("top", "The top circle", bw)}

    </div><div class="col">
    <section class="cheat-card">
      <h2>Step 2: the bottom layer</h2>
      <p>{home(a)} Loop until it is <b>top front left</b>: {times("loop", M.WGO)}. Then {code(L["back"])}. Is it <b>bottom front right</b>: first hold white on top, blue in front, Loop 2×, hold orange on top again; then it is top front left.</p>
      <p>{home(b)} Loop until it is <b>bottom front left</b>: {times("loop", M.WGR)}. Then {code(L["front"])}.</p>
      <p>{home(c)} Loop until it is <b>home</b>: {times("loop", M.YBR)}.</p>
      <p>{home(d)} Top circle until it is <b>top back left</b>: {times("top", M.YGO)}. Then {code(L["swap"])}.</p>
    </section>

    <section class="cheat-card">
      <h2>Step 3: the top layer</h2>
      <p>The {M.WGO} corner is home, <b>top front left</b>: solved. Else the top circle: {times("top", M.WGO)}.</p>
    </section>
    </div>
  </div>

  <section class="cheat-card stuck" id="your-cube">
    <h2>Step 1: your cube (white on top, blue in front)</h2>
    <div class="cases">
      {cases(bw)}
    </div>
  </section>

  <section class="cheat-card adv">
    <h2>The advanced way, in place of steps 2 and 3 (by Jaap Scherphuis, jaapsch.net)</h2>
    <div class="all">
        {advanced()}
    </div>
  </section>
"""


def two_pages():
    """The black-and-white sheet (Boaz, 1 January 2027: up to two pages): in the order of the solve, the cubes of step 1 large, a picture for each corner of step 2."""
    a, b, c, d = M.LAYER_ORDER
    pic = lambda n, alt: f'<img src="img/bw-{n}.svg?v={V}" alt="{alt}">'
    ring = lambda name, title: round_card(name, title, True).replace('class="cheat-card"', 'class="cheat-card side ring"')
    corner = lambda k, text: f"""<div class="side">{pic(f"home-{k}", f"The last moves of corner {k}")}
        <p>{text}</p></div>"""
    return f"""  <section class="cheat-card side">
    <h2>Step 1: the shape</h2>
    {pic("goal-1", "The goal of step 1: the pattern of the solved cube, the corners grey")}
    <div>
      <p><strong>Hold: white on top, blue in front, orange on the right.</strong> Only faces at the single corner turn.</p>
      <ol>
        <li>White centre to the left. White doesn't turn? Turn another face.</li>
        <li>Blue centre down. Blue doesn't turn? Turn orange or green.</li>
        <li>Orange centre to the back. Orange doesn't turn? Turn green.</li>
      </ol>
      <p>Still stuck, or not ready? Do the moves of your cube, here below.</p>
    </div>
  </section>

  <section class="cheat-card stuck" id="your-cube">
    <h2>Step 1: your cube (white on top, blue in front)</h2>
    <div class="cases">
      {cases(True)}
    </div>
  </section>

  <section class="cheat-card">
    <h2>Now hold: orange on top</h2>
    <p><strong>Orange on top, white in front, blue on the right,</strong> until the end. Green is left, red at the bottom, yellow at the back.</p>
    <p><strong>A corner goes home</strong> to where the three centres of its colours meet, as on a 3x3.</p>
  </section>

  <div class="pair">
    {ring("loop", "The loop")}

    {ring("top", "The top circle")}
  </div>

  <section class="cheat-card home">
    <h2>Step 2: the bottom layer</h2>
    <div>
      {corner(1, f'{home(a)} Loop until it is <b>top front left</b>: {times("loop", M.WGO)}. Then {code(L["back"])} Is it <b>bottom front right</b>: first hold white on top, blue in front, Loop 2×, hold orange on top again; then it is top front left.')}
      {corner(2, f'{home(b)} Loop until it is <b>bottom front left</b>: {times("loop", M.WGR)}. Then {code(L["front"])}')}
      {corner(3, f'{home(c)} Loop until it is <b>home</b>: {times("loop", M.YBR)}.')}
      {corner(4, f'{home(d)} Top circle until it is <b>top back left</b>: {times("top", M.YGO)}. Then {code(L["swap"])}')}
    </div>
  </section>

  <section class="cheat-card">
    <h2>Step 3: the top layer</h2>
    <p>The {M.WGO} corner is home, <b>top front left</b>: solved. Else the top circle: {times("top", M.WGO)}.</p>
  </section>

  <section class="cheat-card adv">
    <h2>The advanced way, in place of steps 2 and 3 (by Jaap Scherphuis, jaapsch.net)</h2>
    <div class="all">
        {advanced()}
    </div>
  </section>
"""


TWO = """
  .cheat-card, .pair {{ margin-bottom: 10px; }} .pair {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(min(300px, 100%), 1fr)); gap: 10px; }} .pair .cheat-card {{ margin: 0; align-content: start; }}
  .side {{ display: grid; grid-template-columns: minmax(110px, 2fr) 3fr; gap: 0 12px; align-items: center; }} .side h2, .ring > p:first-of-type {{ grid-column: 1 / -1; }} .home p code {{ display: block; width: fit-content; margin: 2px 0; }}
  @media screen {{ .side.ring {{ grid-template-columns: 1fr; }} .cheat-card.ring img {{ width: 100%; max-width: 270px; }} }}
  @media screen and (max-width: 560px) {{ .side {{ grid-template-columns: 1fr; }} .cheat-card.side img, .home .side img {{ max-width: 270px; }} .home .side {{ margin-bottom: 16px; }} }}
  @media print {{
    .cheat-card, .pair {{ margin-bottom: 6px; }} .pair {{ grid-template-columns: 1fr 1fr; gap: 6px; break-inside: avoid; }}
    .cheat-card.stuck {{ margin: 0 0 6px; }} .cases {{ display: block; }} .cases .case p {{ min-height: 0; font-size: 8.5pt; margin: 2px 0; }} .cases .case {{ margin-bottom: 4px; break-inside: avoid; }}
    .cubes, .blue .cubes {{ grid-template-columns: repeat(9, 1fr); gap: 2px 5px; }} .cubes div {{ font-size: 8pt; }} .cheat-card .cubes img {{ max-width: 100%; }} .cheat-card .cubes code {{ font-size: 6.6pt; line-height: 1.2; }}
    .cheat-card {{ font-size: 8.8pt; line-height: 1.32; }} .cheat-card code {{ font-size: 8.4pt; }} .cheat-card img {{ max-width: 100%; }} .side {{ grid-template-columns: 31mm 1fr; }} .side.ring {{ grid-template-columns: 42mm 1fr; }} .ring h2 {{ grid-column: 1; }} .ring > p:first-of-type {{ grid-column: 2; margin: 0; white-space: nowrap; }} .home .side {{ grid-template-columns: 46mm 1fr; margin-bottom: 4px; }} .home .side p {{ font-size: 9.5pt; }} .home .side code {{ font-size: 10pt; }}
    body.cheat {{ padding-right: 1px; }}                /* else the paper cuts half of the right border */
    .adv .all {{ columns: 2; }} .adv code {{ font-size: 8pt; }} .cheat-card.adv p {{ font-size: 8.5pt; }}
  }}""".replace("{{", "{").replace("}}", "}")


META = '<meta name="print-pages" content="2">\n'


def sheet(bw):
    pic = lambda n: f'img/{"bw-" if bw else ""}{n}.svg?v={V}'
    legend = ("W white, Y yellow, B blue, G green, R red, O orange. <strong>Grey</strong>: doesn't matter. "
              "<strong>Arrow</strong>: where a corner goes." if bw else "<strong>Grey</strong> = doesn't matter now. <strong>Purple arrow</strong> = where a corner goes.")
    name = "Bicube cheat sheet"
    file = "cheat-sheet-bw.html" if bw else "cheat-sheet.html"
    other = '<a class="print-btn" href="cheat-sheet.html">In colour</a>' if bw else '<a class="print-btn" href="cheat-sheet-bw.html">Black and white</a>'
    return f"""<!doctype html>
<!-- Written by tools/bandaged-3x3-tiles/sheet.py: change the text there. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bicube (Meffert's Bandaged Cube) Cheat Sheet{" (black and white)" if bw else ""}</title>
<meta name="description" content="The Bicube, Meffert's bandaged 3x3 with long 2x1 tiles, on {"two pages for a black-and-white printer, with letters for the colours" if bw else "one printable page"}: the shape, the two layers, and the 19 sequences of the advanced way.">
{META if bw else ""}<link rel="canonical" href="https://boaznahum.github.io/cubes-solutions/guides/bandaged-3x3-tiles/{file}">
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/style.css">
<style>
  .lead2 {{ font-size: .92rem; margin: 4px 0 10px; }} h1 small {{ font-size: .6em; font-weight: 600; }}
  .cheat-card img {{ max-width: 300px; }}
  .cheat-card ul, .cheat-card ol {{ margin: 4px 0; padding-left: 20px; }}
  .adv {{ margin-top: 10px; }} .adv ul {{ list-style: none; padding: 0; }} .adv li {{ margin: 3px 0; }} .adv li span {{ margin-left: 6px; }}
  .adv .all {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(min(280px, 100%), 1fr)); gap: 4px 16px; }}
  .col {{ display: contents; }} .stuck {{ margin-top: 10px; }} .cubes {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(100px, 1fr)); gap: 8px; }}
  .cubes div {{ text-align: center; font-size: .8rem; }} .cheat-card .cubes img {{ display: block; width: 100%; max-width: 130px; margin: 0 auto; }} .cubes code {{ font-size: .72rem; display: inline-block; text-wrap: balance; }}
  @media print {{
    .source {{ display: none; }}
    .cheat-card.stuck {{ margin: 0 0 5px; }} .cases {{ display: grid; grid-template-columns: 2fr 5fr 5fr; gap: 6px; }} .cases .case p {{ min-height: 2.5em; font-size: 7pt; line-height: 1.2; margin: 0; }}
    .cubes {{ gap: 2px 9px; grid-template-columns: repeat(5, 1fr); }} .blue .cubes {{ grid-template-columns: repeat(2, 1fr); }}
    .cubes div {{ font-size: 7pt; line-height: 1.1; }} .cheat-card .cubes img {{ max-width: 96%; margin: 0 auto; }} .cheat-card .cubes code {{ font-size: 5.8pt; padding: 0; background: none; border: 0; }}
    body.cheat {{ font-size: 8.5pt; }} .lead2 {{ font-size: 8pt; line-height: 1.35; margin: 2px 0 5px; }}
    .cheat-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; }} .cheat-grid .col {{ display: block; }}
    .cheat-card {{ margin-bottom: 5px; font-size: 8pt; line-height: 1.28; padding: 4px 6px; }}
    .cheat-card h2 {{ font-size: 10pt; margin: 0 0 2px; }} .cheat-card p {{ margin: 2px 0; }} .cheat-card code {{ font-size: 7.2pt; padding: 0 1px; }}
    .cheat-card img {{ max-width: 54%; margin: 1px auto; }}
    .cheat-card ul, .cheat-card ol {{ margin: 2px 0; padding-left: 14px; }}
    .cheat-card td, .cheat-card th {{ padding: 0 4px; }} .cheat-card table {{ margin: 2px 0; }}
    .adv {{ margin: 0; }} .cheat-card.adv ul {{ padding: 0; }} .adv li {{ margin: 0; line-height: 1.15; }} .cheat-card.adv p {{ margin: 1px 0 0; font-size: 7.5pt; }} .adv .all {{ display: block; columns: 3; column-gap: 8px; }} .adv .all div {{ break-inside: avoid; }}
    .adv code {{ font-size: 7pt; padding: 0; background: none; border: 0; white-space: nowrap; }}
  }}{TWO if bw else ""}
</style>
</head>
<body class="cheat phone-fit">
<main>
  <div class="crumb"><a href="./">← Bicube guide</a><button type="button" class="print-btn" onclick="window.print()">Print</button>{other}</div>
  <div class="title"><img class="logo" src="../assets/logo/logo-round-{"gray-" if bw else ""}96.png" width="30" height="30" alt=""><h1>{name}{" <small>(black and white)</small>" if bw else ""}</h1></div>
  <p class="lead2">{legend} Beside the cube: hidden faces.<br>
    <strong>The turns:</strong> {code("U F R L B")} top, front, right, left, back, clockwise as you look at that face. {code("'")} the other way, {code("2")} a half turn.</p>

{two_pages() if bw else one_page(bw, pic)}  <p class="lead2 source">Steps 2 and 3 are from multiwingspan.co.uk, Bandaged Cube.</p>
  {contact.SHEET}
</main>
<script src="../assets/zoom.js" defer></script>
<script src="../assets/logo.js" defer></script>
</body>
</html>
"""


if __name__ == "__main__":
    for bw in (False, True):
        with open(os.path.join(GUIDE, "cheat-sheet-bw.html" if bw else "cheat-sheet.html"), "w", encoding="utf-8") as f:
            f.write(sheet(bw))
    print("wrote both cheat sheets")
