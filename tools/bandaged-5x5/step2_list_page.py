"""Write step 2 of guides/bandaged-5x5/index.html (Boaz, 2026-12-23: "publish to main"): the recipe of four loops and the 11
cases in three colours, as agreed on the preview page. Words from step2_human_page.py (PICS, KINDS, PARTNER), cases and moves from
model.STEP2_LIST, ids from algs.json, what each picture marks (data-..., read by step2_robot.py and step2_every_way.py) from
the alg's own check. Replaces the page from the line after step 2's goal picture up to Step 3, and step 2's contents entries.
    python3 tools/bandaged-5x5/step2_list_page.py 1223a        # the pictures' version (?v=)
Order after a change: step2_to_guide.py (tables), algs.py, step2_guide_figs.py, this, algs.py again, cheat_sheet_page.py.
The page says nothing about how the cases were checked or tried (Boaz, 2026-12-22: "not interesting"). Run from anywhere."""
import html
import json
import os
import re
import sys

V = sys.argv[1]
sys.argv = [sys.argv[0], "/nowhere"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_human_page as P  # noqa: E402  (chdirs to the guide folder)
M = P.M

DB = {c["id"]: c for c in json.load(open("algs.json", encoding="utf-8"))["cases"]}
UP = '<a href="#contents">↑ Contents</a>'
BACK = f'  <p class="back">{UP}</p>\n'
AGAIN = f'  <p class="back"><a href="#step2-recipe">Moves done? Start again with green ↑</a> · {UP}</p>\n'
W = {c: f'<strong class="s2-w s2-{c}">{c}</strong>' for c in P.KINDS}
RANK = lambda r: f'<span class="s2-rank">{r}</span>'  # noqa: E731


def marks(cid):
    chk = DB[cid]["conditions"]["check"]
    cells = lambda w: " ".join(w.split()[-2:])  # noqa: E731
    slot = lambda w: P.R.grid(P.SLOT[tuple(w.split()[1:])])  # noqa: E731
    out = {"tile": cells(next(w for w in chk if w.startswith("tile"))), "red": ", ".join(cells(w) for w in chk if w.startswith("not"))}
    for w in chk:
        if w.startswith(("empty", "full")):
            # flat on yellow: the free slot at the back is where the tile goes (cyan)
            out["occupied" if w[0] == "f" else "alsofree" if w.split()[1] == "B" and out["tile"][0] != "U" else "free"] = slot(w)
    return " ".join(f'data-{k}="{v}"' for k, v in out.items())


def case(num, colour, title, algs):
    _, _, was, col, see, rank = P.PICS[num]
    assert (was, col) == (title, colour), num
    more = P.partner(num, "step2-p")
    figs = []
    for (cid, mv, _), cap in zip(algs, ("Moves", "Mirror")):
        red = " Red outlines: another long tile there blocks the moves." if "not" in str(DB[cid]["conditions"]["check"]) else ""
        cy = " Cyan outline: the free slot." if any(w.startswith("empty") for w in DB[cid]["conditions"]["check"]) else ""
        cy += " Purple outline: the tile that comes down." if num == "10" else " Purple outline: the slot that must be free too." if "alsofree" in marks(cid) else ""
        alt = f"Case {num}{', mirror' if cap == 'Mirror' else ''}: {title[0].lower() + title[1:]}. The cube from the front and right; hidden faces float next to it. Orange outline: the tile.{cy}{red} {mv}. After: the cube, small."
        figs.append(f'    <figure><img src="img/s2l-{num}-{cid}.svg?v={V}" {marks(cid)} data-moves="{html.escape(mv)}" alt="{html.escape(alt)}">'
                    f'<figcaption>{cap}: <code data-alg="{cid}:{DB[cid]["secret"]}">{html.escape(mv)}</code></figcaption></figure>\n')
    # h4: the cases stay out of the contents box (Boaz, 2026-12-21)
    return (f'\n  <section class="s2-case s2-{colour}">\n  <h4 id="step2-p{num}" data-colour="{colour}"><span class="s2-n">{num}</span> {html.escape(title)} {RANK(rank)}</h4>\n'
            f'  <p>{see}{more}</p>\n  <div class="grid2">\n{"".join(figs)}  </div>\n  </section>\n{AGAIN}')


def group(colour):
    return (f'\n  <h3 id="step2-{colour}"><span class="s2-dot s2-{colour}"></span>{colour.capitalize()} cases</h3>\n  <p>{P.KINDS[colour]}</p>\n'
            + "".join(case(*row) for row in M.STEP2_LIST if row[1] == colour))


def links(colour):
    return " ".join(f'<a class="s2-n s2-{colour}" href="#step2-p{n}">{n}</a>' for n, c, _, _ in M.STEP2_LIST if c == colour)


def section():
    return f'''{BACK}
  <h3 id="step2-recipe">The recipe</h3>
  <p>Keep yellow on top. The recipe is the same for every case: four loops, one inside the other.</p>
  <div class="s2-loop"><p><strong>1. Colour:</strong> {W["green"]}, then {W["blue"]}, then {W["grey"]}. Look only at the cases of this colour.</p>
  <div class="s2-loop"><p><strong>2. Side:</strong> hold one side in front. Four sides: <code>y</code> turns the whole cube to the next one (like <code>U</code>, round the yellow–white axis: the right face comes to the front).</p>
  <div class="s2-loop"><p><strong>3. <code>Dw</code>:</strong> keep that side in front and turn the bottom two layers. Four positions.</p>
  <div class="s2-loop"><p><strong>4. Source:</strong> every long tile that is not in place yet, at the top or at the bottom, and shows in front. Go through its cases from the top, and take the first that fits. For each case, check:</p>
  <ul>
    <li>Is the <strong class="s2-cy">cyan</strong> slot free?</li>
    <li>Is the <strong class="s2-pu">purple</strong> slot free? (In case 10 a tile stands there.)</li>
    <li>Is every <strong class="s2-rd">red</strong> outline empty? Only a tile that lies exactly in it counts, not one that covers just one end.</li>
  </ul>
  <p class="s2-yes"><strong>All yes: it fits.</strong> Do the moves. Start again with {W["green"]}.</p>
  </div></div></div></div>
  <p><strong>Nothing fits?</strong> Take the next source in front, then the next <code>Dw</code> position, then the next side. Only then the next colour.</p>
  <p>Done when all 8 tiles are up.</p>
{BACK}
  <h3 id="step2-colours">The colours</h3>
  <ul class="s2-kinds">
''' + "".join(f'    <li><strong class="s2-w s2-{c}">{c.capitalize()}</strong> {P.KINDS[c]}<br>{links(c)}</li>\n' for c in P.KINDS) + f'''  </ul>
  <p><strong>How often?</strong> Each case has a rank. {RANK("common")} comes up on about 1 cube in 4 or more, {RANK("sometimes")} on about 1 in 5, {RANK("very rare")} on fewer than 1 in 200. {RANK("backup")} fits often, but nearly always another case fits too. Learn the common ones first.</p>
{BACK}
  <h3 id="step2-read">How to read a picture</h3>
  <ul>
    <li><strong>Long tile:</strong> one of the 8 tiles from the goal picture. The corner tiles and the tiles in the centre columns don't count.</li>
    <li><strong>Slot:</strong> the place for one long tile, in the top two rows, next to the centre. It is <strong>free</strong> when no long tile stands in it (a tile lying flat on yellow may have its end above it).</li>
    <li><strong class="s2-or">Orange:</strong> the source, the tile that the moves take. In front it can stand, lie across, lie flat on white (its end shows in the bottom row) or lie flat on yellow (its end is at the front edge).</li>
    <li><strong class="s2-cy">Cyan:</strong> the free slot. The tile goes there. (Cases 9, 10 and 11 have no cyan.)</li>
    <li><strong class="s2-pu">Purple:</strong> a tile standing in this slot comes down. After the moves, purple shows where it lies. So in the green cases the slot must be free. In case 10 a tile stands there. No purple: every tile that is up stays up.</li>
    <li><strong>Opposite:</strong> the slot straight across the cube, on the opposite face. <strong>Both are free</strong> means: the cyan slot and its opposite.</li>
    <li><strong class="s2-rd">Red:</strong> a long tile that lies exactly there blocks the moves.</li>
    <li>The left, back and bottom faces float next to the cube, as if you look through it. Grey stickers can be anything.</li>
  </ul>
{BACK}''' + "".join(group(c) for c in P.KINDS)


if __name__ == "__main__":
    page = open("index.html", encoding="utf-8").read()
    # after the goal picture of step 2 (its caption ends the figure)
    a = page.index("</figure>\n", page.index('src="img/goal2.svg')) + len("</figure>\n")
    b = page.index('  <h2 id="step3">')
    page = page[:a] + section() + "\n" + page[b:]
    toc = '<li><a href="#step2">Step 2: the long tiles up</a>'
    entry = toc + "\n      <ol>\n" + "".join(f'        <li><a href="#step2-{i}">{t}</a></li>\n' for i, t in (
        ("recipe", "The recipe"), ("colours", "The colours"), ("read", "How to read a picture"),
        ("green", "Green cases"), ("blue", "Blue cases"), ("grey", "Grey cases"))) + "      </ol></li>\n"
    page, n = re.subn(re.escape(toc) + r"(</li>\n|\n\s*<ol>.*?</ol></li>\n)", lambda _: entry, page, count=1, flags=re.S)
    assert n == 1
    open("index.html", "w", encoding="utf-8").write(page)
    print("step 2 written:", len(M.STEP2_LIST), "cases")
