"""Make the black-and-white cheat sheet of the Redi Barrel guide, guides/redi-barrel/cheat-sheet-bw.html, from the colour sheet: the same words, with
the pictures img/bw/ (figures.py draws them together with the coloured ones). Change cheat-sheet.html, never the page made here.

    python3 tools/redi-barrel/bw_sheet.py
"""
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "redi-barrel")
CHANGES = [
    (r"<title>Redi Barrel Cheat Sheet</title>", "<title>Redi Barrel Cheat Sheet (black and white)</title>\n<!-- Made by tools/redi-barrel/bw_sheet.py: change cheat-sheet.html, not this page. -->"),
    (r"on one printable page: every case of the three steps with its picture and its moves\.", "on one page, for a black-and-white printer (letters for colours): every case of the three steps with its picture and its moves."),
    (r"redi-barrel/cheat-sheet\.html", "redi-barrel/cheat-sheet-bw.html"),
    (r'href="cheat-sheet-bw\.html">Black and white<', 'href="cheat-sheet.html">In colour<'),
    (r"logo-round-96\.png", "logo-round-gray-96.png"),
    (r"cheat sheet</h1>", "<small>Letters are colours. Grey doesn't matter.</small></h1>"),
    (r"img/cheat-", "img/bw/"),
    (r"Flat side \(light\)", "Flat side (striped)"),
    (r"</style>", "  .sheet h1 small { font-size: .6em; font-weight: 600; }\n  .sheet img { background: #fff; }\n  .sheet .logo { background: none; }\n  @media print { .sheet, .sheet code { color: #000; } }\n</style>"),
]


def main():
    page = open(os.path.join(ROOT, "cheat-sheet.html"), encoding="utf-8").read()
    for old, new in CHANGES:
        page, n = re.subn(old, lambda _: new, page)
        assert n, old
    for name in re.findall(r'src="(img/bw/[^"?]+)', page):
        drawn = open(os.path.join(ROOT, name), encoding="utf-8").read()
        drawn = drawn.split("</style>")[1]
        assert not [c for c in re.findall(r"#([0-9a-f]{6})\b", drawn) if c != "1f1f1c" and len({c[:2], c[2:4], c[4:]}) > 1], f"a colour in {name}"
    with open(os.path.join(ROOT, "cheat-sheet-bw.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print("wrote cheat-sheet-bw.html")


if __name__ == "__main__":
    main()
