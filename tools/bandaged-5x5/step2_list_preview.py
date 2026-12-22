"""Out of date (2026-12-22): a snapshot of the list as Pictures 1-9 of 2026-12-21; the page's list is
model.STEP2_LIST (Pictures 7a and 9 were removed, 10-12 became 9-11). Kept for history.
Preview page of step 2 as one ordered list of pictures (Boaz, 2026-12-21).

Each picture is either "puts a tile up" or "clears the way" (no tile goes up; it lets a picture
above work), as measured on real cubes. The loop (look from Picture 1 down, do the first match whose
red outlines are clear, look again from Picture 1) is said once at the top; "clears the way"
pictures repeat it under them, with a link to Picture 1.

Pictures: the cube big, with red outlines where another tile would block the moves, on all six
faces (left, back and bottom as shadow faces close to the cube), the moves, the cube after, small.
  inv      before = the moves undone from solved (only the tiles it moves are down)
  page     the page's own set-up (flat on yellow: the front place full)
  real:N   a real cube from the list's own runs where it put N tiles up (the other tiles grey)
  ...@k    only where alternative k of the alg's check holds
Writes <out>/index.html, style.css, alg-ids.js, img/*.svg.
    python3 tools/bandaged-5x5/step2_list_preview.py <out folder> ["<result line>"]
Design tool of the step 2 session (2026-12-21)."""
import html
import json
import os
import random
import re
import shutil
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
G_DIR = os.path.join(ROOT, "guides", "bandaged-5x5")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.abspath(sys.argv[1])
RESULT = sys.argv[2] if len(sys.argv) > 2 else ""
sys.argv = sys.argv[:1] + ["test"]
import step2_list_search as S  # noqa: E402  (chdirs to the guide folder)
import figures as G  # noqa: E402
import model as M  # noqa: E402
T = S.T

PUTS, CLEARS = "Puts a tile up", "Clears the way: no tile goes up"
# (number, kind, ids (left/right or one), how the picture's cube is made, what to look for)
PICTURES = [
    ("1", PUTS, ["s2-flat-R", "s2-flat-L"], "inv",
     "An empty place in front. Its tile lies flat on white, one end at the front edge under the place."),
    ("2", CLEARS, ["s2-yellow-L", "s2-yellow-R"], "real:0",
     "A tile lies flat on yellow, in the column of a full front place; the place behind it is empty. "
     "The tile on yellow goes up; the front tile drops flat on white, where the pictures above reach it."),
    ("3", PUTS, ["s2-p1-standing-R", "s2-p1-standing-L"], "inv",
     "An empty place in front, and the place behind it empty too. A tile stands in the front's bottom two rows, "
     "on the other side of centre."),
    ("4", PUTS, ["s2-standing-R", "s2-standing-L"], "inv",
     "An empty place in front. A tile stands in the front's bottom two rows, on the other side of centre."),
    ("5", PUTS, ["s2-p1-flat-L", "s2-p1-flat-R"], "inv",
     "An empty place in front, and the place behind it empty too. A tile lies flat on white, its end at the front "
     "edge under the place."),
    ("6", PUTS, ["s2-unblock-lying-L", "s2-unblock-lying-R"], "inv",
     "A tile lies across row 4 of the front at an edge; the place on the side face next to it is empty."),
    ("7a", PUTS, ["s2-unblock-stand-L", "s2-unblock-stand-R"], "inv@0",
     "An empty place in front. A tile lies across row 4 of the side face, at the back."),
    ("7b", CLEARS, ["s2-unblock-stand-L", "s2-unblock-stand-R"], "real:0@1",
     "An empty place in front. A tile stands right under it, in the front's bottom two rows. "
     "It moves aside, out of the way of the turns above."),
    ("8", CLEARS, ["s2-unblock-wide-L", "s2-unblock-wide-R"], "real:0",
     "A tile lies across row 4 of the front at an edge; the place on the side face next to it is empty, and "
     "Picture 6 is blocked. The tile goes up on the side face; the front place's tile comes down."),
    ("9", PUTS, ["s2-two"], "inv",
     "An empty place in front, left of centre. A tile stands in the front's bottom two rows, right of centre. "
     "Another lies flat on white, parallel to the front, one end at the left edge, in the bottom's row next to the "
     "front edge."),
]
ORDER = list(dict.fromkeys(c for _, _, ids, _, _ in PICTURES for c in ids))   # the list as step2_list_search runs it
G.SHADOW_D = 4.6        # the hidden faces close to the cube (Boaz, 2026-12-21: save space)
DB = {c["id"]: c for c in json.load(open(os.path.join(G_DIR, "algs.json")))["cases"]}


