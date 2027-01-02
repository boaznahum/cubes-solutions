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

L = M.LAYER
code = lambda s: f"<code>{s}</code>"
HOME = {1: "now-1-5", 2: "now-2-5", 4: "now-4-3"}       # in colour: the guide's own pictures of the last moves of each corner; black and white: bw-home-1, 2 and 4


def story(bw):
    """Both sheets, two pages: the story of the guide, with its steps, sub-steps and words (Boaz, 1 January 2027: the black-and-white sheet before "is the old document, not follow the simplified story"; then "Approved, do the color").
    Each sub-step has its moves beside it: nothing to look up, nothing to count. The advanced way comes later (Boaz)."""
    b_ = "bw-" if bw else ""
    pic = lambda n, alt: f'<img src="img/{b_}{n}.svg?v={V}" alt="{alt}">'
    last = lambda k, alt: pic(f"home-{k}" if bw else HOME[k], alt)
    cubes = lambda part, head, beside="": f'<div class="cubes">{beside}' + "".join(
        f'<div><b>{k}</b><img src="img/{b_}s-{part}-{k}.svg?v={V}" alt="Cube {k}: {head}">{code(q)}</div>' for k, q in enumerate(M.PARTS[part], 1)) + "</div>"
    loop, top = code(L["loop"]), code(L["top"])
    times = lambda k: pic(f"times-{k}", f"Step {'2.' + str(k) if k < 5 else '3'}: how many times to do the {'loop' if k < 4 else 'top loop'} from each place")
    ring = [F.AT[x] for x, _ in F.way_of("loop")]
    start = lambda p, go: f'Its home: <b>{F.AT[p]}</b>. Is it home already? {go}'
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
    <h3>Step 1.1: the white centre</h3>
    <p>Turn white until the white centre points <b>left</b>. White doesn't turn? Turn another face, until white turns.</p>
    <h3>Step 1.2: the blue centre</h3>
    <p>From now on, don't turn white. Turn blue until the blue centre points <b>down</b>. Blue doesn't turn? Turn orange or green, until blue turns.</p>
    {cubes("blue", "blue doesn't turn", '<p class="beside">Only white turns, nothing else? Your cube is 1, 3 or 4.<br>Only white and green turn? It is 2: turn green until it looks like the picture.<br>Do the moves of your cube. They bring the single corner to its place too: step 1 is finished.</p>')}
    <h3>Step 1.3: the orange centre</h3>
    <p>From now on, don't turn white and blue. Turn orange until the orange centre points <b>to the back</b>. Orange doesn't turn? Turn green, until orange turns.</p>
    <p>Green doesn't turn either? Find your cube and do its moves. They bring the single corner (outlined) to its place too: step 1 is finished.</p>
    {cubes("orange", "orange and green don't turn")}
    <h3>Step 1.4: the single corner</h3>
    <p>Now bring the single corner (outlined) to its place: on top, in front, on the right. Is it there already? Step 1 is finished. If not, find your cube and do its moves. No outline? It is behind.</p>
    {cubes("last", "the three centres are right")}
  </section>

  <section class="cheat-card">
    <h2>The new hold</h2>
    <p>Step 1 is finished. Turn the whole cube: <strong>Orange on top, white in front, blue on the right,</strong> until the end. Green is left, red at the bottom, yellow at the back.</p>
  </section>

  <section class="cheat-card step two both">
    <div class="first">
      <h2>Step 2: the bottom layer</h2>
      <p><strong>Goal:</strong> the four corners with red are home: where their three centres meet.</p>
      <p><strong>The loop:</strong> {loop} It sends five corners on by one place: {" → ".join(ring + ring[:1])}. Not in the loop: bottom front right and bottom back left.</p>
      <p><strong>A number in a picture:</strong> the corner is there? Do the loop that many times.</p>
    </div>
    {pic("loop", "The loop: each corner goes on, " + ", ".join(ring))}
    <div>
      <h2>Step 2.1: the {a} corner</h2>
      <p>{start(a, "Jump to step 2.2.")} Its <strong>launch position</strong>: top front left.</p>
      <h3>Step 2.1.1: is it bottom front right?</h3>
      <p>No: go to step 2.1.2. Yes: do {code(L["straight"])} Now it is <b>home</b>: jump to step 2.2.</p>
      <h3>Step 2.1.2: bring it to the launch position</h3>
      <p>It is in the loop. Do the loop, {loop} until the corner is <b>top front left</b>.</p>
      <h3>Step 2.1.3: bring it home</h3>
      <p>Do {code(L["back"])}</p>
    </div>
    {times(1)}
    {last(1, "Step 2.1.3: from the launch position, top front left, to its home")}
  </section>

  <section class="cheat-card step two both">
    <div>
      <h2>Step 2.2: the {b} corner</h2>
      <p>{start(b, "Jump to step 2.3.")} If not, it must be in the loop. Its <strong>launch position</strong>: bottom front left.</p>
      <h3>Step 2.2.1: bring it to the launch position</h3>
      <p>Do the loop, {loop} until the corner is <b>bottom front left</b>.</p>
      <h3>Step 2.2.2: bring it home</h3>
      <p>Do {code(L["front"])}</p>
    </div>
    {times(2)}
    {last(2, "Step 2.2.2: from the launch position, bottom front left, to its home")}
  </section>

  <section class="cheat-card step two">
    <div>
      <h2>Step 2.3: the {c} corner</h2>
      <p>{start(c, "Jump to step 2.4.")} If not, it must be in the loop. Its home is in the loop too, so it needs no launch position.</p>
      <p>Do the loop, {loop} until the corner is <b>home</b>.</p>
      <p>From now on, don't use the loop any more: it would move this corner.</p>
    </div>
    {times(3)}
  </section>

  <section class="cheat-card step two both">
    <div>
      <h2>Step 2.4: the {d} corner</h2>
      <p>{start(d, "Jump to step 3.")} If not, it must be on top. Its <strong>launch position</strong>: top back left.</p>
      <h3>Step 2.4.1: bring it to the launch position</h3>
      <p>The top loop moves only the three long corners on top. Do the top loop, {top} until the corner is <b>top back left</b>.</p>
      <h3>Step 2.4.2: bring it home</h3>
      <p>Do {code(L["swap"])}</p>
    </div>
    {times(4)}
    {last(4, "Step 2.4.2: from the launch position, top back left, to its home")}
  </section>

  <section class="cheat-card step two">
    <div>
    <h2>Step 3: the top layer</h2>
    <p>Look for the {M.WGO} corner. {start(M.WGO, "The cube is solved.")} If not, it must be on top.</p>
    <p>Do the top loop, {top} until the corner is <b>home</b>. Then the cube is solved.</p>
    </div>
    {times(5)}
  </section>
