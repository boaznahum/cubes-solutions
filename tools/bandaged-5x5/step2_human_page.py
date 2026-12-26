"""Step 2 as a page a person can follow (Boaz, 2026-12-22): the preview page. In the guide since 2026-12-23
(step2_to_guide.py, step2_guide_figs.py, step2_list_page.py), which takes its words, colours and ranks from here. One recipe, the same for every
case, as four loops (his design): colour (green, blue, grey), side in front, Dw (four positions), source in front. No case
numbers in the recipe; the colour of a case says what its moves do: green, a tile goes up and nothing comes down; blue, the
tile only turns; grey, the last ones to try. Everything that decides is drawn: the free slot (cyan), the tile
(orange), the slot that must be free (thin dashed line) or occupied (thin full line), and every place where another long tile
blocks the moves (red, step2_reds.py). Whatever case of the colour the reader takes, it finishes:
    step2_one_loop.py CACHE safe|ends "S-/W-/L/L2+/W2+/S2+/Y+ U S2-/Y-/L2-"
and the finished page is played by step2_robot.py, which reads only the page.
    python3 tools/bandaged-5x5/step2_human_page.py OUTDIR            # OUTDIR/img/h1R.svg ... and OUTDIR/page.html
    python3 tools/bandaged-5x5/step2_human_page.py OUTDIR 1R 1L      # only these pictures, no page
    python3 tools/bandaged-5x5/step2_human_page.py OUTDIR page DIR   # only the page, with the guide's pictures DIR/s2l-1-....svg
                                                                     # (e.g. realistic ones: real3d_guide.py --out)
The order on the page is the order to try, so the reader has none to remember (Boaz, 2026-12-24: "rearrange the cases !!!! I dint want
reader to remember order"): for each way a tile lies, the easiest case first. Numbered by colour, then by how the tile lies (Boaz, 2026-12-22: renumbering is fine, he makes the video again), each with a rank, so
that the video can skip the very rare ones. Case 9 closes the watcher's circle w500:227, case 5 its circle w5000:1758.
Case 11 (Boaz's yes, 2026-12-23) replaced "lying across, the back tile comes down": with it no real position is without a case. It only turns the tile, but must stay
grey, tried last: as a blue case it can go in a circle. Since 2026-12-23 the guide draws cases 8 and 10 another way (figures.list_fig: cyan on
the opposite slot, where the tile goes; purple on the tile that comes down); the pictures drawn here are the older ones. Run from anywhere."""
import base64
import html
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT, REST = os.path.abspath(sys.argv[1]), sys.argv[2:]
REST[1:] = map(os.path.abspath, REST[1:]) if REST[:1] == ["page"] else REST[1:]
sys.argv = [sys.argv[0], "none"]
sys.path.insert(0, HERE)
import step2_reds as R  # noqa: E402  (chdirs to the guide folder)
import figures as G  # noqa: E402
F, M, T = R.F, R.M, R.T
SLOT = {M.tile_place(t[0]): tuple(t) for t in M.EDGE_TILES}      # ("F", "R") -> (edge half position, X-centre position)
S = 17

