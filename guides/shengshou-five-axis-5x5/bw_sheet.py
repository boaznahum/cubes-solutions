"""Make cheat-sheet-bw.html, the black-and-white cheat sheet, from cheat-sheet.html.

Run:  python3 bw_sheet.py   (after python3 figures.py, which draws img/bw/)
Boaz prints in black and white (2026-12-19). The same sheet, with the pictures of img/bw/:
letters for colours, blank for pieces that don't matter, dashed black arrows. Bigger pictures
(four across) where the page has room. Change cheat-sheet.html, then run this again.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    c = open(os.path.join(HERE, "cheat-sheet.html")).read()

    def rep(a, b):
        nonlocal c
        assert c.count(a) == 1, (a, c.count(a))
        c = c.replace(a, b)

    rep("<title>ShengShou Five Axis 5x5 Cheat Sheet</title>",
        "<title>ShengShou Five Axis 5x5 Cheat Sheet (black and white)</title>")
    rep("on one printable page:", "on one printable page, for a black-and-white printer (letters for colours):")
    rep('cheat-sheet.html">', 'cheat-sheet-bw.html">')                       # the canonical link
    rep('<a class="print-btn" href="cheat-sheet-bw.html">Black and white</a>',
        '<a class="print-btn" href="cheat-sheet.html">In colour</a>')
    c = c.replace('src="img/s', 'src="img/bw/s').replace(".svg?v=1219d", ".svg?v=1219g")   # bump with the pictures
    c = c.replace("Orange double arrows", "Dashed double arrows")
    rep("<h1>Five Axis 5x5: steps 1 to 4</h1>",
        "<h1>Five Axis 5x5: steps 1 to 4 <small>(black and white)</small></h1>")
    rep("inner only.</p>", "inner only.</p>\n  <p class=\"lead2\"><strong>Letters are colours:</strong> <b>Y</b> yellow, "
        "<b>W</b> white, <b>G</b> green, <b>R</b> red, <b>B</b> blue. Blank = doesn't matter. "
        "Dashed arrow: where a piece goes.</p>")
    rep(".lead2 { font-size: .88rem; margin: 4px 0; }",
        ".lead2 { font-size: .88rem; margin: 4px 0; }\n  h1 small { font-size: .6em; font-weight: 600; }")
    rep("    .tiles { grid-template-columns: repeat(5, 1fr); gap: 3px; margin-top: 2px; }",
        "    .tiles { grid-template-columns: repeat(4, 1fr); gap: 3px; margin-top: 2px; }\n"
        "    .band.five .tiles { grid-template-columns: repeat(5, 1fr); }")
    i = c.index("<h2>4b. Bottom edges</h2>")                  # 4b stays five across: four spill onto a 2nd Letter page
    j = c.rindex('<section class="band">', 0, i)
    c = c[:j] + '<section class="band five">' + c[j + len('<section class="band">'):]
    with open(os.path.join(HERE, "cheat-sheet-bw.html"), "w") as f:
        f.write(c)
    print("wrote cheat-sheet-bw.html")


if __name__ == "__main__":
    main()
