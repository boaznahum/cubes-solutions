"""Write step 2 of guides/bandaged-5x5/index.html as one ordered list of pictures (Boaz, 2026-12-21),
from model.STEP2_LIST (the pictures, kinds, moves) and algs.json (the ids). Replaces the page from
"The loop" (or the old "The plan") up to Step 3, and step 2's contents entries.
    python3 tools/bandaged-5x5/step2_list_page.py [picture version, e.g. 1221a] ["<check line>"]
Design tool of the step 2 session (2026-12-21)."""
import html
import json
import os
import re
import sys

G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")
sys.path.insert(0, G)
os.chdir(G)
V = sys.argv[1] if len(sys.argv) > 1 else "1221a"
CHECKED = sys.argv[2] if len(sys.argv) > 2 else ""
sys.argv = sys.argv[:1]
import model as M  # noqa: E402

DB = {c["id"]: c for c in json.load(open("algs.json"))["cases"]}
LOOK = {
    "1": "An empty place in front. Its tile lies flat on white, one end at the front edge, right under the place.",
    "2": "A tile lies flat on yellow, in the column of a full front place, its end at the back edge; the place "
         "behind that front place is empty. The tile on yellow goes up; the front tile drops flat on white, where "
         "the pictures above reach it.",
    "3": "An empty place in front, and the place behind it empty too. A tile stands in the front's bottom two rows, "
         "on the other side of centre.",
    "4": "An empty place in front. A tile stands in the front's bottom two rows, on the other side of centre.",
    "5": "An empty place in front, and the place behind it empty too. A tile lies flat on white, its end at the "
         "front edge, right under the place.",
    "6": "A tile lies across row 4 of the front, at the left or right edge; the place on the side face next to it "
         "is empty. It goes up there.",
    "7a": "An empty place in front. A tile lies across row 4 of the side face, at the back. It comes up into the "
          "place.",
    "7b": "An empty place in front. A tile stands right under it, in the front's bottom two rows. It moves aside, "
          "out of the way of the turns above.",
    "8": "Like Picture 6, but Picture 6 is blocked. The tile goes up on the side face; the front place's tile comes "
         "down.",
    "9": "An empty place in front, left of centre. A tile stands in the front's bottom two rows, right of centre. "
         "Another lies flat on white, parallel to the front, one end at the left edge, in the bottom's row next to "
         "the front edge.",
    "10": "Like Picture 3, but the place behind the empty one is full (and Picture 4 is blocked); no tile stands right "
          "under the empty place (that is Picture 7b). The same moves: "
          "the standing tile goes up; the tile behind comes down, where the pictures above reach it.",
    "11": "Like Picture 5, but the place behind the empty one is full (and Picture 1 is blocked). The same moves: "
          "the flat tile goes up; the tile behind comes down, where the pictures above reach it.",
    "12": "Two tiles lie flat on yellow in one column, one at each end; the front place of that column and the place "
          "behind it are empty. The one at the back edge goes up into the back place.",
}
KIND = {"up": '<span class="s2-kind up">Puts a tile up</span>',
        "clear": '<span class="s2-kind clear">Clears the way: as many tiles up as before</span>'}
P1 = '<a href="#step2-p1">Picture 1</a>'
BACK = '  <p class="back"><a href="#contents">↑ Contents</a></p>\n'


def side(cid):
    return {"L": "Place left of centre", "R": "Place right of centre"}.get(cid[-1], "")


def code(cid, moves):
    return f'<code data-alg="{cid}:{DB[cid]["secret"]}">{html.escape(moves)}</code>'


