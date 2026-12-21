"""Preview page of step 2 as one ordered list (Boaz, 2026-12-21), from a list of alg ids.
Writes <out>/index.html + style.css + the pictures, ready to look at or publish as a preview.
    python3 tools/bandaged-5x5/step2_list_preview.py <out folder> "id id ..." "<result line>"
Design tool of the step 2 session (2026-12-21)."""
import html
import json
import os
import re
import shutil
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
G = os.path.join(ROOT, "guides", "bandaged-5x5")
OUT, IDS, RESULT = sys.argv[1], sys.argv[2].split(), sys.argv[3] if len(sys.argv) > 3 else ""

DB = {c["id"]: c for c in json.load(open(os.path.join(G, "algs.json")))["cases"]}
PAGE = open(os.path.join(G, "index.html"), encoding="utf-8").read()

# what the reader looks for, per picture family (short; the picture shows the rest)
LOOK = {
    "s2-flat": "An empty place in front. Its tile lies flat on white, one end at the front edge under the place.",
    "s2-yellow": "A tile lies flat on yellow, in the column of a full front place; the place behind it is empty.",
    "s2-p1-standing": "An empty place in front, and the place behind it empty too. A tile stands in the front's bottom two rows, on the other side of centre.",
    "s2-standing": "An empty place in front. Its tile stands in the front's bottom two rows, on the other side of centre.",
    "s2-p1-flat": "An empty place in front, and the place behind it empty too. A tile lies flat on white, its end at the front edge under the place.",
    "s2-unblock-lying": "A tile lies across row 4 of the front at an edge; the place on the side face next to it is empty.",
    "s2-unblock-stand": "An empty place in front. A tile lies across row 4 of the side face at the back, or stands right under the place.",
    "s2-unblock-wide": "A tile lies across row 4 of the front at an edge; the place on the side face next to it is empty, and the picture above is blocked.",
    "s2-lying": "An empty place in front. Its tile lies across row 4 of the front.",
    "s2-unblock-flip": "A tile lies across row 4 of the front at an edge.",
    "s2-unblock-turn": "Two places empty (see picture).",
    "s2-unblock-flat": "An empty place in front; a tile flat on white under it.",
    "s2-p1-lying": "An empty place in front, the place behind it empty; a tile lies across row 4 of the side face at the back.",
    "s2-p1-flat-yellow": "An empty place in front, the place behind it empty; a tile flat on yellow in its column.",
    "s2-two": "An empty place in front, left of centre. A tile stands in the front's bottom two rows, right of centre. Another lies flat on white, parallel to the front, one end at the left edge, in the bottom's row next to the front edge.",
}


def fam(cid):
    return re.sub(r"-[LR]$", "", cid)


FIGS = os.environ.get("LISTFIGS")      # step2_list_figs.py output: pictures with red outlines on all faces


def pics(cid):
    """The page's picture(s) just before the alg's stamp (or, with LISTFIGS, the list picture)."""
    if FIGS:
        n = f"list-{cid}.svg"
        return [f"img/{n}"] if os.path.exists(os.path.join(FIGS, n)) else []
    a = PAGE.index(f'data-alg="{cid}:')
    return re.findall(r'src="(img/[^"?]+)', PAGE[max(0, a - 1500):a])[-1:]


groups = []
for cid in IDS:
    f = fam(cid)
    if groups and groups[-1][0] == f:
        groups[-1][1].append(cid)
    else:
        groups.append((f, [cid]))

os.makedirs(os.path.join(OUT, "img"), exist_ok=True)
for a in ("style.css", "alg-ids.js"):
    shutil.copy(os.path.join(ROOT, "guides", "assets", a), os.path.join(OUT, a))
rows = []
for n, (f, cids) in enumerate(groups, 1):
    imgs = []
    for c in cids:
        for p in pics(c):
            if p not in imgs:
                imgs.append(p)
                shutil.copy(os.path.join(FIGS, p[4:]) if FIGS else os.path.join(G, p), os.path.join(OUT, p))
    side = lambda c: {"L": "Place left of centre", "R": "Place right of centre"}.get(c[-1], "")
    moves = "".join(f'<li>{html.escape(side(c))}{": " if side(c) else ""}<code data-alg="{c}:{DB[c]['secret']}">{html.escape(DB[c]["moves"])}</code></li>'
                    for c in cids)
    figs = "".join(f'<figure style="margin:0"><img src="{p}" alt="picture {n}" style="max-width:100%"><figcaption><strong>Picture {n}</strong></figcaption></figure>' for p in imgs)
    rows.append(f"""<section class="item" id="p{n}">
<h2 style="font-size:2em;margin:1.2em 0 .2em;border-top:3px solid currentColor;padding-top:.4em">Picture {n}</h2>
<p><strong>{html.escape(LOOK.get(f, f))}</strong></p>
<div class="grid2">{figs}</div>
<ul>{moves}</ul>
<p class="small">Your cube matches and the red outlines are clear: do the moves, then <strong>look again from Picture 1</strong>. {f"No match, or a tile in a red outline: look at Picture {n + 1}." if n < len(groups) else "No match, or a tile in a red outline: nothing in the list fits. Send a photo (the list has a gap)."}</p>
</section>""")

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bandaged 5x5 step 2 preview</title>
<meta name="claude:search" content="Draft of step 2 of a bandaged 5x5 cube guide, written as one ordered list of pictures. The reader goes down the list, does the first picture that matches the cube, then starts again from the top. Cube drawings with move sequences.">
<link rel="stylesheet" href="style.css">
</head><body><main>
<p class="crumb">Preview, not on the site</p>
<h1>Step 2: one list, top to bottom (draft)</h1>
<p><strong>Goal:</strong> all 8 edge tiles up, yellow layer kept.</p>
<p><strong>How:</strong></p>
<ol>
<li>Hold yellow on top.</li>
<li>Look at Picture 1. Turn the whole cube (<code>y</code>) and the bottom (<code>Dw</code>) to see if your cube can look like it.</li>
<li>No match, or a tile in a red outline? Look at the next picture.</li>
<li>A match with the red outlines clear: do its moves.</li>
<li>Then <strong>look at the pictures again, from Picture 1</strong>. Do a picture's moves only when your cube matches it.</li>
<li>Done when all 8 tiles are up.</li>
</ol>
<p class="small">Each picture shows the place left of centre or right of centre; the other side is its mirror, with its own moves under it.
{html.escape(RESULT)}</p>
{"".join(rows)}
</main><script src="alg-ids.js"></script></body></html>
"""
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)
print("wrote", OUT, len(groups), "pictures")
