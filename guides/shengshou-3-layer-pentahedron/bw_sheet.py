"""Make cheat-sheet-bw.html, the black-and-white cheat sheet, from cheat-sheet.html.

Run:  python3 bw_sheet.py   (after python3 figures.py, which draws img/bw/)
Boaz prints in black and white (2026-12-19). The same sheet, with the pictures of img/bw/:
letters for colours, light grey for pieces that don't matter, a dashed black outline for the piece
to follow. Change cheat-sheet.html, then run this again.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    c = open(os.path.join(HERE, "cheat-sheet.html")).read()

    def rep(a, b):
        nonlocal c
        assert c.count(a) == 1, (a, c.count(a))
        c = c.replace(a, b)

    rep("<title>ShengShou Five Axis 3x3 Cheat Sheet</title>",
        "<title>ShengShou Five Axis 3x3 Cheat Sheet (black and white)</title>")
    rep("on two printable pages:", "on two printable pages, for a black-and-white printer (letters for colours):")
    rep('cheat-sheet.html">', 'cheat-sheet-bw.html">')                       # the canonical link
    rep('<a class="print-btn" href="cheat-sheet-bw.html">Black and white</a>',
        '<a class="print-btn" href="cheat-sheet.html">In colour</a>')
    c = c.replace('src="img/s', 'src="img/bw/s').replace(".svg?v=1220b", ".svg?v=1220bw2").replace(".svg?v=1228p", ".svg?v=1220bw2")   # bump with the pictures
    c = c.replace("outlined in orange", "outlined with a dashed line")
    c = c.replace('<body class="cheat">', '<body class="cheat phone-fit">')      # too long on an iPhone without it (style.css)
    rep("<h1>ShengShou Five Axis 3x3 cheat sheet</h1>",
        "<h1>ShengShou Five Axis 3x3 cheat sheet <small>(black and white)</small></h1>\n"
        "  <p class=\"key\"><strong>Letters are colours:</strong> <b>Y</b> yellow, <b>W</b> white, <b>G</b> green, "
        "<b>R</b> red, <b>B</b> blue. Grey, no letter = doesn't matter. Dashed outline: the piece to follow. "
        "Dashed arrow: where it goes.</p>")
    rep("</head>", "<style>h1 small { font-size: .6em; font-weight: 600; } .key { margin: 4px 0; }\n"
        ".cheat-card img { max-width: 300px; }\n"
        "@media print { .key { font-size: 8pt; margin: 2px 0; } .cheat-card img { max-width: none; }\n"
        "  .cheat-card img.flow { max-width: 70%; } .cheat-card .pair img.flow { max-width: 75%; } }</style>\n</head>")
    with open(os.path.join(HERE, "cheat-sheet-bw.html"), "w") as f:
        f.write(c)
    print("wrote cheat-sheet-bw.html")


if __name__ == "__main__":
    main()
