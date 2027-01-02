"""The guide's step 2 cases for the videos: number, colour, title, rank, outlines, moves and picture, read from the guide's own page.

    python3 step2_cases.py                    # lists them, and checks the page against model.STEP2_LIST
    python3 step2_cases.py pictures           # guide-pictures/1-R.png ...: the page's pictures for make.py (needs node and Chromium)

make.py uses it for `pic`, `pair`, `case`, `cube 1-R:2`, `match 1-R` and `nofit 1-R`. Run "pictures" again when the guide's pictures change.
The cubes are those of ../step2_video_cubes.txt; `1-R:2` is the second line of `1-R`.
"""
import functools
import html
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "..", "..", "guides", "bandaged-5x5")
PICTURES = os.path.join(HERE, "guide-pictures")
sys.path[:0] = [GUIDE, os.path.join(HERE, "..")]
_argv, sys.argv = sys.argv, sys.argv[:1]
import model as M  # noqa: E402
import step2_video_cases as V  # noqa: E402  (the recipe, and what each picture asks for)
sys.argv = _argv
URL = "boaznahum.github.io/cubes-solutions/guides/bandaged-5x5/"


def cells(words):
    """"F52 F42" -> (("F", (position, position))): the face the outline is on, and its two places."""
    return words[0], tuple(M.grid_sticker(w[0], int(w[1]), int(w[2]))[0] for w in words.split())


def _read():
    page = open(os.path.join(GUIDE, "index.html"), encoding="utf-8").read()
    moves = {f"{num}-{o[0][-1]}": (o[1], colour, title) for num, colour, title, opts in M.STEP2_LIST for o in opts}
    out = {}
    for num, colour, title, rank, rest in re.findall(
            r'<h4 id="step2-p(\d+)" data-colour="(\w+)"><span class="s2-n">\d+</span> (.*?) <span class="s2-rank">(.*?)</span></h4>(.*?)</section>', page, re.S):
        for img in re.findall(r"<img [^>]*>", rest):
            at = {k: html.unescape(v) for k, v in re.findall(r'([\w-]+)="([^"]*)"', img)}
            name = re.search(r"img/(s2l-\d+-(.*?)\.svg)", at["src"])
            cid = f"{num}-{name[2][-1]}"
            assert moves[cid] == (at["data-moves"], colour, html.unescape(title)), cid
            purple = next((cells(at["data-" + k]) for k in ("alsofree", "occupied") if at.get("data-" + k)), None)
            out[cid] = dict(num=num, colour=colour, title=html.unescape(title), rank=rank, moves=at["data-moves"], file=name[1],
                            tile=cells(at["data-tile"]), free=cells(at["data-free"]) if at.get("data-free") else None, purple=purple,
                            red=tuple(cells(r.strip()) for r in at.get("data-red", "").split(",") if r.strip()))
    assert len(out) == len(moves) == 22, len(out)
    return out


CASES = _read()
CHECKS = {c[0]: c[3] for c in V.CASES}


def why_not(state, cid):
    """What this case asks for and the cube doesn't have ([] = it fits)."""
    return V.why_not(state, CHECKS[cid])


@functools.lru_cache(None)
def _lines():
    out = {}
    for ln in open(os.path.join(HERE, "..", "step2_video_cubes.txt"), encoding="utf-8"):
        if ln[0] != "#":
            key, _, rest = ln.partition(" ")
            out.setdefault(key, []).append(rest.partition(" ; ")[0].split(" ", 2))
    return out


def landed(cid):
    """Where the tile of the purple slot lies after the moves of this case."""
    moved = M.where(M.run(CASES[cid]["moves"]))
    return tuple(moved[p] for p in CASES[cid]["purple"][1])


def cube(name):
    """The start words (scramble and moves) of cube "1-R:2", or None."""
    key, _, n = name.partition(":")
    if key not in _lines():
        return None
    _, scramble, moves = _lines()[key][int(n or 1) - 1]
    return f"{scramble} {moves.strip()}"


def after_step1(i):
    """The scramble full:1:i with step 1 done, held as the whole step 2 starts; or the cube adv1-1 of ../step2_advanced_cubes.txt.

    The cubes of the finished films have their step 1 moves in step2_film_cubes.txt and step2_advanced_cubes.txt: the 3x3 solver
    finds other moves when the 3x3 guide changes, and then the films' scripts don't fit their cubes."""
    name, where = ("step2_advanced_cubes.txt", 3) if i.startswith("adv") else ("video/step2_film_cubes.txt", 2)
    for ln in open(os.path.join(HERE, "..", name), encoding="utf-8"):
        if ln.startswith(i + " "):
            words = ln.split(" ; ")[0].split()
            _, seed, n = words[where - 1].split(":")
            return M.run(" ".join(words[where:]), V.T.make("full", int(seed) if seed.isdigit() else seed, int(n)))
    return V.start(int(i))[0]


if __name__ == "__main__":
    if sys.argv[1:] == ["pictures"]:
        os.makedirs(PICTURES, exist_ok=True)
        js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const a of process.argv.slice(1)){const [svg,png]=a.split('>');const p=await b.newPage({viewport:{width:900,height:700},deviceScaleFactor:2});
await p.setContent('<body style="margin:0"><style>img{width:900px;display:block}</style>'+'<img src="data:image/svg+xml;base64,'+require('fs').readFileSync(svg).toString('base64')+'">');
await p.waitForTimeout(100);await (await p.$('img')).screenshot({path:png});await p.close()}await b.close()})()"""
        root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True, check=True).stdout.strip()
        subprocess.run(["node", "-e", js, *[f"{GUIDE}/img/{c['file']}>{PICTURES}/{cid}.png" for cid, c in CASES.items()]], check=True,
                       env={**os.environ, "NODE_PATH": root})
        from PIL import Image
        for cid in CASES:
            f = f"{PICTURES}/{cid}.png"
            Image.open(f).convert("RGB").quantize(192, dither=Image.Dither.NONE).save(f, optimize=True)
        print(sum(os.path.getsize(f"{PICTURES}/{c}.png") for c in CASES) // 1024, "KB")
    for cid, c in CASES.items():
        print(f"{cid:5} {c['colour']:6} {c['rank']:10} {c['title']}: {c['moves']}")
