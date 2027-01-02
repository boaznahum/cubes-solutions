"""Make cheat-sheet-bw.html, the black-and-white cheat sheet, from cheat-sheet.html.

Run:  python3 bw_sheet.py   (after figures.py, which draws img/bw/)
Boaz prints in black and white. The same sheet, with the pictures of img/bw/: letters for colours, light grey for what
doesn't matter, one big "before" with the moves above it and dashed arrows. Change cheat-sheet.html, then run this again.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    c = open(os.path.join(HERE, "cheat-sheet.html")).read()

    def rep(a, b):
        nonlocal c
        assert c.count(a) == 1, (a, c.count(a))
        c = c.replace(a, b)

    rep("<title>Skewb Cheat Sheet</title>", "<title>Skewb Cheat Sheet (black and white)</title>")
    rep("on one printable page:", "on one page for a black-and-white printer, with letters for the colours:")
    rep("every sequence with its before and after picture", "every sequence with its picture")
    rep('skewb/cheat-sheet.html">', 'skewb/cheat-sheet-bw.html">')                         # the canonical link
    rep('<a class="print-btn" href="cheat-sheet-bw.html">Black and white</a>',
        '<a class="print-btn" href="cheat-sheet.html">In colour</a>')
    rep("logo-round-96.png", "logo-round-gray-96.png")
    rep("<h1>Skewb cheat sheet</h1>", "<h1>Skewb cheat sheet <small>(black and white)</small></h1>")
    rep("<strong>Orange outline</strong> = the piece to look at. <strong>Grey</strong> = doesn't matter yet.",
        "<strong>Letters are colours:</strong> <b>Y</b> yellow, <b>W</b> white, <b>B</b> blue, <b>G</b> green, <b>R</b> "
        "red, <b>O</b> orange. <strong>Grey</strong> = doesn't matter yet. <strong>Thick outline</strong> = the piece "
        "to look at. <strong>Dashed arrow</strong> = where it goes.")
    rep(".lead2 { font-size: .92rem; margin: 4px 0 10px; }",
        ".lead2 { font-size: .92rem; margin: 4px 0 10px; }\n  h1 small { font-size: .6em; font-weight: 600; }")
    rep("    .cheat-card img { max-width: 100%; }", "    .cheat-card img { max-width: 65%; }\n"
        "    .cheat-card img[src*='/s1-'], .cheat-card img[src*='/s2-'] { max-width: 76%; }")
    rep("    .cheat-card img.hold { max-width: 90%; }", "    .cheat-card img.hold { max-width: 80%; }")
    c = c.replace('src="img/cheat-', 'src="img/bw/')
    rep('src="img/hold.svg', 'src="img/bw/hold.svg')
    with open(os.path.join(HERE, "cheat-sheet-bw.html"), "w") as f:
        f.write(c)
    print("wrote cheat-sheet-bw.html")


if __name__ == "__main__":
    main()
