"""Step 2 as a page a person can follow (Boaz, 2026-12-22): PREVIEW page, not yet the guide. His two cases: the slot
opposite the destination (on the opposite face) is free, so the move is simple (Case A, Pictures 1 and 2), or occupied, so
the move must preserve it (Case B, Pictures 3 and 4); Picture 5, a tile lying across; else the first of Pictures 6 to 10 that
goes, never the same twice in a row. A turn that won't go is undone (the undo is printed). Tested as step2_two_free.py page.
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
sys.argv = [sys.argv[0], OUT]
sys.path.insert(0, HERE)
import step2_two_cases as C  # noqa: E402
sys.argv = [sys.argv[0], "none"]
import step2_five_places as F  # noqa: E402  (chdirs to the guide folder)
import figures as G  # noqa: E402
M, T = F.M, F.T
sys.argv = sys.argv[:1]

# number: (place in step2_five_places, title, what to see, shadow faces drawn or the case of step2_two_cases.py, how the
# cube is made (right, left; None: moves undone), the turns at which it can be felt to be blocked (step2_try_order.py rates))
PICS = {
    "1": ("W2", "Flat on white", "The tile lies flat on white. Its end shows in the bottom row of the front, <strong>right "
          "under</strong> the destination.", "A1", None, (1,)),
    "2": ("S2", "Standing", "The tile stands in the bottom two rows of the front, on the <strong>other side of the "
          "centre</strong> from the destination.", "A2", None, (2,)),
    "3": ("W", "Flat on white", "The tile lies as in Picture 1: its end right under the destination.", "B1", None, (2,)),
    "4": ("S", "Standing", "The tile stands as in Picture 2: on the other side of the centre from the destination.",
          "B2", None, (1, 3)),
    "5": ("L", "Lying across", "The tile lies across the front, in the second row from the bottom, at one edge. The "
          "destination is <strong>not in front</strong>: it is on the side, round the corner at the other end of that row, "
          "in the slot nearest the front. Its opposite can be free or occupied: these moves preserve it.",
          ("left",), (None, None), (2,)),
    "6": ("L2", "Lying across, as Picture 5", "", ("left",),
          ("y2 F' d' F y2 Lw Fw' r Fw Lw'", "y2 F d F' y2 Rw' Fw l' Fw' Rw"), (3,)),
    "7": ("W2", "Flat on white, the opposite occupied", "The simple move of Picture 1. The opposite tile comes down.",
          "C1", None, (1,)),
    "8": ("U", "Standing right under the free slot", "The free slot is in front. A tile stands in the bottom two rows "
          "of the front, right under it. These moves don't put it up: they turn it so that it lies across. Then start again.",
          ("left",),
          ("y2 Rw' Fw l' Fw' Rw y2 Dw Fw d Fw'", "y2 Lw Fw' r Fw Lw' y2 Dw' Fw' d' Fw"), (2,)),
    "9": ("S2", "Standing, the opposite occupied", "The simple move of Picture 2. The opposite tile comes down.",
          "C2", None, (2,)),
    "10": ("Y", "Flat on yellow", "A tile lies flat on yellow, its end at the back. The slot at the back, right under that "
           "end, is free (dashed). The tile comes down into the front slot. A tile that was there goes to the bottom.",
           ("back",), ("r' Fw2 l Fw2 r", "l Fw2 r' Fw2 l'"), (1,)),
}


def undo(num, k):
    """What to do when a turn won't go: the turn, and the turns before it taken back."""
    mv = F.PLACES[PICS[num][0]][k][1].split()
    out = []
    for i in PICS[num][5]:
        back = T.inv(" ".join(mv[:i - 1])) if i > 1 else ""
        nth = {1: "first", 2: "second", 3: "third"}[i]
        out.append(f"{nth} turn won't go: undo with <code>{html.escape(back)}</code>" if back else f"{nth} turn won't go: nothing to undo")
    return ". ".join(x[0].upper() + x[1:] for x in out) + "."


def cube_of(num, k):
    place, _, _, _, make, _ = PICS[num]
    see, moves = F.PLACES[place][k]
    st = M.run(make[k]) if make[k] else M.run(T.inv(moves))
    assert T.holds(st, see) and M.legal(moves, st, M.BARS) and T.yellow_ok(st) and T.yellow_ok(M.run(moves, st)), (num, k)
    return see, moves, st


