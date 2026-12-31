"""Make cheat-sheet-bw.html, the black-and-white cheat sheet, from cheat-sheet.html.

Run:  python3 bw_sheet.py
Boaz prints in black and white. The same sheet, with the pictures of img/bw/: letters for colours, light grey for what
doesn't matter. They are drawn by tools/polaris-cube/real3d_guide.py --bw. Change
cheat-sheet.html, then run this again.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    c = open(os.path.join(HERE, "cheat-sheet.html")).read()

    def rep(a, b):
        nonlocal c
        assert c.count(a) == 1, (a, c.count(a))
        c = c.replace(a, b)

    rep("<title>Polaris Cube Cheat Sheet</title>", "<title>Polaris Cube Cheat Sheet (black and white)</title>")
    rep("on one printable page, with pictures:", "on one page for a black-and-white printer, with letters for the colours:")
    rep('polaris-cube/cheat-sheet.html">', 'polaris-cube/cheat-sheet-bw.html">')                 # the canonical link
    rep('<a class="print-btn" href="cheat-sheet-bw.html">Black and white</a>',
        '<a class="print-btn" href="cheat-sheet.html">In colour</a>')
    rep("<h1>Polaris Cube cheat sheet</h1>", "<h1>Polaris Cube cheat sheet <small>(black and white)</small></h1>")
    rep("  .lead2 { font-size: .92rem;", "  h1 small { font-size: .6em; font-weight: 600; }\n  .lead2 { font-size: .92rem;")
    rep("<strong>Dashed arrow</strong> = where a piece goes. <strong>Pink outline</strong> = the piece that moves, <strong>cyan</strong> = its place.",
        "<strong>Letters are colours:</strong> <b>Y</b> yellow, <b>W</b> white, <b>B</b> blue, <b>G</b> green, <b>R</b> "
        "red, <b>O</b> orange. In a ring: a corner. In the moves: turns. <strong>Dashed arrow</strong> = where a piece goes. <strong>Thick outline</strong> = the piece that moves.")
    rep("logo-round-96.png", "logo-round-gray-96.png")
    c, n = re.subn(r'src="img/', 'src="img/bw/', c)
    assert n == 5, n
    with open(os.path.join(HERE, "cheat-sheet-bw.html"), "w") as f:
        f.write(c)
    print("wrote cheat-sheet-bw.html")


if __name__ == "__main__":
    main()