def section():
    out = ['''  <p><strong>The loop.</strong> Step 2 is one list of pictures, top to bottom:</p>
  <ol>
    <li>Hold yellow on top.</li>
    <li>Look at ''' + P1 + '''. Turn the whole cube (<code>y</code>: like <code>U</code>, round the yellow–white axis, so the right face comes to the front) and the bottom (<code>Dw</code>) to see if your cube can look like it.</li>
    <li>No match, or a tile in a red outline? Look at the next picture.</li>
    <li>A match with the red outlines clear: do its moves.</li>
    <li>Then look at the pictures again, from ''' + P1 + '''. Do a picture's moves only when your cube matches it.</li>
    <li>Done when all 8 tiles are up.</li>
  </ol>
''' + BACK + '''  <p>Two kinds of pictures: ''' + KIND["up"] + ''' one more tile up, and ''' + KIND["clear"] + ''' it moves a tile so that a picture above can work.</p>
  <p><strong>Cyan outline:</strong> an empty place, where a tile goes. <strong>Red outline:</strong> a tile lying there blocks the moves. The left, back and bottom faces float next to the cube, seen through it. Each picture shows one side; the other side is its mirror, with its own moves under it.</p>
  <p><strong>A tile standing in a place is always the right way round. If its colour is wrong for that face, leave it: step 3 sorts the colours.</strong></p>
  <p>''' + CHECKED + ''' <strong>Not confirmed on the real puzzle.</strong> Nothing in the list fits? Send a photo: the list has a gap.</p>
''' + BACK]
    for num, kd, title, algs in M.STEP2_LIST:
        # h4, not h3: the pictures stay out of the contents box (Boaz 2026-12-21: "each move in step two is now in the toc")
        out.append(f'\n  <h4 id="step2-p{num}">Picture {num}: {html.escape(title[0].lower() + title[1:])}</h4>\n')
        out.append(f'  <p>{KIND[kd]}</p>\n  <p>{html.escape(LOOK[num])}</p>\n')
        figs = []
        one = M.STEP2_LIST_ONE_DRAWING.get(num)
        for cid, moves, _ in algs:
            if one and cid != one:                  # one drawing; the other side is its mirror
                continue
            others = "" if not one else "".join(
                f'. Mirror, {side(c)[0].lower() + side(c)[1:]}: {code(c, mv)}' for c, mv, _ in algs if c != one)
            alt = (f"Picture {num}, {side(cid).lower() or 'as described'}: the cube seen from the front and right, "
                   f"the front the left half; the left, back and bottom faces float next to it. The tiles the moves "
                   f"take somewhere have an orange outline; red outlines show where another tile would block; cyan outlines show the empty places. "
                   f"{moves}. After: the cube, small.")
            figs.append(f'    <figure><img src="img/s2l-{num}-{cid}.svg?v={V}" alt="{html.escape(alt)}">'
                        f'<figcaption><strong>Picture {num}</strong>. {side(cid) + ": " if side(cid) else ""}'
                        f'{code(cid, moves)}{others}</figcaption></figure>\n')
        out.append('  <div class="grid2">\n' + "".join(figs) + '  </div>\n' if len(figs) > 1
                   else figs[0].replace("    <figure>", '  <figure style="max-width:480px">'))
        if kd == "clear":
            out.append(f'  <p><strong>No more tiles are up: this only cleared the way. Look again from {P1}.</strong></p>\n')
        out.append(BACK)
    return "".join(out)


page = open("index.html", encoding="utf-8").read()
start = page.index('  <p><strong>The plan.</strong>') if '<p><strong>The plan.</strong>' in page \
    else page.index('  <p><strong>The loop.</strong>')
end = page.index('  <h2 id="step3">')
page = page[:start] + section() + "\n" + page[end:]
# Step 2 is one line in the contents (no picture entries); drop a nested list if an old page has one
page = re.sub(r'(<li><a href="#step2">Step 2: the long tiles up</a>)\n\s*<ol>.*?</ol>(</li>)',
              lambda m: m.group(1) + m.group(2), page, count=1, flags=re.S)
page = page.replace("  <p>Step 2 with two or more tiles down has one case so far.</p>\n", "")
open("index.html", "w", encoding="utf-8").write(page)
print("step 2 written:", len(M.STEP2_LIST), "pictures")