def fig(num, k):
    if isinstance(PICS[num][3], str):               # one of the two cases: with the opposite slot on the back face
        return C.fig(PICS[num][3][0], int(PICS[num][3][1]), k, f"h{num}{'RL'[k]}.svg")
    see, moves, st = cube_of(num, k)
    after = M.run(moves, st)
    cells = [w for s in see if s.startswith("tile") for w in s.split()[1:]]
    at = {M.grid_sticker(c[0], int(c[1]), int(c[2]))[0] for c in cells}
    tile = next(t for t in M.EDGE_TILES if {M.where(st)[x] for x in t} == at)
    need = {tuple(s.split()[1:]) for s in see if s.startswith("empty")}
    empty = [t for t in M.EDGE_TILES if M.tile_place(t[0]) in need]
    show = lambda hp: hp in G.YELLOW_LAYER or hp in tile  # noqa: E731
    left_needed = num in ("5", "6", "8") and k == 0
    only = tuple(s for s in PICS[num][3] if s != "left" or left_needed)
    side = ("right", "left")[k]
    f = G.Fig(0, 0, f"Picture {num}, empty place {side} of centre. Before: the tile has an orange outline, the empty place "
                    f"a cyan one. {moves}. After.")
    G.SHADOW_D = 4.2
    G.cube(f, st, 0, 0, 17, track=[M.where(st)[x] for x in tile], show=show, shadows=bool(only), only=only or None,
           target=() if num in ("8", "10") else empty)
    if num in ("8", "10"):                          # the tile doesn't go to this slot: no cyan, only the thin mark
        f.p.insert(0, "<style>.look{fill:none;stroke:#1f1f1c;stroke-dasharray:3 2.5}.lookh{fill:none;stroke:#fff}</style>")
        G._pair_marks(f, empty, 0, 0, 17, bool(only), (("lookh", 3.6), ("look", 1.6)), 0.93, 0.43)
    if left_needed:                                 # the floating left face: which end is next to the front
        x, y = G.proj((-2.5 - G.SHADOW_D, -2.5, 2.5), 0, 0, 17)
        f.text(x - 4, y + 16, "front edge", 12, cls="muted", anchor="start")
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
        fig(n[:-1], "RL".index(n[-1]))