GREEN, BLUE, GREY = "green", "blue", "grey"
COMMON, SOMETIMES, RARE, BACKUP = "common", "sometimes", "very rare", "backup"
# number: (place, the marked second slot: "+" free, "-" occupied, "" doesn't matter, title, colour, what to see, rank), in page
# order: by colour, then by how the tile lies. Ranks from the watcher's 34,000 cubes of 2026-12-24, on the cases' present order:
# common = used on 24% of the cubes or more, sometimes = 19%, very rare = under 0.5%; backup = used on 13%, and without it only
# 1 cube in 8500 didn't finish (Boaz, 2026-12-23: yes to "backup" and to these texts; 2026-12-26: "1 cube in 4", it was 3)
PICS = {
    "1": ("S2", "+", "Standing, both are free", GREEN,
          "The tile stands in the bottom two rows of the front, on the <strong>other side of the centre</strong> "
          "from the cyan slot.", COMMON),
    "2": ("S", "", "Standing, the opposite is free or occupied", GREEN,
          "The tile stands in the bottom two rows of the front, on the <strong>other side of the centre</strong> "
          "from the cyan slot. A tile in the opposite slot stays up.", COMMON),
    "3": ("W2", "+", "Flat on white, both are free", GREEN,
          "The tile lies flat on white. Its end shows in the bottom row of the front, <strong>right under</strong> "
          "the cyan slot.", COMMON),
    "4": ("W", "", "Flat on white, the opposite is free or occupied", GREEN,
          "The tile lies flat on white. Its end shows in the bottom row of the front, <strong>right under</strong> "
          "the cyan slot. A tile in the opposite slot stays up.", COMMON),
    "5": ("W3", "+", "Flat on white, another back slot is free", GREEN,
          "The tile lies flat on white. Its end shows in the bottom row of the front, <strong>right under</strong> "
          "the cyan slot. The purple slot is <strong>not</strong> the opposite one: it is the other slot on the "
          "back.", BACKUP),
    "6": ("L", "", "Lying across, the opposite is free or occupied", GREEN,
          "The tile lies across the front, in the second row from the bottom, at one edge. The cyan slot is round "
          "the corner of the <strong>other</strong> edge.", COMMON),
    "7": ("L2", "+", "Lying across, the back slot is free", GREEN,
          "The tile lies across the front, in the second row from the bottom, at one edge. The cyan slot is round "
          "the corner of the <strong>other</strong> edge. The purple slot is on the back.", COMMON),
    "8": ("Y", "+", "Flat on yellow, the opposite is free", GREEN,
          "The tile lies flat on yellow, its end at the front. It goes over to the <strong>opposite</strong> slot, "
          "on the back.", COMMON),
    "9": ("T", "", "Standing", BLUE,
          "The tile stands in the bottom two rows of the front.<br><strong>Changes:</strong> the orange tile turns "
          "and lies flat on white. Some other tiles that are not in place yet move too.<br><strong>Stays:</strong> every tile "
          "that is up.<br><strong>Check:</strong> nothing.<br><strong>Next:</strong> start again with green. Most "
          "often the orange tile goes up, now flat on white. If it can't, look at the other tiles.", SOMETIMES),
    "10": ("Y", "-", "Flat on yellow, the opposite is occupied", GREY,
          "The tile lies flat on yellow, its end at the front.<br><strong>Changes:</strong> the orange tile goes "
          "up, to the opposite slot on the back. The purple tile there comes down and lies flat on "
          "white.<br><strong>Stays:</strong> every other tile that is up.<br><strong>Check:</strong> every red "
          "outline is empty.<br><strong>Next:</strong> the purple tile goes up with <a href='#step2-p4'>case 4</a>. "
          "Look for it, flat on white: turn <code>Dw</code>, then try the next side.", RARE),
    "11": ("A", "", "Lying across", GREY,
          "The tile lies across the front, in the second row from the bottom, at one "
          "edge.<br><strong>Changes:</strong> the orange tile turns and lies flat on white. Some other tiles that "
          "are not in place yet move too.<br><strong>Stays:</strong> every tile that is up.<br><strong>Check:</strong> "
          "nothing.<br><strong>Next:</strong> the orange tile goes up with <a href='#step2-p3'>case 3</a>, "
          "<a href='#step2-p4'>4</a> or <a href='#step2-p5'>5</a>. Look for it, flat on white: "
          "turn <code>Dw</code>, then try the next side.", RARE),
}
KINDS = {GREEN: "A tile goes up, nothing comes down.", BLUE: "The tile only turns. Nothing goes up or down.",
         GREY: "The last ones to try. One tile goes up and another comes down, or the tile only turns."}
