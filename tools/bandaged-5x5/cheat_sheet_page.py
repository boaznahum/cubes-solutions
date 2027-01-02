"""Fill the bandaged 5x5 cheat sheet's pictures from the guide (Boaz, 2026-12-22: rebuild the sheet with the
current guide, steps 1-6, as many pages as needed for the first version).

guides/bandaged-5x5/cheat-sheet.html has marked blocks, e.g.

    <!-- guide:step2 -->   ...   <!-- /guide -->

Each block is rewritten with the guide's own figures (picture + caption with the moves) for that part, so the
sheet shows exactly the pictures and sequences the guide has, and never drifts from it:

    step2        step 2's cases, by colour: per case its number, title and rank, then its figure and the mirror
    figs:A:B     every figure in the guide between the headings with ids A and B, goal pictures left out
    fig:NAME     the guide's figure with the picture img/NAME

    python3 tools/bandaged-5x5/cheat_sheet_page.py         # then: node tools/cheat-sheet-fit.js, guide-check.py
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "..", "guides", "bandaged-5x5")
sys.path.insert(0, GUIDE)
import model as M  # noqa: E402

page = open(os.path.join(GUIDE, "index.html")).read()
SHEET = os.path.join(GUIDE, "cheat-sheet.html")
sheet = open(SHEET).read()
# at every picture whose moves use one of these (Boaz, 2026-12-26: remind in the cheat sheets where they are used)
MIDDLE = {"M": "<code>M</code> = middle column, like <code>L</code>", "E": "<code>E</code> = middle row, like <code>D</code>",
          "S": "<code>S</code> = middle layer behind <code>f</code>, like <code>F</code>"}


def between(a, b):
    i = page.index(f'id="{a}"')
    return page[i:page.index(f'id="{b}"', i)]


def figures(html):
    out = []
    for f in re.findall(r"<figure[^>]*>.*?</figure>", html, re.S):
        if re.search(r'src="img/goal', f):
            continue
        f = re.sub(r' <span class="inapp">.*?</span>', "", f)     # the links into the app: nothing for paper
        f = re.sub(r' data-[a-z]+="[^"]*"', "", f)     # the guide's copyable ids and the robot's data: clutter on a sheet
        moves = " ".join(re.findall(r"<code>([^<]*)</code>", f)).split()
        for letter, says in MIDDLE.items():
            if any(mv.rstrip("'2") == letter for mv in moves):
                f = f.replace("</figcaption>", f"<br><strong>{says}</strong></figcaption>")
        out.append(re.sub(r"<figure[^>]*>", "<figure>", f, count=1))
    return out


def step2():
    out = []
    nums = [n for n, _, _, _ in M.STEP2_LIST]
    for k, (num, colour, title, _) in enumerate(M.STEP2_LIST):
        nxt = f"step2-p{nums[k + 1]}" if k + 1 < len(nums) else "step3"
        part = between(f"step2-p{num}", nxt)
        rank = re.search(r'class="s2-rank">([^<]+)<', part).group(1)
        out.append(f'<div class="pic"><p class="pic-h"><b>{num}</b> {title} <span>({colour}, {rank})</span></p>'
                   f'<div class="pair">{"".join(figures(part))}</div></div>')
    return "\n".join(out)


def fill(m):
    what = m.group(1)
    if what == "step2":
        body = step2()
    elif what.startswith("fig:"):
        body = next(f for f in figures(page) if f'img/{what[4:]}' in f)
    else:
        _, a, b = what.split(":")
        body = "\n".join(figures(between(a, b)))
    return f"<!-- guide:{what} -->\n{body}\n<!-- /guide -->"


new, n = re.subn(r"<!-- guide:(\S+) -->.*?<!-- /guide -->", fill, sheet, flags=re.S)
open(SHEET, "w").write(new)
print(f"cheat sheet: {n} blocks filled from the guide")
