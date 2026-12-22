"""Step 2 as a page a person can follow (Boaz, 2026-12-22): PREVIEW page, not yet the guide. Hold an empty place in
front, turn the bottom, stop when a tile is in one of three pictures, do its moves; a turn that won't go is undone; if
nothing goes anywhere, one of five second moves. From step2_five_places.py (tested there with a random reader).
    VENV/bin/python tools/bandaged-5x5/step2_human_page.py OUTDIR            # realistic pictures (real3d_guide.py)
    python3 tools/bandaged-5x5/step2_human_page.py OUTDIR plain              # quick, flat pictures
    ... OUTDIR [plain] 1R 1L                                                 # only these pictures
    python3 tools/bandaged-5x5/step2_human_page.py OUTDIR page               # OUTDIR/page.html, pictures inside it
Design tool; run from anywhere."""
import base64
import html
import os
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT, REST = os.path.abspath(sys.argv[1]), sys.argv[2:]
sys.argv = [sys.argv[0], "none"]
sys.path.insert(0, HERE)
import step2_five_places as F  # noqa: E402  (chdirs to the guide folder)
import figures as G  # noqa: E402
M, T = F.M, F.T
sys.argv = sys.argv[:1]

# number: (place in step2_five_places, title, what to see, shadow faces drawn, how the cube is made (right, left; None: moves undone))
PICS = {
    "1": ("S", "Standing", "A tile stands in the bottom two rows of the front, on the other side of centre from the "
          "empty place.", (), (None, None)),
    "2": ("W", "Flat on white", "A tile lies flat on white. Its end is in front, right under the empty place.",
          ("bottom",), (None, None)),
    "3": ("L", "Lying across", "A tile lies across row 4 of the front, at one edge. Here the empty place is not in front: "
          "it is round the corner at the other end of the front.", ("left",), (None, None)),
    "4": ("S2", "Standing, as Picture 1", "", (), ("r Dw2 r Dw2 r'", "l' Dw2 l' Dw2 l")),
    "5": ("W2", "Flat on white, as Picture 2", "", ("bottom",), ("Fw d' Fw'", "Fw' d Fw")),
    "6": ("L2", "Lying across, as Picture 3", "", ("left",), ("y2 F' d' F y2 Lw Fw' r Fw Lw'", "y2 F d F' y2 Rw' Fw l' Fw' Rw")),
    "7": ("U", "Standing right under the empty place", "A tile stands in the bottom two rows of the front, right under "
          "the empty place. It moves out of the way.", ("left",),
          ("y2 Rw' Fw l' Fw' Rw y2 Dw Fw d Fw'", "y2 Lw Fw' r Fw Lw' y2 Dw' Fw' d' Fw")),
    "8": ("Y", "Flat on yellow", "A tile lies flat on yellow. Turn the whole cube until its end is at the back. The place "
          "at the back, right under that end, is empty. The tile comes down in front.", ("back",),
          ("r' Fw2 l Fw2 r", "l Fw2 r' Fw2 l'")),
}


def cube_of(num, k):
    place, _, _, _, make = PICS[num]
    see, moves = F.PLACES[place][k]
    st = M.run(make[k]) if make[k] else M.run(T.inv(moves))
    assert T.holds(st, see) and M.legal(moves, st, M.BARS) and T.yellow_ok(st) and T.yellow_ok(M.run(moves, st)), (num, k)
    return see, moves, st


def fig(num, k):
    see, moves, st = cube_of(num, k)
    after = M.run(moves, st)
    cells = [w for s in see if s.startswith("tile") for w in s.split()[1:]]
    at = {M.grid_sticker(c[0], int(c[1]), int(c[2]))[0] for c in cells}
    tile = next(t for t in M.EDGE_TILES if {M.where(st)[x] for x in t} == at)
    need = {tuple(s.split()[1:]) for s in see if s.startswith("empty")}
    empty = [t for t in M.EDGE_TILES if M.tile_place(t[0]) in need]
    show = lambda hp: hp in G.YELLOW_LAYER or hp in tile  # noqa: E731
    left_needed = num in "36" and k == 0 or num == "7" and k == 0
    only = tuple(s for s in PICS[num][3] if s != "left" or left_needed)
    side = ("right", "left")[k]
    f = G.Fig(0, 0, f"Picture {num}, empty place {side} of centre. Before: the tile has an orange outline, the empty place "
                    f"a cyan one. {moves}. After.")
    G.SHADOW_D = 4.2
    G.cube(f, st, 0, 0, 17, track=[M.where(st)[x] for x in tile], show=show, shadows=bool(only), only=only or None, target=empty)
    ax = G._bbox(f.p)[2] + 12
    long = max(96, 11.5 * len(moves) + 16)          # the moves in one line over the arrow
    f.text(ax + long / 2, -20, moves, 18, True, mono=True)
    f.arrow(ax, -6, ax + long)
    aside = tuple(s for s in only if s == "left")   # after: the left face only where the tile goes there
    G.cube(f, after, ax + long + (122 if aside else 64), 0, 13, track=[M.where(after)[x] for x in tile], show=show,
           shadows=bool(aside), only=aside or None, front=False)
    x0, y0, x1, y1 = G._bbox(f.p)
    f.w, f.h = x1 - x0 + 16, y1 - y0 + 16
    f.p = [f'<g transform="translate({8 - x0:.0f},{8 - y0:.0f})">'] + f.p + ["</g>"]
    f.save(f"h{num}{'RL'[k]}.svg")