# no case sends the reader to another one (Boaz, 2026-12-23: "don't refer to other images, it make iteration more complicated");
# only "Next" in 10 and 11 names the green case that always comes after (step2_what_unlocks.py; Boaz, 2026-12-23: "this is different, you shorten the recipe");
# and a case whose purple slot must be free names the case that takes the same tile to the same slot when that slot is occupied
# (Boaz, 2026-12-23: "where something need to be free and there is case that can do the same even if opposite is occupied add its
# reference"). Not in 8: with the opposite slot occupied only case 10 is left, and there a tile comes down.
PARTNER = {"1": "{2}", "3": "{4}", "5": "{3} or {4}", "7": "{6}"}


def partner(num, anchor):
    """The line that names the other case, or nothing; anchor: the id of a case without its number."""
    if num not in PARTNER:
        return ""
    use = re.sub(r"\{(\d+)\}", rf'<a href="#{anchor}\1">case \1</a>', PARTNER[num])
    return f"<br><strong>The purple slot is occupied?</strong> Try {use}: the same tile goes to the same slot."


def second(num, k):
    """The slot marked with a thin line: the opposite (back face), or for L2 and W3 the back slot whose tile would come down."""
    return ("B", "LR"[k != (PICS[num][0] == "W3")])


def look(st):
    return {frozenset((M.where(st)[p], M.where(st)[q])) for p, q in M.EDGE_TILES}


def reds(num, k):
    """Red outlines that can really be filled: not over the tile itself, nor over the corner tiles of step 1 (row 2, corners)."""
    see = F.PLACES[PICS[num][0]][k][0]
    own = {M.grid_sticker(c[0], int(c[1]), int(c[2]))[0] for s in see if s.startswith("tile") for c in s.split()[1:]}
    return [s for s in R.RED[PICS[num][0], k] if not own & set(s) and not (s[0][1] == 1 and abs(s[0][0]) == abs(s[0][2]) == 2)]


def fits(st, num, k):
    place, sign = PICS[num][:2]
    see, mv = F.PLACES[place][k]
    lie = look(st)
    behind = frozenset(SLOT[second(num, k)]) in lie
    ok = T.holds(st, see) and (not sign or behind == (sign == "-")) and not any(frozenset(s) in lie for s in reds(num, k))
    assert not ok or M.legal(mv, st, M.BARS), (num, k)
    return ok


def state(num, k, path=False):
    """A cube for the picture, blue in front: as few other loose tiles in sight as possible, then as many up as possible.
    path: the moves that make it from the solved cube, instead of the cube."""
    seqs = [q for v in F.PLACES.values() for _, m in v for q in (T.inv(m), m)]
    steps = [" ".join(x for x in (d, y, q, b) if x) for y, b in F.HOLDS for d in ("", "Dw", "Dw2", "Dw'") for q in seqs]
    own = {M.grid_sticker(c[0], int(c[1]), int(c[2]))[0] for s in F.PLACES[PICS[num][0]][k][0] if s.startswith("tile")
           for c in s.split()[1:]}
    level, seen, how = [M.SOLVED], set(), {M.SOLVED: ""}
    for _ in range(3):
        nxt, good = [], []
        for st in level:
            if len(good) >= 8:                      # enough to choose from
                break
            for q in steps:
                if not M.legal(q, st, M.BARS):
                    continue
                a = M.run(q, st)
                if a in seen or not T.yellow_ok(a):
                    continue
                seen.add(a)
                how[a] = f"{how[st]} {q}".strip()
                nxt.append(a)
                for d in ("", "Dw", "Dw2", "Dw'"):
                    c = M.run(d, a) if d else a
                    if not fits(c, num, k):
                        continue
                    e = M.run(F.PLACES[PICS[num][0]][k][1], c)
                    if T.yellow_ok(e) and len(T.down(c)) - len(T.down(e)) == (PICS[num][3] == GREEN):
                        loose = [t for t in look(c) if t != own and t not in map(frozenset, SLOT.values())]
                        vis = sum(1 for t in loose for p in t if p[0] == 2 or p[1] == 2 or p[2] == 2)
                        good.append((vis, len(loose), c))
                        how.setdefault(c, f"{how[a]} {d}".strip())
        if good:
            return how[min(good)[2]] if path else min(good)[2]
        level = sorted(nxt, key=lambda x: len(T.down(x)))[:60]
    raise SystemExit(f"no cube for Picture {num} {k}")