def frame(st, cid, alt=None):
    """(before, after) in the alg's own hold and set-up, where it is legal and its check holds."""
    c = T.BY_ID[cid]
    chk = c["conditions"]["check"]
    if alt is not None:
        chk = chk[alt]
    for t in T.YT:
        for su in [""] + T.powers("Dw"):
            if su and not M.legal(su, M.run(t, st) if t else st, M.BARS):
                continue
            s1 = M.run(T.join(t, su), st) if (t or su) else st
            if T.holds(s1, chk) and M.legal(c["moves"], s1, M.BARS):
                return s1, M.run(c["moves"], s1)
    return None


def real(cid, gain, alt=None):
    """A real cube where the list plays cid and gains `gain` tiles (in the alg's frame)."""
    for i in range(300):
        st, rng = S.start(3, i), random.Random(i)
        for _ in range(20):
            if S.ups(st) == 8:
                break
            by = {}
            for c, seq in T.candidates(st, "2"):
                by.setdefault(c, []).append(seq)
            hit = None
            for c in ORDER:
                ok = [s for s in by.get(c, ()) if M.legal(s, st, M.BARS)]
                if ok:
                    hit = (c, rng.choice(ok))
                    break
            if not hit:
                break
            nx = M.run(hit[1], st)
            if hit[0] == cid and S.ups(nx) - S.ups(st) == gain:
                fr = frame(st, cid, alt)
                if fr and S.ups(fr[1]) - S.ups(fr[0]) == gain:
                    return fr
            st = nx
    raise SystemExit(f"no real example of {cid} gaining {gain}")


def make(cid, how):
    alt = int(how.split("@")[1]) if "@" in how else None
    how = how.split("@")[0]
    if how == "inv":
        before = M.run(M.invert(DB[cid]["moves"]))
        if alt is not None:
            assert T.holds(before, T.BY_ID[cid]["conditions"]["check"][alt]), cid
        return before, M.SOLVED
    if how == "page":
        mk, seq = G.STEP2X["s2-yellow"][1]()
        before = M.run(mk)
        return before, M.run(seq, before)
    return real(cid, int(how.split(":")[1]), alt)


def bbox(parts):
    xs, ys = [], []
    for p in parts:
        for a, b in re.findall(r"(-?\d+\.?\d*),(-?\d+\.?\d*)", p):
            xs.append(float(a))
            ys.append(float(b))
        xs += [float(a) for a in re.findall(r' x="(-?\d+\.?\d*)"', p)]
        ys += [float(b) for b in re.findall(r' y="(-?\d+\.?\d*)"', p)]
    return min(xs), min(ys), max(xs), max(ys)


def draw(cid, how, name):
    before, after = make(cid, how)
    seq = DB[cid]["moves"]
    moved = [t for t in M.EDGE_TILES if M.where(before)[t[0]] != M.where(after)[t[0]]]
    own = [x for t in moved for x in t]
    blk = M.step2_blockers(before, seq, own_tile=own)
    show = lambda hp: hp in G.YELLOW_LAYER or hp in own  # noqa: E731
    f = G.Fig(0, 0, f"{cid}: before, red outlines where another tile would block {seq}; after")
    loc = M.where(before)
    G.cube(f, before, 0, 0, 15, track=[loc[x] for x in own], show=show, blk=blk, shadows=True)
    x0, y0, x1, y1 = bbox(f.p)
    ax = x1 + 14
    lines = G.split_moves(seq)
    for i, ln in enumerate(lines):
        f.text(ax + 62, y0 + 40 + 21 * i, ln, 17, True, mono=True)
    ay = y0 + 40 + 21 * (len(lines) - 1) + 22
    f.arrow(ax, ay, ax + 124)
    loc = M.where(after)
    G.cube(f, after, ax + 64, ay + 70, 8, track=[loc[x] for x in own], show=show)
    f.text(ax + 64, ay + 122, "after", 12, cls="muted")
    bx0, by0, bx1, by1 = bbox(f.p)
    bx0, by0, bx1, by1 = bx0 - 8, by0 - 8, bx1 + 8, by1 + 8
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{bx0:.0f} {by0:.0f} {bx1 - bx0:.0f} {by1 - by0:.0f}" '
           f'role="img" aria-label="{f.label}">{G.STYLE}' + "\n".join(f.p) + "</svg>\n")
    open(os.path.join(OUT, "img", name), "w").write(svg)
    print(f"{name}: tiles up {S.ups(before)} -> {S.ups(after)}, red spots {len(blk)}")