NAMES = [n + s for n in PICS for s in "RL"]
WANT = [r for r in REST if r in NAMES] or NAMES


def main():
    os.makedirs(G.OUT, exist_ok=True)
    for n in WANT:
        fig(n[0], "RL".index(n[1]))


def page():
    def img(name):
        return "data:image/svg+xml;base64," + base64.b64encode(open(os.path.join(OUT, "img", name), "rb").read()).decode()

    def pic(num):
        place, title, see, _, _ = PICS[num]
        out = [f'<h3 id="p{num}"><span class="n">{num}</span>{html.escape(title)}</h3>']
        out += [f"<p>{html.escape(see)}</p>"] if see else []
        out.append('<div class="two">')
        for k, side in enumerate(("right", "left")):
            cap = {"3": f"Tile at the {side} edge", "6": f"Tile at the {side} edge",
                   "8": f"Tile {side} of centre"}.get(num, f"Empty place {side} of centre")
            mv = F.PLACES[place][k][1]
            out.append(f'<figure><img src="{img(f"h{num}{"RL"[k]}.svg")}" alt="Picture {num}. {cap}: '
                       f'{html.escape(mv)}"><figcaption>{cap}: <code>{html.escape(mv)}</code></figcaption></figure>')
        return "\n".join(out + ["</div>"])

    body = f"""<h1>Step 2: the long tiles up</h1>
<p class="lead"><strong>Goal:</strong> the 8 long tiles stand in the top two rows, next to yellow. Any colour, on any side.</p>
<figure class="goal"><img src="{'data:image/svg+xml;base64,' + base64.b64encode(open('img/goal2.svg', 'rb').read()).decode()}" alt="The goal of step 2"></figure>
<h2>What to do</h2>
<ol class="do">
<li>Hold yellow on top. Turn the whole cube until <strong>an empty place is in front</strong>: top two rows, left or right of centre, with no long tile in it.</li>
<li>Turn the bottom two layers (<code>Dw</code>) one step at a time. <strong>Stop when a tile looks like Picture 1, 2 or 3.</strong></li>
<li>Do the moves under that picture. One more tile is up. Go back to 1.</li>
</ol>
<p class="box"><strong>A turn won't go?</strong> A tile blocks it. Undo the turns you just made, last one first. Then keep looking: turn the bottom on, or take another empty place.</p>
<p class="box"><strong>Nothing goes, at any empty place?</strong> Do <a href="#second">one of the second moves</a>, once. Then go back to 1.</p>
<p>In the pictures, <span class="cy">cyan</span> is the empty place and <span class="or">orange</span> is the tile that goes there. A face that you can't see from the front floats next to the cube. All other tiles are grey: they can be anywhere.</p>
<p>The moves: <code>Fw</code> turns the front two layers together (<code>Rw</code>, <code>Lw</code>, <code>Dw</code> the same way). A small letter (<code>r</code>, <code>l</code>, <code>d</code>, <code>f</code>) turns only the second layer, the one behind the face.</p>
<h2>Pictures 1 to 3: a tile goes up</h2>
{pic("1")}{pic("2")}{pic("3")}
<h2 id="second">Second moves: only when nothing above goes</h2>
<p>Do any one of these that goes, once. Then go back to Pictures 1 to 3. Another tile may come down: that is fine, you never end with fewer tiles up.</p>
{pic("4")}{pic("5")}{pic("6")}{pic("7")}{pic("8")}
"""
    css = """:root{--bg:#fbfaf6;--ink:#1d1d1b;--mut:#66645e;--line:#dcd9cf;--card:#fff;--cy:#007fa3;--or:#b85c00}
@media (prefers-color-scheme:dark){:root{--bg:#191917;--ink:#ecebe6;--mut:#aaa89f;--line:#3a3934;--card:#22211e;--cy:#33d6ff;--or:#ffa24d}}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 system-ui,sans-serif}main{max-width:860px;margin:0 auto;padding:20px 16px 60px}
h1{font-size:1.6rem;margin:0 0 8px}h2{font-size:1.25rem;margin:36px 0 8px;padding-top:14px;border-top:1px solid var(--line)}h3{font-size:1.1rem;margin:28px 0 4px;display:flex;align-items:center;gap:10px}
.n{display:inline-grid;place-items:center;width:1.9em;height:1.9em;border-radius:50%;background:var(--ink);color:var(--bg);font-weight:700}
.do li{margin:0 0 10px}.box{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 14px;margin:10px 0}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:14px}figure{margin:0;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px}
figure img{width:100%;display:block;max-height:300px}figcaption{margin-top:6px}.goal{max-width:210px}code{font:600 1.02em ui-monospace,Menlo,monospace}.cy{color:var(--cy);font-weight:700}.or{color:var(--or);font-weight:700}a{color:var(--cy)}"""
    open(os.path.join(OUT, "page.html"), "w", encoding="utf-8").write(
        f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>Step 2, easier to follow (preview)</title><style>{css}</style></head><body><main>{body}</main></body></html>\n")
    print("wrote page.html")


if __name__ == "__main__":
    G.main = main
    if "page" in REST:
        page()
    elif "plain" in REST:
        G.OUT = os.path.join(OUT, "img")
        main()
    else:
        sys.argv = [os.path.join(HERE, "real3d_guide.py"), "--out", OUT] + [f"h{n}.svg" for n in WANT]
        runpy.run_path(sys.argv[0], run_name="real3d")