def fig(num, k):
    place, sign, title, _, _, _ = PICS[num]
    see, mv = F.PLACES[place][k]
    st = state(num, k)
    after = M.run(mv, st)
    cells = [c for s in see if s.startswith("tile") for c in s.split()[1:]]
    who = lambda at, s: [t for t in M.EDGE_TILES if {M.where(s)[x] for x in t} == set(at)]  # noqa: E731
    tile = who([M.grid_sticker(c[0], int(c[1]), int(c[2]))[0] for c in cells], st)[0]
    dest = SLOT[tuple(see[0].split()[1:])] if see[0].startswith("empty") else None
    n0, n1 = (sum(1 for v in M.tile_places(x).values() if v) for x in (st, after))
    goal = SLOT[second(num, k)] if place == "Y" else dest
    lands = {M.where(after)[x] for x in tile} == set(goal or ())
    assert lands == bool(dest) and n1 - n0 == (PICS[num][3] == GREEN), (num, k, n0, n1)      # the picture shows what it promises
    red = reds(num, k)
    behind = who(SLOT[second(num, k)], st) if sign else []
    show = lambda hp: hp in G.YELLOW_LAYER or hp in tile or any(hp in t for t in behind)  # noqa: E731
    faces = {R.grid(s)[0] for s in red} | {see[0].split()[1][0], cells[0][0]} | ({"B"} if sign else set())
    only = tuple(n for n, f in (("left", "L"), ("back", "B"), ("bottom", "D")) if f in faces)
    f = G.Fig(0, 0, f"Case {num}{' mirror' if k else ''}: {title}. Orange outline: the tile. {'Cyan outline: the free slot. ' * bool(dest)}"
                    f"{'Red outlines: another long tile there blocks the moves. ' * bool(red)}{mv}. After.")
    f.whole_marks = True
    G.SHADOW_D = 4.6
    G.cube(f, st, 0, 0, S, track=[tuple(M.where(st)[x] for x in tile)], show=show, shadows=True, only=only, target=[dest] if dest else [], blk=red)
    if len(only) < 3:                                # no marks where a hidden face isn't drawn
        assert not any(R.grid(s)[0] in "LBD" and {"L": "left", "B": "back", "D": "bottom"}[R.grid(s)[0]] not in only for s in red)
    if sign:
        f.p.insert(0, "<style>.look{fill:none;stroke:#1f1f1c;stroke-dasharray:3 2.5}.lookb{fill:none;stroke:#1f1f1c}.lookh{fill:none;stroke:#fff}</style>")
        n = len(f.p)
        G._pair_marks(f, [("whole",) + SLOT[second(num, k)]], 0, 0, S, True, (("lookh", 4), ("lookb" if behind else "look", 1.9)), 0.93, 0.43)
        f.p[n:] = f.p[n:][-2:]                       # on the floating back face only
        x = G.proj((2.5, 0, -2.5), 0, 0, S)[0] + 10
        y = G.proj((2.5, -2.5, -2.5 - G.SHADOW_D), 0, 0, S)[1]
        f.text(x, y + 24, "back slot:" if place in ("L2", "W3") else "opposite slot:", 13, cls="muted", anchor="start")
        f.text(x, y + 42, "occupied" if behind else "free", 16, True, anchor="start")
    if "left" in only:
        x, y = G.proj((-2.5 - G.SHADOW_D, -2.5, 2.5), 0, 0, S)
        f.text(x - 4, y + 16, "front edge", 12, cls="muted", anchor="start")
    ax = G._bbox(f.p)[2] + 14
    long = max(96, 11.5 * len(mv) + 16)
    f.text(ax + long / 2, -20, mv, 18, True, mono=True)
    f.arrow(ax, -6, ax + long)
    aside = ("left",) if see[0].split()[1] == "L" else ("back",) if place == "Y" else ("bottom",) if place in ("T", "A") else ()
    G.cube(f, after, ax + long + (122 if "left" in aside else 64), 0, 13, track=[tuple(M.where(after)[x] for x in tile)], show=show,
           shadows=bool(aside), only=aside or None, front=False)
    x0, y0, x1, y1 = G._bbox(f.p)
    f.w, f.h = x1 - x0 + 16, y1 - y0 + 20
    f.p = [f'<g transform="translate({8 - x0:.0f},{12 - y0:.0f})">'] + f.p + ["</g>"]
    f.save(f"h{num}{'RL'[k]}.svg")


