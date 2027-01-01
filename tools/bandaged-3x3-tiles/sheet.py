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
    """The black-and-white sheet (two pages): the story of the guide, with its steps, sub-steps and words (Boaz, 1 January 2027: the sheet before "is the old document, not follow the simplified story").
    Each sub-step has its moves beside it: nothing to look up, nothing to count. The advanced way comes later (Boaz)."""
    pic = lambda n, alt: f'<img src="img/bw-{n}.svg?v={V}" alt="{alt}">'
    cubes = lambda part, head, beside="": f'<div class="cubes">{beside}' + "".join(
        f'<div><b>{k}</b><img src="img/bw-s-{part}-{k}.svg?v={V}" alt="Cube {k}: {head}">{code(q)}</div>' for k, q in enumerate(M.PARTS[part], 1)) + "</div>"
    loop, top = code(L["loop"]), code(L["top"])
    ring = [F.AT[x] for x, _ in F.way_of("loop")]
    start = lambda p, go: f'Its home: <b>{F.AT[p]}</b>. Is it there already? {go}'
    a, b, c, d = M.LAYER_ORDER
    return f"""  <section class="cheat-card step">
    <div>
      <h2>Step 1: the shape</h2>
      <p><strong>Hold: white on top, blue in front, orange on the right,</strong> all the time in step 1.</p>
      <p><strong>Goal:</strong> on these three faces the only small tiles are the three of the single corner. The white centre points left, blue down, orange to the back.</p>
      <p>The centre is the long tile in the middle of a face. <strong>A face doesn't turn?</strong> Push the faces at the single corner: only these can turn.</p>
    </div>
    {pic("goal-1", "The goal of step 1: the pattern of the solved cube, the corners grey")}
  </section>

  <section class="cheat-card stuck" id="your-cube">
    <h3>Step 1.1: White</h3>
    <p>Turn white until the white centre points <b>left</b>. White doesn't turn? Turn another face, until white turns.</p>
    <h3>Step 1.2: Blue</h3>
    <p>From now on, don't turn white. Turn blue until the blue centre points <b>down</b>. Blue doesn't turn? Turn orange or green, until blue turns.</p>
    {cubes("blue", "blue doesn't turn", '<p class="beside">Only white turns, nothing else? Your cube is 1, 3 or 4.<br>Only white and green turn? It is 2: turn green until it looks like the picture.<br>Do the moves of your cube: step 1 is finished.</p>')}
    <h3>Step 1.3: Orange</h3>
    <p>From now on, don't turn white and blue. Turn orange until the orange centre points <b>to the back</b>. Orange doesn't turn? Turn green, until orange turns.</p>
    <p>Green doesn't turn either? Find your cube and do its moves: step 1 is finished. Outlined: the single corner.</p>
    {cubes("orange", "orange and green don't turn")}
    <h3>Step 1.4: The last moves</h3>
    <p>The three centres are right. Is the goal reached? Step 1 is finished. If not, find your cube and do its moves. No outline? The single corner is behind.</p>
    {cubes("last", "the three centres are right")}
  </section>

  <section class="cheat-card step">
    <div>
      <h2>The new hold and the loop</h2>
      <p>Turn the whole cube: <strong>Orange on top, white in front, blue on the right,</strong> until the end. Green is left, red at the bottom, yellow at the back.</p>
      <p><strong>The loop:</strong> {loop}</p>
      <p>Each loop sends five corners on by one place: {" → ".join(ring + ring[:1])}.</p>
      <p>Not in the loop: bottom front right and bottom back left.</p>
    </div>
    {pic("loop", "The loop: each corner goes on, " + ", ".join(ring))}
  </section>

  <section class="cheat-card step two">
    <div>
      <h2>Step 2: the bottom layer</h2>
      <p><strong>Goal:</strong> the four corners with red are home, one after the other. A corner's home is where its three centres meet.</p>
      <h2>Step 2.1: the {a} corner</h2>
      <p>{start(a, "Go to step 2.2.")}</p>
      <h3>Step 2.1.1: into the loop</h3>
      <p>Is it <b>bottom front right</b>? Turn the whole cube: white on top, blue in front. Do the loop twice: {loop} and again {loop} Turn the whole cube back: orange on top, white in front. Now it is top front left: go to step 2.1.3.</p>
      <h3>Step 2.1.2: the loop</h3>
      <p>Do {loop} again and again, until the corner is <b>top front left</b>.</p>
      <h3>Step 2.1.3: home</h3>
      <p>Do {code(L["back"])}</p>
    </div>
    {pic("home-1", "Step 2.1.3: from top front left to its home")}
  </section>

  <section class="cheat-card step two">
    <div>
      <h2>Step 2.2: the {b} corner</h2>
      <p>{start(b, "Go to step 2.3.")}</p>
      <h3>Step 2.2.1: the loop</h3>
      <p>Do {loop} again and again, until the corner is <b>bottom front left</b>.</p>
      <h3>Step 2.2.2: home</h3>
      <p>Do {code(L["front"])}</p>
    </div>
    {pic("home-2", "Step 2.2.2: from bottom front left to its home")}
  </section>

  <section class="cheat-card step two">
    <div>
      <h2>Step 2.3: the {c} corner</h2>
      <p>{start(c, "Go to step 2.4.")}</p>
      <p>Its home is in the loop. Do {loop} again and again, until the corner is <b>home</b>. The picture: the last loop.</p>
    </div>
    {pic("home-3", "Step 2.3: the last loop, from top front left to its home")}
  </section>

  <section class="cheat-card step two">
    <div>
      <h2>Step 2.4: the {d} corner</h2>
      <p>{start(d, "Go to step 3.")}</p>
      <h3>Step 2.4.1: the top circle</h3>
      <p>No loop now. Do the top circle, {top} again and again, until the corner is <b>top back left</b>.</p>
    </div>
    {pic("top", "The top circle: from top front left to top back right, to top back left, and back")}
    <div>
      <h3>Step 2.4.2: home</h3>
      <p>Do {code(L["swap"])}</p>
    </div>
    {pic("home-4", "Step 2.4.2: from top back left to its home")}
  </section>

  <section class="cheat-card step two">
    <div>
      <h2>Step 3: the top layer</h2>
      <p>Look for the {M.WGO} corner. {start(M.WGO, "The cube is solved.")}</p>
      <p>Do the top circle, {top} once or twice, until the corner is <b>home</b>. Then the cube is solved.</p>
    </div>
    {pic("top", "The top circle: from top front left to top back right, to top back left, and back")}
  </section>
"""