def page():
    os.makedirs(os.path.join(OUT, "img"), exist_ok=True)
    for a in ("style.css", "alg-ids.js"):
        shutil.copy(os.path.join(ROOT, "guides", "assets", a), os.path.join(OUT, a))
    p1 = '<a href="#p1">Picture 1</a>'
    rows = []
    for num, kind, ids, how, look in PICTURES:
        figs, moves = [], []
        for cid in ids:
            side = {"L": "Place left of centre", "R": "Place right of centre"}.get(cid[-1], "")
            name = f"p{num}-{cid}.svg"
            if not (num == "2" and cid.endswith("-R")):        # one drawing; the other side is its mirror
                draw(cid, how, name)
                figs.append(f'<figure style="margin:0"><img src="img/{name}" alt="Picture {num}, {side or cid}" '
                            f'style="max-width:100%"><figcaption><strong>Picture {num}</strong>'
                            f'{" · " + side if side else ""}</figcaption></figure>')
            moves.append(f'<li>{side + ": " if side else ""}<code data-alg="{cid}:{DB[cid]["secret"]}">'
                         f'{html.escape(DB[cid]["moves"])}</code></li>')
        badge = "background:#2e7d32" if kind == PUTS else "background:#8a5a00"
        after = (f'<p><strong>No tile went up: this only cleared the way. Look again from {p1}.</strong></p>'
                 if kind == CLEARS else "")
        rows.append(f"""<section id="p{num}">
<h2 style="font-size:2em;margin:1.2em 0 .2em;border-top:3px solid currentColor;padding-top:.4em">Picture {num}</h2>
<p><span style="{badge};color:#fff;padding:2px 8px;border-radius:4px;font-weight:600">{kind}</span></p>
<p><strong>{html.escape(look)}</strong></p>
{"".join(figs)}
<ul>{"".join(moves)}</ul>
{after}
</section>""")
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bandaged 5x5 step 2 preview</title>
<meta name="claude:search" content="Draft of step 2 of a bandaged 5x5 cube guide, written as one ordered list of pictures. The reader goes down the list, does the first picture that matches the cube, then starts again from the top. Cube drawings with move sequences and red outlines.">
<link rel="stylesheet" href="style.css">
</head><body><main>
<p class="crumb">Preview, not on the site</p>
<h1>Step 2: one list, top to bottom (draft)</h1>
<p><strong>Goal:</strong> all 8 edge tiles up, yellow layer kept.</p>
<p><strong>The loop:</strong></p>
<ol>
<li>Hold yellow on top.</li>
<li>Look at {p1}. Turn the whole cube (<code>y</code>) and the bottom (<code>Dw</code>) to see if your cube can look like it.</li>
<li>No match, or a tile in a red outline? Look at the next picture.</li>
<li>A match with the red outlines clear: do its moves.</li>
<li>Then look at the pictures again, from {p1}. Do a picture's moves only when your cube matches it.</li>
<li>Done when all 8 tiles are up.</li>
</ol>
<p>Two kinds of pictures: <strong>{PUTS}</strong> (one more tile up), and <strong>{CLEARS}</strong> (it moves a
tile so that a picture above can work).</p>
<p>Red outline: a tile lying there blocks the moves. Left, back and bottom float next to the cube, seen through it.
Each picture shows one side; the other side is its mirror, with its own moves under it.</p>
<p class="small">{html.escape(RESULT)}</p>
{"".join(rows)}
<p>Nothing in the list fits (no match, or a tile in a red outline everywhere)? Send a photo: the list has a gap.</p>
</main><script src="alg-ids.js"></script></body></html>
"""
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(doc)
    print("wrote", OUT, "list:", " ".join(ORDER))


if __name__ == "__main__":
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    page()