def page():
    def img(name):
        return "data:image/svg+xml;base64," + base64.b64encode(open(os.path.join(OUT, "img", name), "rb").read()).decode()

    def pic(num):
        place, title, see, _, _, _ = PICS[num]
        out = [f'<h3 id="p{num}"><span class="n">{num}</span>{html.escape(title)}</h3>']
        out += [f"<p>{see}</p>"] if see else []
        out.append('<div class="two">')
        for k, side in enumerate(("right", "left")):
            cap = ("Moves", "Mirror")[k]
            mv = F.PLACES[place][k][1]
            out.append(f'<figure><img src="{img(f"h{num}{"RL"[k]}.svg")}" alt="Picture {num}. {cap}: '
                       f'{html.escape(mv)}"><figcaption>{cap}: <code>{html.escape(mv)}</code><small>{undo(num, k)}</small></figcaption></figure>')
        return "\n".join(out + ["</div>"])

    body = f"""<h1>Step 2: the long tiles up</h1>
<p class="lead"><strong>Goal:</strong> the 8 long tiles left and right of the centres (orange outline) stand in the top two rows, next to yellow. Any colour, on any side.</p>
<figure class="goal"><img src="{'data:image/svg+xml;base64,' + base64.b64encode(open('img/goal2.svg', 'rb').read()).decode()}" alt="The goal of step 2"></figure>
<h2>Words</h2>
<ul class="do">
<li><strong>Slot:</strong> the place for one long tile, in the top two rows, next to the centre. It is <strong>free</strong> when no long tile stands in it (a tile lying flat on yellow may have its end above it).</li>
<li><strong class="cy">Destination:</strong> the free slot where the tile goes. The moves take <strong>one tile to one slot</strong>.</li>
<li><strong>Opposite:</strong> the slot straight across the cube from the destination. Destination on the front: the opposite is on the back. You only look at it, to know which moves to take.</li>
</ul>
<h2>What to do</h2>
<ol class="do">
<li>Hold yellow on top. Turn the whole cube until a <strong>free slot is in front</strong>. That is the destination.</li>
<li>Look at its <strong>opposite</strong>, on the back. <strong>Free: <a href="#a">Case A</a>. Occupied: <a href="#b">Case B</a>.</strong> If you can choose, take Case A: it is simpler.</li>
<li>Turn the bottom two layers (<code>Dw</code>), up to a full round, until a tile lies as in a picture of your case.</li>
<li>Do the moves. One more tile is up. Start again at 1.</li>
<li><strong>A turn won't go?</strong> Another tile blocks it. Undo as written under the picture, and try the other picture.</li>
<li><strong>Neither goes?</strong> Take another free slot. If none works: <a href="#c">Picture 5</a>, then <a href="#second">Pictures 6 to 10</a>.</li>
</ol>
<p>Done when all 8 tiles are up.</p>
<p>In the pictures, <span class="cy">cyan</span> is the destination and <span class="or">orange</span> is the tile. A face that you can't see from the front floats next to the cube, as if you look through the cube. A thin line is only something to look at: it is free (dashed) or occupied (full line). Grey: can be anything.</p>
<p>The moves: <code>Fw</code> turns the front two layers together (<code>Rw</code>, <code>Lw</code>, <code>Dw</code> the same way). A small letter (<code>r</code>, <code>l</code>, <code>d</code>, <code>f</code>) turns only the second layer, the one behind that face. Each turns clockwise as you look at that face; <code>'</code> is the other way, <code>2</code> is twice.</p>
<h2 id="a">Case A: the opposite is free</h2>
<p>There is nothing to preserve, so the moves are simple.</p>
{pic("1")}{pic("2")}
<h2 id="b">Case B: the opposite is occupied</h2>
<p>The simple moves would bring the opposite tile down. These moves preserve it.</p>
{pic("3")}{pic("4")}
<h2 id="c">A tile lies across</h2>
{pic("5")}
<h2 id="second">Pictures 6 to 10: only when nothing above goes</h2>
<p>Do the first one that goes, once, and start again at 1. These move the tiles round so that the pictures above can work. Another tile may come down, but you never end with fewer tiles up.</p>
<p class="box"><strong>Here again next time?</strong> Don't do the same picture twice in a row, or you go in a circle. Take the next one that goes.</p>
{pic("6")}{pic("7")}{pic("8")}{pic("9")}{pic("10")}
"""
    css = """:root{--bg:#fbfaf6;--ink:#1d1d1b;--mut:#66645e;--line:#dcd9cf;--card:#fff;--cy:#007fa3;--or:#b85c00}
@media (prefers-color-scheme:dark){:root{--bg:#191917;--ink:#ecebe6;--mut:#aaa89f;--line:#3a3934;--card:#22211e;--cy:#33d6ff;--or:#ffa24d}}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 system-ui,sans-serif}main{max-width:860px;margin:0 auto;padding:20px 16px 60px}
h1{font-size:1.6rem;margin:0 0 8px}h2{font-size:1.25rem;margin:36px 0 8px;padding-top:14px;border-top:1px solid var(--line)}h3{font-size:1.1rem;margin:28px 0 4px;display:flex;align-items:center;gap:10px}
.n{display:inline-grid;place-items:center;width:1.9em;height:1.9em;border-radius:50%;background:var(--ink);color:var(--bg);font-weight:700}
.do li{margin:0 0 10px}.box{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 14px;margin:10px 0}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:14px}figure{margin:0;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px}
figure img{width:100%;display:block;max-height:300px}figcaption{margin-top:6px}figcaption>code{display:block;white-space:nowrap}figcaption small{display:block;color:var(--mut);font-size:.88em;margin-top:4px}.goal{max-width:210px}code{font:600 1.02em ui-monospace,Menlo,monospace}.cy{color:var(--cy);font-weight:700}.or{color:var(--or);font-weight:700}a{color:var(--cy)}"""
    open(os.path.join(OUT, "page.html"), "w", encoding="utf-8").write(
        f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        "<title>Bandaged 5x5, step 2 (preview)</title>"
        '<meta name="claude:search" content="A step-by-step guide page for step 2 of the bandaged 5x5 cube: putting the 8 long tiles next to yellow. Two cases, the opposite slot free or occupied, and numbered pictures, each with its mirror picture, with the moves, the cube after them and how to undo a turn that is blocked.">'
        f"<style>{css}</style></head><body><main>{body}</main></body></html>\n")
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