"""


TWO = """
  .cheat-card {{ margin-bottom: 10px; }} .cheat-card h3 {{ font-size: 1rem; margin: 10px 0 2px; }} .cheat-card p {{ margin: 4px 0; }}
  .step {{ display: grid; grid-template-columns: 1fr 280px; gap: 4px 16px; align-items: center; }} .step h2, .wide {{ grid-column: 1 / -1; }} .cheat-card.step img {{ width: 100%; max-width: 280px; margin: 0 auto; }}
  .beside {{ grid-column: 1 / -1; }} .step p + h2 {{ margin-top: 10px; }}              /* no forced page break: an iPhone then loses the last page */
  .step.both {{ grid-template-columns: 1fr 210px 210px; }} .both .first {{ grid-column: 1 / 3; }}
  @media screen and (max-width: 860px) {{ .step.both {{ grid-template-columns: 1fr 1fr; }} .both > div, .both .first, .both .first + img {{ grid-column: 1 / -1; }} }}
  @media screen and (max-width: 560px) {{ .step {{ grid-template-columns: 1fr; }} }}
  @media print {{
    .cheat-card, .cheat-card.stuck {{ margin: 0 0 5px; break-inside: avoid; font-size: 8.8pt; line-height: 1.3; }} .cheat-card code {{ font-size: 8.6pt; white-space: nowrap; }} .cheat-card p {{ margin: 1px 0; }} .cheat-card h3 {{ font-size: 9.2pt; margin: 3px 0 0; }}
    .cubes {{ grid-template-columns: repeat(9, 1fr); gap: 2px 5px; }} .cubes div {{ font-size: 8pt; }} .cheat-card .cubes img {{ max-width: 100%; }} .cheat-card .cubes code {{ font-size: 6.6pt; line-height: 1.2; white-space: normal; }}
    .cubes .beside {{ grid-column: 5 / -1; grid-row: 1; align-self: center; line-height: 1.6; padding-left: 6px; }}
    .step {{ grid-template-columns: 1fr 35mm; gap: 2px 10px; }} .step.two {{ grid-template-columns: 1fr 38mm; }} .step.both {{ grid-template-columns: 1fr 44mm 34mm; }} .cheat-card.step img {{ max-width: 100%; }}
    .two, .two p, .cheat-card.two p {{ font-size: 9.2pt; }} .cheat-card.two h3 {{ font-size: 9.5pt; margin-top: 3px; }} .cheat-card.two code {{ font-size: 9.3pt; }}
    body.cheat {{ padding-right: 1px; }}                /* else the paper cuts half of the right border */
  }}
  @media print and (max-width: 170mm) {{ .cheat-card .cubes code {{ padding: 0 5px; }} }}      /* from an iPhone: else the moves of neighbours run together */""".replace("{{", "{").replace("}}", "}")


META = '<meta name="print-pages" content="2">\n'


def sheet(bw):
    legend = ("W white, Y yellow, B blue, G green, R red, O orange. <strong>Grey</strong>: doesn't matter. "
              "<strong>Arrow</strong>: where a corner goes. <strong>Number</strong>: how many times to do the loop." if bw else "<strong>Grey</strong>: doesn't matter. <strong>Pink</strong>: the corner to look at. <strong>Light blue</strong>: its home. <strong>Arrow</strong>: where a corner goes. <strong>Number</strong>: how many times to do the loop.")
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
<meta name="description" content="The Bicube, Meffert's bandaged 3x3 with long 2x1 tiles, on two {"pages for a black-and-white printer, with letters for the colours" if bw else "printable pages"}: the shape, the bottom layer and the top layer, step by step as in the guide.">
{META}<link rel="canonical" href="https://boaznahum.github.io/cubes-solutions/guides/bandaged-3x3-tiles/{file}">
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/style.css">
<style>
  .lead2 {{ font-size: .92rem; margin: 4px 0 10px; }} h1 small {{ font-size: .6em; font-weight: 600; }}
  .cheat-card img {{ max-width: 300px; }}
  .cheat-card ul, .cheat-card ol {{ margin: 4px 0; padding-left: 20px; }}
  .stuck {{ margin-top: 10px; }} .cubes {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(100px, 1fr)); gap: 8px; }}
  .cubes div {{ text-align: center; font-size: .8rem; }} .cheat-card .cubes img {{ display: block; width: 100%; max-width: 130px; margin: 0 auto; }} .cubes code {{ font-size: .72rem; display: inline-block; text-wrap: balance; }}
  @media print {{
    .source {{ display: none; }}
    .cubes div {{ font-size: 7pt; line-height: 1.1; }} .cheat-card .cubes img {{ max-width: 96%; margin: 0 auto; }} .cheat-card .cubes code {{ font-size: 5.8pt; padding: 0; background: none; border: 0; }}
    body.cheat {{ font-size: 8.5pt; }} .lead2 {{ font-size: 8pt; line-height: 1.35; margin: 2px 0 5px; }}
    .cheat-card {{ margin-bottom: 5px; font-size: 8pt; line-height: 1.28; padding: 4px 6px; }}
    .cheat-card h2 {{ font-size: 10pt; margin: 0 0 2px; }} .cheat-card p {{ margin: 2px 0; }} .cheat-card code {{ font-size: 7.2pt; padding: 0 1px; }}
    .cheat-card ul, .cheat-card ol {{ margin: 2px 0; padding-left: 14px; }}
  }}{TWO if bw else TWO.replace("1fr 38mm", "1fr 35mm").replace("1fr 35mm", "1fr 32mm").replace("1fr 44mm 34mm", "1fr 42mm 32mm")}
</style>
</head>
<body class="cheat phone-fit">
<main>
  <div class="crumb"><a href="./">← Bicube guide</a><button type="button" class="print-btn" onclick="window.print()">Print</button>{other}</div>
  <div class="title"><img class="logo" src="../assets/logo/logo-round-{"gray-" if bw else ""}96.png" width="30" height="30" alt=""><h1>{name}{" <small>(black and white)</small>" if bw else ""}</h1></div>
  <p class="lead2">{legend} Beside the cube: hidden faces.<br>
    <strong>The turns:</strong> {code("U F R L B")} top, front, right, left, back, clockwise as you look at that face. {code("'")} the other way, {code("2")} a half turn.</p>

{story(bw)}  <p class="lead2 source">Steps 2 and 3 are from multiwingspan.co.uk, Bandaged Cube.</p>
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
