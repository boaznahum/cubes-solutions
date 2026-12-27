"""Make cheat-sheet-bw.html, the black-and-white cheat sheet, from cheat-sheet.html.

Run:  python3 bw_sheet.py   (after tools/shengshou-five-axis-5x5/real3d_guide.py, which draws img/bw/ too)
Boaz prints in black and white (2026-12-19). The same sheet, with the pictures of img/bw/:
letters for colours, light grey for pieces that don't matter, dashed black arrows. Two pages,
three pictures across (Boaz allowed two pages). Change cheat-sheet.html, then run this again.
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
    rep("on two printable pages:", "on two printable pages, for a black-and-white printer (letters for colours):")
    rep('cheat-sheet.html">', 'cheat-sheet-bw.html">')                       # the canonical link
    rep('<a class="print-btn" href="cheat-sheet-bw.html">Black and white</a>',
        '<a class="print-btn" href="cheat-sheet.html">In colour</a>')
    c = c.replace('src="img/one-s', 'src="img/bw/s').replace(".svg?v=1227b", ".svg?v=1227bwb")   # bump with the pictures
    c = c.replace("Orange double arrows", "Dashed double arrows")
    rep("<h1>Five Axis 5x5: steps 1 to 4</h1>",
        "<h1>Five Axis 5x5: steps 1 to 4 <small>(black and white)</small></h1>")
    rep("inner only.</p>", "inner only.</p>\n  <p class=\"lead2\"><strong>Letters are colours:</strong> <b>Y</b> yellow, "
        "<b>W</b> white, <b>G</b> green, <b>R</b> red, <b>B</b> blue. Grey, no letter = doesn't matter.</p>")
    rep("shows the front middle's colour on the right face", "shows the front middle's letter on the right face")
    rep("<strong>Arrows:</strong> orange,", "<strong>Arrows:</strong> dashed,")
    rep(" Grey: doesn't matter.</p>", "</p>")
    rep(".lead2 { font-size: .88rem; margin: 4px 0; }",
        ".lead2 { font-size: .88rem; margin: 4px 0; }\n  h1 small { font-size: .6em; font-weight: 600; }")
    # Each black-and-white picture writes its moves above it (one big before picture, Boaz 2026-12-19),
    # so the moves line under it goes.
    import re
    c = re.sub(r'(<img src="img/bw/[^>]*>)(<code>.*?</code>)?( ×2)?', r'\1', c)
    with open(os.path.join(HERE, "cheat-sheet-bw.html"), "w") as f:
        f.write(c)
    print("wrote cheat-sheet-bw.html")


if __name__ == "__main__":
    main()