def data(num, k):
    """What is drawn, for step2_robot.py: face, row, column of the two squares of each outline."""
    place, sign = PICS[num][:2]
    see, mv = F.PLACES[place][k]
    at = {M.grid_sticker(c[0], int(c[1]), int(c[2]))[0] for c in see[-1].split()[1:]}
    out = {"free": R.grid(SLOT[tuple(see[0].split()[1:])])} if len(see) > 1 else {}
    out |= {"tile": R.grid(next(s for s in R.SPOTS if set(s) == at)), "red": ", ".join(map(R.grid, reds(num, k)))}
    if sign:
        out["alsofree" if sign == "+" else "occupied"] = R.grid(SLOT[second(num, k)])
    return " ".join(f'data-{a}="{v}"' for a, v in out.items()) + f' data-moves="{html.escape(mv)}"'


def page():
    def img(name):
        return "data:image/svg+xml;base64," + base64.b64encode(open(os.path.join(OUT, "img", name), "rb").read()).decode()

    def pic(num):
        place, _, title, colour, see, rank = PICS[num]
        out = [f'<section class="case {colour}"><h3 id="p{num}" data-colour="{colour}"><span class="n">{num}</span>{html.escape(title)} <span class="rank">{rank}</span></h3>']
        more = partner(num, "p")
        out.append(f'<p>{see}{more}</p><div class="two">')
        for k in (0, 1):
            cap, mv = ("Moves", "Mirror")[k], html.escape(F.PLACES[place][k][1])
            out.append(f'<figure><img src="{img(f"h{num}{"RL"[k]}.svg")}" {data(num, k)} alt="Case {num}. {cap}: {mv}">'
                       f"<figcaption>{cap}: <code>{mv}</code></figcaption></figure>")
        return "\n".join(out + ["</div>", '<p class="back"><a href="#recipe">Moves done? Start again with green ↑</a></p></section>'])

    def group(colour):
        return f'<h2 id="{colour}" class="{colour}"><span class="dot"></span>{colour.capitalize()} cases</h2><p>{KINDS[colour]}</p>' + "".join(
            pic(n) for n in PICS if PICS[n][3] == colour)

    def links(colour):
        return " ".join(f'<a class="n {colour}" href="#p{n}">{n}</a>' for n in PICS if PICS[n][3] == colour)

    body = f"""<h1>Step 2: the long tiles up</h1>
<p class="lead"><strong>Goal:</strong> the 8 long tiles left and right of the centres (orange outline) stand in the top two rows, next to yellow. Any colour, on any side.</p>
<figure class="goal"><img src="{'data:image/svg+xml;base64,' + base64.b64encode(open('img/goal2.svg', 'rb').read()).decode()}" alt="The goal of step 2"></figure>
<h2 id="recipe">The recipe</h2>
<p>Keep yellow on top. The recipe is the same for every case: four loops, one inside the other.</p>
<div class="loop"><p><b>1. Colour:</b> <span class="green w">green</span>, then <span class="blue w">blue</span>, then <span class="grey w">grey</span>. Look only at the cases of this colour.</p>
<div class="loop"><p><b>2. Side:</b> hold one side in front. Four sides: <code>y</code> turns the whole cube to the next one, yellow stays on top.</p>
<div class="loop"><p><b>3. <code>Dw</code>:</b> keep that side in front and turn the bottom two layers. Four positions.</p>
<div class="loop"><p><b>4. Source:</b> every long tile that is not in place yet, at the top or at the bottom, and shows in front. Find its case, then check:</p>
<ul class="do"><li>Is the <span class="cy">cyan</span> slot free?</li>
<li>Is the slot with the thin line free or occupied, as drawn?</li>
<li>Is every <span class="rd">red</span> outline empty? Only a tile that lies exactly in it counts, not one that covers just one end.</li></ul>
<p class="yes"><b>All yes: it fits.</b> Do the moves. Start again with <span class="green w">green</span>.</p>
</div></div></div></div>
<p><strong>Nothing fits?</strong> Take the next source in front, then the next <code>Dw</code> position, then the next side. Only then the next colour.</p>
<p>Done when all 8 tiles are up.</p>
<h2>The colours</h2>
<ul class="kinds">
{"".join(f'<li><span class="{c} w">{c.capitalize()}</span> {KINDS[c]}<br>{links(c)}</li>' for c in KINDS)}
</ul>
<p><strong>How often?</strong> Each case has a rank. <span class="rank">common</span> comes up on about 1 cube in 4 or more, <span class="rank">sometimes</span> on about 1 in 5, <span class="rank">very rare</span> on fewer than 1 in 200. <span class="rank">backup</span> fits often, but nearly always another case fits too. Learn the common ones first.</p>
<h2>How to read a picture</h2>
<ul class="do">
<li><strong>Long tile:</strong> one of the 8 tiles from the goal picture. The corner tiles and the tiles in the centre columns don't count.</li>
<li><strong>Slot:</strong> the place for one long tile, in the top two rows, next to the centre. It is <strong>free</strong> when no long tile stands in it (a tile lying flat on yellow may have its end above it).</li>
<li><span class="or">Orange:</span> the source, the tile that the moves take. In front it can stand, lie across, lie flat on white (its end shows in the bottom row) or lie flat on yellow (its end is at the front edge).</li>
<li><span class="cy">Cyan:</span> the free slot. The tile goes there. (Cases 9, 10 and 11 have no cyan.)</li>
<li><strong>Thin line:</strong> a slot on the back that must be free (dashed) or occupied (full). No thin line: it doesn't matter.</li>
<li><strong>Opposite:</strong> the slot straight across the cube, on the opposite face. <strong>Both are free</strong> means: the cyan slot and its opposite.</li>
<li><span class="rd">Red:</span> a long tile that lies exactly there blocks the moves.</li>
<li>The left, back and bottom faces float next to the cube, as if you look through it. Grey stickers can be anything.</li>
</ul>
<p>The moves: <code>Fw</code> turns the front two layers together (<code>Rw</code>, <code>Lw</code>, <code>Dw</code> the same way). A small letter (<code>r</code>, <code>l</code>, <code>d</code>, <code>f</code>) turns only the second layer, the one behind that face. Each turns clockwise as you look at that face; <code>'</code> is the other way, <code>2</code> is twice.</p>
{"".join(group(c) for c in KINDS)}
"""
    css = """:root{--bg:#fbfaf6;--ink:#1d1d1b;--mut:#66645e;--line:#dcd9cf;--card:#fff;--cy:#007fa3;--or:#b85c00;--rd:#d0021b;--gr:#1a7f37;--bl:#1f5fd6;--gy:#6d6b64}
@media (prefers-color-scheme:dark){:root{--bg:#191917;--ink:#ecebe6;--mut:#aaa89f;--line:#3a3934;--card:#22211e;--cy:#33d6ff;--or:#ffa24d;--rd:#ff6b6b;--gr:#3fa65a;--bl:#4c86f0;--gy:#8b897f}}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 system-ui,sans-serif}main{max-width:860px;margin:0 auto;padding:20px 16px 60px}
h1{font-size:1.6rem;margin:0 0 8px}h2{font-size:1.25rem;margin:36px 0 8px;padding-top:14px;border-top:1px solid var(--line)}h3{font-size:1.1rem;margin:28px 0 4px;display:flex;align-items:center;gap:10px}
.n{display:inline-grid;place-items:center;width:1.9em;height:1.9em;border-radius:50%;background:var(--c);color:#fff;font-weight:700;flex:none}
.rd{font-weight:700}.mut{color:var(--mut)}.rank{font-size:13px;font-weight:600;color:var(--mut);border:1px solid var(--line);border-radius:99px;padding:1px 9px;white-space:nowrap}.green{--c:var(--gr)}.blue{--c:var(--bl)}.grey{--c:var(--gy)}.w{font-weight:700;color:var(--c)}.dot{display:inline-block;width:.8em;height:.8em;border-radius:50%;background:var(--c);margin-right:10px}.case{border-left:6px solid var(--c);padding-left:14px;margin:26px 0}.case h3{margin-top:0}a.n{color:#fff;text-decoration:none;margin:6px 4px 0 0}.kinds{list-style:none;padding:0}.kinds li{margin:0 0 14px}.loop{border:2px solid var(--line);border-radius:10px;padding:8px 10px;margin:8px 0;background:var(--card)}.loop p{margin:0 0 4px}.loop .do{margin:4px 0;padding-left:20px}.loop .do li{margin:0 0 4px}.yes{border-top:1px solid var(--line);padding-top:6px}.rd{color:var(--rd)}.back{margin:8px 0 0;font-size:.92em}.do li{margin:0 0 10px}.do ul{margin:8px 0 0;padding-left:20px}.do ul li{margin:0 0 4px}.box{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 14px;margin:10px 0}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:14px}figure{margin:0;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px}
figure img{width:100%;display:block;max-height:340px}figcaption{margin-top:6px}figcaption>code{display:block;white-space:nowrap}figcaption small{display:block;color:var(--mut);font-size:.88em;margin-top:4px}.goal{max-width:210px}code{font:600 1.02em ui-monospace,Menlo,monospace}.cy{color:var(--cy);font-weight:700}.or{color:var(--or);font-weight:700}a{color:var(--cy)}"""
    open(os.path.join(OUT, "page.html"), "w", encoding="utf-8").write(
        f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        "<title>Bandaged 5x5, step 2 (preview)</title>"
        '<meta name="claude:search" content="A step-by-step guide page for step 2 of the bandaged 5x5 cube: putting the 8 long tiles next to yellow. One recipe of four loops and eleven numbered cases in three colours, each with its mirror picture, the free slot, the tile, the places where another tile blocks, the moves and the cube after them.">'
        f"<style>{css}</style></head><body><main>{body}</main></body></html>\n")
    print("wrote page.html")


if __name__ == "__main__":
    import multiprocessing as mp
    G.OUT = os.path.join(OUT, "img")
    os.makedirs(G.OUT, exist_ok=True)
    if REST[:1] == ["page"]:
        for num, _, _, algs in M.STEP2_LIST:
            for cid, _, _ in algs:
                shutil.copy(os.path.join(REST[1], f"s2l-{num}-{cid}.svg"), os.path.join(G.OUT, f"h{num}{cid[-1]}.svg"))
        page()
        sys.exit()
    want = [r for r in REST] or [n + s for n in PICS for s in "RL"]
    with mp.Pool() as pool:
        pool.starmap(fig, [(w[:-1], "RL".index(w[-1])) for w in want], chunksize=1)
    if not REST:
        page()
