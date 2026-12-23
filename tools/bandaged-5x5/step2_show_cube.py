"""Show one cube of the watcher's runs (Boaz, 2026-12-22: "Can you show me the case that failed 8 tiles down"): the cube as it
starts, every loose long tile outlined, then each case that the page's robot plays on it, before and after.
    python3 tools/bandaged-5x5/step2_show_cube.py PAGE.html w5000 1758 OUTDIR [READER]
    python3 tools/bandaged-5x5/step2_show_cube.py PAGE.html CUBES.json 0 OUTDIR [READER]      # cube 0 of a file of cubes
Writes OUTDIR/start.html and OUTDIR/steps.html (screenshot: page-shot.js). READER: another number, another order of choices.
Orange: the long tiles that are down (in the steps: the tile the moves take). Cyan: the free slot. Run from anywhere."""
import html
import json
import os
import random
import sys

PAGE_FILE, SEED, INDEX, OUT = sys.argv[1], sys.argv[2], int(sys.argv[3]), os.path.abspath(sys.argv[4])
READER = sys.argv[5] if len(sys.argv) > 5 else f"{SEED}:{INDEX}"
FILE = os.path.abspath(SEED) if os.path.exists(SEED) else None
PAGE = open(PAGE_FILE, encoding="utf-8").read()
sys.argv = [sys.argv[0], "none"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_robot as B  # noqa: E402
import figures as G  # noqa: E402
M = B.M
os.makedirs(os.path.join(OUT, "img"), exist_ok=True)
G.OUT = os.path.join(OUT, "img")
G.SHADOW_D = 4.6
AT = {v: k for k, v in B.SEEN_AS.items()}


def draw(name, st, tiles, free=(), size=17):
    """The cube with all its hidden faces beside it; tiles, free: places such as "F42 F52"."""
    f = G.Fig(0, 0, name)
    f.whole_marks = True
    mine = {p for t in M.EDGE_TILES for p in t}
    G.cube(f, st, 0, 0, size, track=[p for t in tiles for p in AT[t]], show=lambda hp: hp in G.YELLOW_LAYER or hp in mine,
           shadows=True, target=[AT[t] for t in free])
    x0, y0, x1, y1 = G._bbox(f.p)
    f.w, f.h = x1 - x0 + 16, y1 - y0 + 20
    f.p = [f'<g transform="translate({8 - x0:.0f},{12 - y0:.0f})">'] + f.p + ["</g>"]
    f.save(name + ".svg")
    return f'<img src="img/{name}.svg" alt="">'


def write(name, body):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write("<!DOCTYPE html><meta charset=utf-8><style>body{font:18px/1.4 system-ui,sans-serif;margin:16px;background:#fff;color:#1f1f1c}"
                "h2{font-size:20px;margin:0 0 6px}.s{border-top:1px solid #ddd;padding:12px 0;display:flex;align-items:center;gap:18px;flex-wrap:wrap}"
                "code{font-weight:700;font-size:19px}p{margin:0 0 8px}</style>" + body)


if __name__ == "__main__":
    if FILE:
        cube = B.Cube(tuple(json.load(open(FILE))[INDEX]))
    else:
        run = B.T.Run(B.T.make("full", SEED, INDEX))
        B.T.step1(run)
        cube = B.Cube(run.st)
    ups = {f"{f}1{c} {f}2{c}" for f in "FRBL" for c in "24"}
    down = sorted(cube.look() - ups)
    write("start.html", f"<h2>{len(down)} long tiles are down (orange)</h2>" + draw("start", cube.st, down, size=24))
    bot, body, n = B.Robot(PAGE, random.Random(READER)), "", 0
    while not cube.all_up() and n < 12:
        hit = bot.search(cube)
        if not hit:
            body += "<p>No case fits.</p>"
            break
        n += 1
        num, colour, turns, moves = hit
        case = next(d for k, _, d in bot.cases if k == num)
        before = draw(f"s{n}a", cube.st, [t for t in cube.look() if set(t.split()) == set(case["tile"].split())],
                      [t for t in AT if set(t.split()) == set(case.get("free", "").split())], 13)
        assert cube.turn(moves)
        left = len(cube.look() - ups)
        print(f"{n}. {turns}: {colour} case {num}: {moves} -> {left} down")
        body += (f'<div class="s"><div><p><b>{n}.</b> {html.escape(turns)}</p><p>{colour} case {num.rstrip("m")}{" (mirror)" if "m" in num else ""}</p>'
                 f'<code>{html.escape(moves)}</code><p>then {left} down</p></div>{before}</div>')
    write("steps.html", body)
