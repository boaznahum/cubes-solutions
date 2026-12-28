"""The arrows of finished pictures from orange, or dark dashed, to purple with a white edge, without drawing the puzzle in Blender again (Boaz, 2026-12-28).
It does to a picture what figures.py now does by itself. Ran once over img/; real3d_guide.py makes the same from now on.
    python3 tools/shengshou-five-axis-5x5/purple_arrows.py FILE.svg ..."""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../guides/shengshou-five-axis-5x5"))
import figures as F  # noqa: E402

SHAFT = r'<(line x1="(?P<x0>[-\d.]+)" y1="(?P<y0>[-\d.]+)" x2="(?P<x1>[-\d.]+)" y2="(?P<y1>[-\d.]+)"|path d="(?P<d>[^"]+)" fill="none") stroke="{}"'
EDGE = re.compile(SHAFT.format("(?:#26262a|#fff)") + r' stroke-width="(?:7|7\.5|8)" stroke-linecap="round"/>$')
INK = re.compile(SHAFT.format("(?:#f08a24|#222)") + r' stroke-width="(?P<w>[\d.]+)"(?P<more>[^/]*) marker-end="url\(#(?P<tip>ah|ao)\)"(?P<both> marker-start="url\(#ah2\)")?/>(?P<end></svg>)?$')
TIPS = re.compile(r'<defs><marker id="(ah|ao)" .*</defs>$')
DASHED = re.compile(r'<line [^>]*url\(#ao\)')      # its first dashed arrow is a straight one: smaller heads


class Lines:
    def __init__(self):
        self.p = []


def purple(text):
    out = Lines()
    for line in text.split("\n"):
        tips, ink = TIPS.match(line), INK.match(line)
        if tips:
            out.p.append(F.tips("ah", 18.4, "ah2") if tips.group(1) == "ah" else F.tips("ao", 14 if DASHED.search(text) else 16))
        elif ink:
            assert EDGE.match(out.p[-1]), line
            out.p.pop()
            d = ink["d"] or f'M{ink["x0"]},{ink["y0"]} L{ink["x1"]},{ink["y1"]}'
            dash = re.search(r' stroke-dasharray="[^"]+"', ink["more"])
            F.two_lines(out, d, float(ink["w"]) if "." in ink["w"] else int(ink["w"]), ink["tip"], "ah2" if ink["both"] else None,
                        dash[0] if dash else "", "round" if 'linecap="round"' in ink["more"] else "butt")
            start = [re.search(r'd="(M[^ ]+)', x)[1] for x in out.p[-4:] if x.startswith("<path d=")]
            if ink["d"] and len(start) == 4 and len(set(start)) == 1:      # two halves of one arrow: both white edges first
                out.p[-4:] = [out.p[-4], out.p[-2], out.p[-3], out.p[-1]]
            out.p[-1] += ink["end"] or ""
        else:
            out.p.append(line)
    text = "\n".join(out.p)
    for a, b in (("An orange", "A purple"), ("an orange", "a purple"), ("Orange", "Purple"), ("orange", "purple")):
        text = re.sub(a + r"(?= (?:double )?arrow)", b, text)
    return text


if __name__ == "__main__":
    for name in sys.argv[1:]:
        with open(name, encoding="utf-8") as fh:
            old = fh.read()
        new = purple(old)
        if new != old:
            with open(name, "w", encoding="utf-8") as fh:
                fh.write(new)
            print("purple:", os.path.basename(name))
