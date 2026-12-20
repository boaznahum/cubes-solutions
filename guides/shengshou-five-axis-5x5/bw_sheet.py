"""Make cheat-sheet-bw.html, the black-and-white cheat sheet, from cheat-sheet.html.

Run:  python3 bw_sheet.py   (after python3 figures.py, which draws img/bw/)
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
    rep("on one printable page:", "on two printable pages, for a black-and-white printer (letters for colours):")
    rep('cheat-sheet.html">', 'cheat-sheet-bw.html">')                       # the canonical link
    rep('<a class="print-btn" href="cheat-sheet-bw.html">Black and white</a>',
        '<a class="print-btn" href="cheat-sheet.html">In colour</a>')
    c = c.replace('src="img/s', 'src="img/bw/s').replace(".svg?v=1219e", ".svg?v=1220bw")   # bump with the pictures
    c = c.replace("Orange double arrows", "Dashed double arrows")
    rep("<h1>Five Axis 5x5: steps 1 to 4</h1>",
        "<h1>Five Axis 5x5: steps 1 to 4 <small>(black and white)</small></h1>")
    rep("inner only.</p>", "inner only.</p>\n  <p class=\"lead2\"><strong>Letters are colours:</strong> <b>Y</b> yellow, "
        "<b>W</b> white, <b>G</b> green, <b>R</b> red, <b>B</b> blue. Grey, no letter = doesn't matter. "
        "Dashed arrow: where a piece goes.</p>")
    rep(".lead2 { font-size: .88rem; margin: 4px 0; }",
        ".lead2 { font-size: .88rem; margin: 4px 0; }\n  h1 small { font-size: .6em; font-weight: 600; }")
    # Two pages (Boaz, 2026-12-19: "too small when printing b&w ... I allow two pages"):
    # three pictures across, steps 1 and 2 on page 1, steps 3 and 4 on page 2.
    rep("    .tiles { grid-template-columns: repeat(5, 1fr); gap: 3px; margin-top: 2px; }",
        "    .tiles { grid-template-columns: repeat(3, 1fr); gap: 4px; margin-top: 2px; }\n"
        "    .band.page2 { break-before: page; }\n"
        "    .band.s1 .tiles { grid-template-columns: repeat(4, 1fr); }\n"
        "    .page2 ~ .band .tiles { grid-template-columns: repeat(5, 1fr); }\n"
        "    .band.s2 .tiles { grid-template-columns: repeat(2, 1fr); }\n"
        "    .band.s2 .tile img { width: 88%; margin: 0 auto; }\n"
        "    .tile figcaption { font-size: 9pt; }\n"
        "    .tile > code { font-size: 8.4pt; }")
    rep('<meta name="viewport"', '<meta name="print-pages" content="2">\n<meta name="viewport"')
    i = c.index("<h2>3. Top and bottom centres</h2>")
    j = c.rindex('<section class="band">', 0, i)
    c = c[:j] + '<section class="band page2">' + c[j + len('<section class="band">'):]
    # Step 2 cases numbered (Boaz, 2026-12-20); cases 2 and 4 are "case 1 (3) moves, then case 1 (3)".
    for a, b in (("<figcaption>Top ← store bottom</figcaption>", "<figcaption>Case 1: top ← store bottom</figcaption>"),
                 ("<figcaption>Top ← store top: twice</figcaption>", "<figcaption>Case 2: top ← store top</figcaption>"),
                 ):
        rep(a, b)
    rep("Store wing on the right face: front middle's colour there = once, other colour = twice.",
        "Find the wing you need in the store. On the right face it shows the same letter as the front middle: "
        "case 1; the other letter: case 2. <b>Target at the bottom:</b> turn the puzzle over (front edge stays "
        "toward you), <code>B</code>, case 1 or 2 as you now see it, <code>B</code>, turn it back.")
    # Two pictures only (Boaz, 2026-12-20): the bottom cases are done by turning the puzzle over.
    import re as _re
    c, n = _re.subn(r'\s*<figure class="tile"><figcaption>Bottom ← store (top|bottom: twice)</figcaption>.*?</figure>', '', c)
    assert n == 2, n
    for h, cls in (("<h2>1. Side centres</h2>", "s1"), ("<h2>2. Side edges</h2>", "s2")):
        i = c.index(h)
        j = c.rindex('<section class="band">', 0, i)
        c = c[:j] + f'<section class="band {cls}">' + c[j + len('<section class="band">'):]
    # Each black-and-white picture writes its moves above it (one big before picture, Boaz 2026-12-19),
    # so the moves line under it goes.
    import re
    c = re.sub(r'(<img src="img/bw/[^>]*>)(<code>.*?</code>)?( ×2)?', r'\1', c)
    with open(os.path.join(HERE, "cheat-sheet-bw.html"), "w") as f:
        f.write(c)
    print("wrote cheat-sheet-bw.html")


if __name__ == "__main__":
    main()