TWO = """
  .cheat-card {{ margin-bottom: 10px; }} .cheat-card h3 {{ font-size: 1rem; margin: 10px 0 2px; }} .cheat-card p {{ margin: 4px 0; }}
  .step {{ display: grid; grid-template-columns: 1fr 280px; gap: 4px 16px; align-items: center; }} .step h2, .wide {{ grid-column: 1 / -1; }} .cheat-card.step img {{ width: 100%; max-width: 280px; margin: 0 auto; }}
  .beside {{ grid-column: 1 / -1; }} .step p + h2 {{ margin-top: 10px; }}              /* no forced page break: an iPhone then loses the last page */
  @media screen and (max-width: 560px) {{ .step {{ grid-template-columns: 1fr; }} }}
  @media print {{
    .cheat-card, .cheat-card.stuck {{ margin: 0 0 5px; break-inside: avoid; font-size: 8.8pt; line-height: 1.3; }} .cheat-card code {{ font-size: 8.6pt; white-space: nowrap; }} .cheat-card p {{ margin: 1px 0; }} .cheat-card h3 {{ font-size: 9.2pt; margin: 3px 0 0; }}
    .cubes {{ grid-template-columns: repeat(9, 1fr); gap: 2px 5px; }} .cubes div {{ font-size: 8pt; }} .cheat-card .cubes img {{ max-width: 100%; }} .cheat-card .cubes code {{ font-size: 6.6pt; line-height: 1.2; white-space: normal; }}
    .cubes .beside {{ grid-column: 5 / -1; grid-row: 1; align-self: center; line-height: 1.6; padding-left: 6px; }}
    .step {{ grid-template-columns: 1fr 35mm; gap: 2px 10px; }} .step.two {{ grid-template-columns: 1fr 42mm; }} .cheat-card.step img {{ max-width: 100%; }}
    .two, .two p, .cheat-card.two p {{ font-size: 9.5pt; }} .cheat-card.two h3 {{ font-size: 9.8pt; margin-top: 5px; }} .cheat-card.two code {{ font-size: 9.6pt; }}
    body.cheat {{ padding-right: 1px; }}                /* else the paper cuts half of the right border */
  }}
  @media print and (max-width: 170mm) {{ .cheat-card .cubes code {{ padding: 0 5px; }} }}      /* from an iPhone: else the moves of neighbours run together */""".replace("{{", "{").replace("}}", "}")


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
<meta name="description" content="The Bicube, Meffert's bandaged 3x3 with long 2x1 tiles, on {"two pages for a black-and-white printer, with letters for the colours" if bw else "one printable page"}: the shape, {"the bottom layer and the top layer, step by step as in the guide" if bw else "the two layers, and the 19 sequences of the advanced way"}.">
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
