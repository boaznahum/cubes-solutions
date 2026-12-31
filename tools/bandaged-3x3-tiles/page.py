"""Writes guides/bandaged-3x3-tiles/index.html: the text is here, every sequence and every place comes from model.py and figures.py.

    python3 -B tools/bandaged-3x3-tiles/page.py        after real3d_guide.py, because it reads the size of the pictures

Change the text here, never in index.html. page_test.py then solves the cube with nothing but the page."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "..", "guides", "bandaged-3x3-tiles")
sys.path[:0] = [GUIDE, os.path.join(HERE, "..")]
import contact  # noqa: E402
import figures as F  # noqa: E402
import model as M  # noqa: E402

V = "1231c"
N, C, W = F.NUMBER, M.CIRCLES, M.WORDS
STEP = [W["steps"][k]["en"] for k in ("shape", "white-green", "yellow", "last")]
BACK = '<p class="back"><a href="#contents">↑ Contents</a></p>'
code = lambda s: f"<code>{s}</code>"
place = lambda p: f"{p} ({N[p]})"
pair = lambda p: f"the {p} pair"
big = lambda s: s[0].upper() + s[1:]
CIRCLE = {"white-green": "the white-green circle", "yellow": "the yellow circle", "last": "the last circle"}
named = lambda c: CIRCLE[c.removesuffix(" back")] + (" backwards" if c.endswith("back") else "")
link = lambda c: f'<a href="#t-{c.replace(" ", "-")}">turn by turn</a>'


def fig(name, caption, attrs=""):
    svg = open(os.path.join(GUIDE, "img", name + "-wide.svg"), encoding="utf-8").read(3000)
    w = int(re.search(r'viewBox="0 0 (\d+)', svg)[1])
    alt = re.search(r'aria-label="([^"]*)"', svg)[1]
    return (f'<figure{attrs}>\n    <picture><source media="(min-width: 700px), print" srcset="img/{name}-wide.svg?v={V}">'
            f'<img src="img/{name}.svg?v={V}" style="max-width:{max(w, 340)}px" alt="{alt}"></picture>\n    <figcaption>{caption}</figcaption>\n  </figure>')


def lies_at(want, circle, p):
    """Where a pair lies after a circle, and what the page says then."""
    st = M.run(C[circle], F.lying(want))
    return F.where(st, p)


def case(step, row, says):
    """One row: its picture, and in the caption where the pair is, the moves, and what comes next."""
    nm, want, circle, pairs, _ = row
    p = pairs[0]
    to = lies_at(want, circle, p)
    return fig(f"s{step}-{nm}", f"<strong>It lies at {place(want[p])}.</strong> {code(C[circle])} ({named(circle)}, {link(circle)}). {says(to)}",
               f' data-step="{step}" data-at="{want[p]}" data-to="{to}"')


def grid(items, back=True):
    """Pictures one below the other, each with its link to the contents."""
    return "\n  ".join(i + ("\n  " + BACK if back else "") for i in items)


def moves():
    say = {"U": "The white side", "F": "The blue side", "R": "The orange side", "B": "The green side"}
    way = {"": "a quarter turn clockwise", "'": "a quarter turn anticlockwise", "2": "a half turn"}
    out = []
    for f in "UFRB":
        out.append(f'<h3 id="turns-{f}">{big(M.COLOUR[f])}: {code(f)}</h3>')
        if f == "B":
            out.append("<p>The back. Clockwise is meant as you look at it <strong>from behind</strong>. In the pictures you see the back through the cube, so there "
                       f"{code('B')} goes round the other way. Your hand doesn't mind: from the front, {code('B')} pulls the top of the back layer to the left.</p>")
        out += [fig("m-" + (f + s).replace("'", "-back"), f"{code(f + s)}: {say[f].lower()}, {way[s]}.") + ("\n  " + BACK if s != "'" else "") for s in ("", "'", "2")]
    return "\n  ".join(out)


def example():
    """The moments of the example of step 1, in words."""
    out, moments = [], F.way_of_step1(M.run(F.START))
    for k, (st, can, f, stops, mv) in enumerate(moments, 1):
        if not f:
            out.append(fig(f"shape-{k}", "<strong>The end.</strong> Every tile lies as on the solved cube. Step 1 is finished."))
            break
        side = M.COLOUR[f]
        free = [M.COLOUR[g] for g in can]
        came = M.COLOUR[moments[k - 2][2]] if k > 1 else ""
        now = [M.COLOUR[g] for g in M.free(st)]
        t = f"<br><strong>Look:</strong> free {'is' if len(now) == 1 else 'are'} {', '.join(now[:-1]) + ' and ' * (len(now) > 1) + now[-1]}.<br><strong>Choose:</strong> "
        if k > 1 and not moments[k - 2][4]:
            t += f"{side}, because {came} was a dead end."
        elif len(free) > 1:
            t += f"{side}; it comes first in the order."
        else:
            t += f"{side}" + (f"; {came} has just been turned." if came else ".")
        t += "<br><strong>Turn and stop:</strong> "
        good = [q for q in stops if stops[q][1]]
        if not mv:
            t += "nothing else gets free anywhere: <strong>a dead end</strong>. Turn it back."
        elif stops[mv][2]:
            t += f"{code(mv)}, because then every tile lies right."
        elif len(good) > 1:
            t += (f"{len(good)} places. The {side} arm points at " + ", or at ".join(f"{M.COLOUR[stops[q][0]]} (number {M.ARM_LIST[f].index(stops[q][0]) + 1})" for q in good)
                  + f". The lowest number wins: {code(mv)}.")
        else:
            t += f"only one place: {code(mv)}."
        t += "<br><strong>Ready?</strong> " + ("Yes." if mv and stops[mv][2] else "No.")
        out.append(fig(f"shape-{k}", f"<strong>Round {k}.</strong>{t}"))
    return ("\n  " + BACK + "\n  ").join(out)


def turn_by_turn():
    out = []
    follow = {"white-green": M.WGR, "white-green back": M.WGR, "yellow": M.YGO, "yellow back": M.YGO, "last": M.WGO, "last back": M.WGO}
    for c, seq in C.items():
        nm = "c-" + c.replace(" ", "-")
        half = 6 if len(seq.split()) == 12 else 5
        t = seq.split()
        out.append(f'<p id="t-{c.replace(" ", "-")}"><strong>{big(named(c))}</strong>, {code(seq)}:</p>')
        out.append(fig(nm + "-a", f"{code(' '.join(t[:half]))}. The cube before each turn, the arrow is the turn to do now. Outlined: one pair, here {pair(follow[c])}, so that you can follow it.") + "\n  " + BACK)
        out.append(fig(nm + "-b", f"Then {code(' '.join(t[half:]))}. The arms and the single corner lie as before.") + "\n  " + BACK)
    return "\n  ".join(out)


def advanced():
    out, home = [], []
    for k, (p, rows) in enumerate(M.JAAP.items(), 1):
        goal = f"{pair(p)} is home." if not home else "the cube is solved: the last three pairs come home together." if k == 5 else f"{pair(p)} is home too."
        out.append(f'<h3 id="advanced-{k}">{k}. {big(pair(p))}</h3>')
        out.append(f"<p><strong>Goal:</strong> {goal}<br><strong>Matters:</strong> where {pair(p)} lies" + (", and that the pairs that are home stay there" if home else "")
                   + ".<br><strong>Doesn't matter:</strong> " + ("nothing any more." if k == 5 else "the grey pairs.") + "</p>")
        out.append(fig(f"a-goal-{N[p]}", f"The goal: {pair(p)} is home."))
        out.append(BACK + f"\n  <p>Is it home already? Then go on. If not, where does it lie?</p>")
        for at in sorted(set(rows) | {b for q, b in M.JAAP_FIRST if q == p}, key=N.get):
            seq = rows.get(at) or M.JAAP_FIRST[p, at]
            to = F.where(M.run(seq, F.lying({**{b: b for b in home}, p: at})), p)
            more = "" if to == p else f" It is at {place(to)} now: go on with that one."
            out.append(fig(f"a-{N[p]}-{N[at]}", f"<strong>It lies at {place(at)}.</strong> {code(seq)}{more}", f' data-step="A{k}" data-pair="{p}" data-at="{at}" data-to="{to}"') + "\n  " + BACK)
        home.append(p)
    return "\n  ".join(out)


def in_the_way(step, first, second):
    want, circles, *_ = F.IN_THE_WAY[step]
    lis = "\n    ".join(f"<li>{code(C[c])} ({named(c)}, {link(c)})</li>" for c in circles)
    return (f'<p>It lies at {place(want[second])}: the home of the other pair, which waits. No single circle takes it to the gate. Do these four, one after the other:</p>\n'
            f'  <ol class="way" data-step="{step}b" data-at="{want[second]}">\n    {lis}\n  </ol>\n  '
            + fig(f"s{step}-way", f"Outlined: {pair(second)}. {big(pair(first))} is away for a while and comes back. At the end one waits and the other is at the gate.") + "\n  " + BACK)


GATE = lambda gate: lambda to: f"It is at the gate now." if to == gate else f"It is at {place(to)} now: go on with that one."
FIRST = lambda gate: lambda to: f"It is at the gate, {place(gate)}, now: go on with that one." if to == gate else f"It is at {place(to)} now: go on with that one."


def rows(step, says, order):
    by = {r[1][r[3][0]]: r for r in F.CASES[step]}
    return grid([case(step, by[a], says(a)) for a in order])


def first_rows(step, wait, gate, order):
    def says(at):
        return lambda to: "Now it waits." if to == wait else FIRST(gate)(to)
    return rows(step, says, order)


names = lambda f: ", ".join(M.COLOUR[g] for g in M.ARM_LIST[f])


def breaks(body):
    """A link to the contents before a picture that is much taller than a phone, unless a heading or a link stands there already."""
    first, *rest = re.split(r"(?=<figure)", body)
    out = first
    for figure in rest:
        svg = open(os.path.join(GUIDE, re.search(r'<img src="([^"?]+)', figure)[1]), encoding="utf-8").read(300)
        lead = re.search(r"<p[^>]*>(?:(?!</p>).)*:</p>\s*$", out, re.S)          # a line that ends in a colon stays with its picture
        cut = lead.start() if lead else len(out)
        if int(re.search(r'viewBox="0 0 \d+ (\d+)', svg)[1]) > 1050 and not re.search(r"</h[23]>\s*$", out[:cut]) and not out[:cut].rstrip().endswith(BACK):
            out = out[:cut] + BACK + "\n  " + out[cut:]
        out += figure
    return out


def page():
    six, back = code(M.SIX), code(M.SIX_BACK)
    six_t = "".join(f"\n      <tr><td>{k}</td><td>{big(b)}</td></tr>" for b, k in N.items())
    lists = "".join(f'\n    <tr data-side="{f}"><td>{M.COLOUR[f]}</td><td>{names(f)}</td></tr>' for f in M.SIDE_ORDER)
    body = f"""
  <h2 id="cheat-sheet">Cheat sheet</h2>
  <p>Everything on one printable page: the rule of step 1, the three circles, and the advanced way. <a href="cheat-sheet.html"><strong>Open the cheat sheet</strong></a>, then print it from your browser.</p>
  <p>For a black-and-white printer, one page too: <a href="cheat-sheet-bw.html"><strong>black-and-white cheat sheet</strong></a>. Letters stand for the colours, and grey pieces don't matter.</p>
  {BACK}

  <h2 id="puzzle">The puzzle</h2>
  <p>It is a 3x3 with <strong>long tiles</strong>. A long tile covers two squares and joins the two pieces under it. So the pieces don't move alone, but in blocks. That is all that is new, and it is a lot: most of the time most sides are blocked.</p>
  <p>The 26 pieces make 13 blocks:</p>
  <ul>
    <li><strong>7 pairs:</strong> a corner and an edge. A pair is named after the three colours of its corner: "the white-green-red pair".</li>
    <li><strong>4 arms:</strong> a centre and an edge. White, blue, orange and green have one each. An arm only turns round its centre.</li>
    <li><strong>The fixed block:</strong> the red centre, the yellow centre and the edge between them. It never moves, so <strong>the red and the yellow side never turn</strong>.</li>
    <li><strong>The single corner,</strong> white-blue-orange: the only piece that is joined to nothing.</li>
  </ul>
  {fig("blocks", "The solved cube four times. In colour: the pairs, the arms, the fixed block, the single corner. A hidden side floats beside the cube, as if you saw through it.")}
  {BACK}

  <h3 id="puzzle-hold">How to hold it</h3>
  <p><strong>White on top, blue in front, orange on the right.</strong> Look at the big centres: they stay in this place all the time. Then red is on the left, green at the back, yellow at the bottom.</p>
  <p>You never turn the whole cube, from the first turn to the last. All pictures show it like this.</p>
  {fig("hold", "The solved cube in its hold, with its three hidden sides.")}
  <p><strong>Is it the same puzzle as yours?</strong> When yours is solved, its long tiles lie as in this picture. When it is mixed: one centre block joins red and yellow, and the single corner is white-blue-orange. Other bandaged cubes need another solution.</p>
  {BACK}

  <h2 id="turns">The turns</h2>
  <h3 id="turns-free">When a side can turn</h3>
  <p>A side is <strong>free</strong> when nothing crosses its edge: every block lies whole inside its layer, or whole outside. Otherwise it is <strong>blocked</strong>. Never use force.</p>
  <ul>
    <li><strong>An arm points at a side: that side is blocked.</strong></li>
    <li>A pair that stands half in the layer blocks it too.</li>
    <li><strong>A shortcut: a free side always has the single corner in it.</strong> So find the single corner, and try only its sides.</li>
  </ul>
  {fig("free", "Is the white side free? Outlined: what is in the way. (In the first cube a pair is in the way as well.)")}
  {BACK}

  <h3 id="turns-letters">The letters</h3>
  <p>A letter is a quarter turn of one side, <strong>clockwise</strong> as you look straight at that side: {code("U")} the top (white), {code("F")} the front (blue), {code("R")} the right side (orange), {code("B")} the back (green). A stroke, {code("U'")}, means anticlockwise. A {code("2")}, {code("U2")}, means a half turn. You need these twelve turns and no others.</p>
  {BACK}
  {moves()}

  <h2 id="story">The story: four steps</h2>
  <p>First the <strong>shape</strong>: bring every tile to lie as on the solved cube, whatever its colour. Then the <strong>pairs</strong>: they lie right, but they sit in each other's places. Sequences that keep the shape bring them home.</p>
  <table class="story">
    <tr><th>Step</th><th>Starts from</th><th>Goal</th></tr>
    <tr><td><a href="#shape">{STEP[0]}</a></td><td>any mixed cube</td><td>{W["steps"]["shape"]["goal"]["en"]}</td></tr>
    <tr><td><a href="#white-green">{STEP[1]}</a></td><td>the shape is right</td><td>{W["steps"]["white-green"]["goal"]["en"]}</td></tr>
    <tr><td><a href="#yellow">{STEP[2]}</a></td><td>two pairs are home</td><td>{W["steps"]["yellow"]["goal"]["en"]}</td></tr>
    <tr><td><a href="#last">{STEP[3]}</a></td><td>four pairs are home</td><td>{W["steps"]["last"]["goal"]["en"]}</td></tr>
  </table>
  {fig("story", "The way to the solved cube. Grey: a pair that doesn't matter yet.")}
  {BACK}
  <p><strong>What there is to remember:</strong></p>
  <ul>
    <li>for step 1: one rule and <a href="#lists">four short lists</a>;</li>
    <li>for steps 2 to 4: one sequence of six turns, {six}, also backwards, and the ending {code("F R2 B' R2")};</li>
    <li>which circle to use from which place. Until you know that, look at the pictures.</li>
  </ul>
  <p>No bad surprise waits at the end: when four pairs are home, the last three are either home too, or one circle takes all three home.</p>
  <p>A whole solve takes about 110 turns. The <a href="#advanced">advanced way</a> replaces steps 2 to 4 and needs far fewer, about 40 instead of 95, but it has 19 sequences.</p>
  {BACK}

  <h2 id="shape">{STEP[0]}</h2>
  <p><strong>Starts from:</strong> any mixed cube.</p>
  <p><strong>Goal:</strong> every tile lies as on the solved cube. Then white, blue and orange are all free, and the arms point like this: <strong>white and green at red, blue at yellow, orange at green.</strong></p>
  <p><strong>Matters:</strong> how the blocks lie, above all the four arms and the single corner.<br><strong>Doesn't matter:</strong> which pair is where. They are grey in this step.</p>
  {fig("goal-1", "The goal of step 1. The pairs lie right, but any pair may be in any of the seven places.")}
  {BACK}

  <h3 id="shape-rule">What to do</h3>
  <p>The cube is a maze: mostly only one or two sides can turn. So you turn one side until another side gets free, then turn that one. Do these four things again and again:</p>
  <ol>
    <li><strong>Look:</strong> which sides are free?</li>
    <li><strong>Choose</strong> a free side, but not the one that you have just turned. Two to choose from? <strong>Blue before orange before green before white.</strong></li>
    <li><strong>Turn it and stop.</strong> Try its three other places: after a quarter turn, a half turn, a three-quarter turn. You can stop where another side gets free.
      <ul>
        <li>One place to stop: take it.</li>
        <li>More than one: take the one where every tile lies right, if there is one. If not, look where the <strong>arm of the turning side</strong> points, and take the place that comes first in <a href="#lists">its list</a>, below.</li>
        <li>None: <strong>a dead end</strong>. Turn the side back to where it was. Then turn the other free side, even if you have just turned that one.</li>
      </ul></li>
    <li><strong>Ready?</strong> Every tile lies right: go to the next step. If not, begin again at 1.</li>
  </ol>
  <p>It takes about 12 turns, and never more than 26.</p>
  {BACK}
  <h3 id="lists">The four lists</h3>
  <p>For number 3, when there is more than one place to stop.</p>
  <table class="tight">
    <tr><th>Turning side</th><th>Best where its arm points at, in this order</th></tr>{lists}
  </table>
  <p>Blue and green have the same list.</p>
  {fig("lists", "The same as a picture: the numbers show where the arm of the turning side should point, 1 is best.")}
  {BACK}

  <h3 id="shape-example">An example, from mixed to ready</h3>
  <p><strong>Only look at this one; you don't have to turn anything.</strong> It shows one mixed cube, and how the four things above bring it to the goal. Yours is mixed in another way, so it needs other turns, but you do the same four things.</p>
  <p>Each figure is one round. Its first picture is the cube now. The other three show the places where the chosen side can stop; ✓ is the one we take. The next figure begins there.</p>
  {example()}
  <p>The whole way: {code(" ".join(mv for *_, mv in F.way_of_step1(M.run(F.START)) if mv))}, six turns.</p>
  <p>Do you want to turn along? Take a solved cube and do {code(F.START)}: then it looks like the first picture of the example.</p>
  {BACK}

  <h2 id="pairs">For steps 2 to 4: places and circles</h2>
  <p>Steps 2 to 4 all work the same way: <strong>look at which place a pair lies, and do the circle that sends it on.</strong> For that you need two things: the names of the places, and three circles. Read this once, then go to <a href="#white-green">step 2</a>.</p>
  {BACK}

  <h3 id="places">Seven places</h3>
  <p>After step 1 every tile lies right. So there are only seven places for the seven pairs, and each place has <strong>the name of the pair that belongs there</strong>. The pictures and the text also give it a number.</p>
  {fig("places", "The seven places, on the solved cube. Number 7 is at the back, below: you don't see it from the front.")}
  <table class="tight">
      <tr><th></th><th>Place</th></tr>{six_t}
  </table>
  <p>A pair never lies turned the wrong way round. At its own place, it is right.</p>
  {BACK}

  <h3 id="six">The six</h3>
  <p>One short sequence is in nearly everything of steps 2 to 4. We call it <strong>the six</strong>:</p>
  <p>The six: {six}<br>The six backwards: {back}</p>
  <p>Alone it breaks the shape. The sequences below always put it right again. So do each one <strong>to its end</strong>.</p>
  {fig("six", f"The six, {six}. The cube before each turn, with the turn to do now.")}
  {BACK}
  {fig("six-back", f"The six backwards, {back}: the same way back.")}
  {BACK}

  <h3 id="circles">Three circles</h3>
  <p>A <strong>circle</strong> is a sequence that sends three pairs round and leaves all else where it was. There are three, and each also goes backwards, the other way round.</p>
  <p><strong>The white-green circle:</strong> {code("U'")}, the six, {code("U")}, the six backwards. In the middle {code("U'")} and {code("U")} meet and fall away:</p>
  <p>{code(C["white-green"])}</p>
  {fig("round-white-green", f"The white-green circle: from {place(M.YGR)} to {place(M.WGO)} to {place(M.WGR)}, and back to {place(M.YGR)}.")}
  {BACK}
  <p><strong>The yellow circle:</strong> {code("R")}, the six backwards, {code("R'")}, the six. In the middle {code("R'")}, {code("R'")} and {code("R")} become one {code("R'")}:</p>
  <p>{code(C["yellow"])}</p>
  {fig("round-yellow", f"The yellow circle: from {place(M.YBR)} to {place(M.YGO)} to {place(M.YBO)}, and back to {place(M.YBR)}.")}
  {BACK}
  <p><strong>The last circle:</strong> the six, then {code("F R2 B' R2")}:</p>
  <p>{code(C["last"])}</p>
  {fig("round-last", f"The last circle: from {place(M.YGR)} to {place(M.YBO)} to {place(M.WBR)}, and back to {place(M.YGR)}.")}
  <p>All six, turn by turn: <a href="#turn-by-turn">below</a>.</p>
  {BACK}

  <h3 id="turn-by-turn">The circles, turn by turn</h3>
  <p>For your first solves. If a side doesn't want to turn, compare your cube with the picture: the arms and the single corner must lie the same.</p>
  {turn_by_turn()}

  <h2 id="white-green">{STEP[1]}</h2>
  <p><strong>Starts from:</strong> every tile lies right.</p>
  <p><strong>Goal:</strong> the white-green-red and the white-green-orange pair are home.</p>
  <p><strong>Matters:</strong> these two pairs, and that the shape stays.<br><strong>Doesn't matter:</strong> the five other pairs. They are grey.</p>
  {fig("goal-2", "The goal of step 2: both white-green pairs (outlined) are home.")}
  {BACK}

  <h3 id="white-green-plan">What to do</h3>
  <p>Both pairs come home together, with one white-green circle:</p>
  <ol>
    <li><a href="#white-green-first">The white-green-red pair</a> <strong>waits</strong> at the place {place(M.WGO)}.</li>
    <li><a href="#white-green-second">The white-green-orange pair</a> goes to the <strong>gate</strong>, the place {place(M.YGR)}.</li>
    <li><a href="#white-green-together">The circle</a> moves each of them on by one place: home.</li>
  </ol>
  <p>Are both home already? Then go to <a href="#yellow">step 3</a>.</p>
  {BACK}

  <h3 id="white-green-first">1. The white-green-red pair waits</h3>
  <p><strong>Goal:</strong> it lies at {place(M.WGO)}. Does it lie there already? Go to <a href="#white-green-second">2</a>.</p>
  <p>Where does it lie? Pink is the pair, cyan is where it goes. After each sequence look again where it is.</p>
  {first_rows("2a", M.WGO, M.YGR, [M.YGR, M.WGR, M.WBR, M.YBO, M.YBR, M.YGO])}

  <h3 id="white-green-second">2. The white-green-orange pair goes to the gate</h3>
  <p><strong>Goal:</strong> it lies at the gate, {place(M.YGR)}. The other pair stays where it waits.</p>
  <p>Does it lie there already? Go to <a href="#white-green-together">3</a>. If not, these are the same ways as for the first pair:</p>
  {rows("2b", lambda at: GATE(M.YGR), [M.WBR, M.YBO, M.YBR, M.YGO])}
  {in_the_way("2", M.WGR, M.WGO)}

  <h3 id="white-green-together">3. Both go home</h3>
  <p>One pair waits, the other is at the gate. The white-green circle, {link("white-green")}:</p>
  <p data-step="2c">{code(C["white-green"])}</p>
  {fig("s2c-both", "The white-green circle takes both home.")}
  {BACK}

  <h2 id="yellow">{STEP[2]}</h2>
  <p><strong>Starts from:</strong> both white-green pairs are home.</p>
  <p><strong>Goal:</strong> the yellow-green-orange and the yellow-blue-red pair are home too.</p>
  <p><strong>Matters:</strong> these two pairs, and that the two white-green pairs stay home.<br><strong>Doesn't matter:</strong> the other three pairs. They are grey.</p>
  {fig("goal-3", "The goal of step 3: these two yellow pairs (outlined) are home as well.")}
  {BACK}

  <h3 id="yellow-plan">What to do</h3>
  <p>The same as in step 2, with the yellow circle and another gate:</p>
  <ol>
    <li><a href="#yellow-first">The yellow-green-orange pair</a> <strong>waits</strong> at the place {place(M.YBR)}.</li>
    <li><a href="#yellow-second">The yellow-blue-red pair</a> goes to the <strong>gate</strong>, now the place {place(M.YBO)}.</li>
    <li><a href="#yellow-together">The yellow circle</a> moves each of them on by one place: home.</li>
  </ol>
  <p>Are both home already? Then go to <a href="#last">step 4</a>.</p>
  {BACK}

  <h3 id="yellow-first">1. The yellow-green-orange pair waits</h3>
  <p><strong>Goal:</strong> it lies at {place(M.YBR)}. Does it lie there already? Go to <a href="#yellow-second">2</a>.</p>
  {first_rows("3a", M.YBR, M.YBO, [M.YBO, M.YGO, M.WBR, M.YGR])}

  <h3 id="yellow-second">2. The yellow-blue-red pair goes to the gate</h3>
  <p><strong>Goal:</strong> it lies at the gate, {place(M.YBO)}. Does it lie there already? Go to <a href="#yellow-together">3</a>.</p>
  {rows("3b", lambda at: GATE(M.YBO), [M.WBR, M.YGR])}
  {in_the_way("3", M.YGO, M.YBR)}

  <h3 id="yellow-together">3. Both go home</h3>
  <p>The yellow circle, {link("yellow")}:</p>
  <p data-step="3c">{code(C["yellow"])}</p>
  {fig("s3c-both", "The yellow circle takes both home.")}
  {BACK}

  <h2 id="last">{STEP[3]}</h2>
  <p><strong>Starts from:</strong> four pairs are home.</p>
  <p><strong>Goal:</strong> the cube is solved.</p>
  <p><strong>Matters:</strong> everything now.<br><strong>Doesn't matter:</strong> nothing any more.</p>
  {fig("goal-4", "The goal: the solved cube.")}
  {BACK}

  <h3 id="last-plan">What to do</h3>
  <p>Three pairs are left: yellow-green-red, yellow-blue-orange and white-blue-red. Either they are home, or all three have to go round by one place. <strong>Where does the yellow-green-red pair lie?</strong></p>
  {BACK}
  {grid([case("4", r, lambda to: "All three are home: the cube is solved.") for r in F.CASES["4"]])}

  <h2 id="advanced">The advanced way</h2>
  <p>By <a href="https://www.jaapsch.net/puzzles/bandage.htm">Jaap Scherphuis</a>. It replaces steps 2 to 4: <strong>one pair after the other goes straight home</strong>, each with a sequence of its own. That is 19 sequences, but only about 40 turns in place of 95, and never more than 59.</p>
  <p>It begins with the right shape: do <a href="#shape">step 1</a> first. The hold and the <a href="#places">seven places</a> stay the same. His page holds the cube another way, so there the same sequences have other letters. It also has a second solution, which is easier to remember, and another way to the shape.</p>
  {BACK}
  {advanced()}

  <h2 id="sources">Sources and assumptions</h2>
  <ul>
    <li>The advanced way: <a href="https://www.jaapsch.net/puzzles/bandage.htm">Bicube / Bandaged Rubik's Cube</a> on Jaap's Puzzle Page, solution 1, written here for our hold.</li>
    <li><strong>Assumption:</strong> your cube has its long tiles where the one in the pictures has them, and the same colours. The Bicube of Uwe Meffert, the puzzle on Jaap's page, has its blocks in the same places, but it can have other colours.</li>
  </ul>
  {BACK}
"""
    body = breaks(body)
    toc, open_ = [], False
    for lv, i, title in re.findall(r'<h([23]) id="([^"]+)">(.*?)</h\1>', body):
        title = re.sub(r"</?code>", "", title)
        if lv == "2":
            toc.append("</ol></li>" if open_ else "</li>" if toc else "")
            toc.append(f'<li><a href="#{i}">{title}</a>')
            open_ = False
        else:
            toc.append(("" if open_ else "<ol>") + f'<li><a href="#{i}">{title}</a></li>')
            open_ = True
    toc = "\n    ".join(x for x in toc + ["</ol></li>" if open_ else "</li>"] if x)
    photo = ""
    if os.path.exists(os.path.join(GUIDE, "img", "photo.webp")):
        photo = (f'<figure class="one">\n    <img src="img/photo.webp?v={V}" alt="The solved bandaged cube: white on top, blue in front, orange on the right, with long tiles that cover two squares">\n'
                 "    <figcaption>The solved cube (photo, background removed).</figcaption>\n  </figure>")
    return f"""<!doctype html>
<!-- Written by tools/bandaged-3x3-tiles/page.py: change the text there. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bandaged 3x3 with 2x1 Tiles: How to Solve It</title>
<meta name="description" content="Solve the bandaged 3x3 with long 2x1 tiles (Bicube) in four steps: first the shape, then the pairs. Every case in pictures, and a faster advanced way.">
<link rel="canonical" href="https://boaznahum.github.io/cubes-solutions/guides/bandaged-3x3-tiles/">
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/style.css">
<style>figure picture img {{ margin: 0 auto; }} .way li {{ margin: 4px 0; }} @media (max-width: 379px) {{ code {{ font-size: .74rem; padding: 1px 3px; }} .way {{ padding-left: 20px; }} }}
@media screen and (max-width: 560px) {{
  .story, .story tbody, .story tr, .story td {{ display: block; }} .story tr:first-child {{ display: none; }}
  .story tr {{ border-bottom: 1px solid var(--line); padding: 8px 0; }} .story td {{ border: 0; padding: 2px 0; }} .story td:nth-child(2)::before {{ content: "Starts from: "; color: var(--muted); }}
}}</style>
</head>
<body class="numbered whole-moves">
<main>
  <div class="crumb"><img class="logo" src="../assets/logo/logo-round-96.png" width="28" height="28" alt=""><a href="../">← All puzzles</a><a class="print-btn" href="cheat-sheet-bw.html">B&amp;W cheat</a><a class="print-btn" href="cheat-sheet.html">Cheat sheet</a></div>
  <h1>Bandaged 3x3 with 2x1 Tiles: How to Solve It</h1>
  <p class="credit"><strong>Credit.</strong> The advanced way on this page is by Jaap Scherphuis, from <a href="https://www.jaapsch.net/puzzles/bandage.htm">Jaap's Puzzle Page: Bicube / Bandaged Rubik's Cube</a>.</p>
  <p class="lead">First bring every tile into its shape, then bring the pairs home. One short sequence does most of the work.</p>
  {contact.INTRO}
  {photo}

  <nav class="toc-box" id="contents" aria-labelledby="contents-title">
  <h2 id="contents-title">Contents</h2>
  <ol class="toc">
    {toc}
  </ol>
  </nav>
{body}  {contact.FOOTER}
</main>
<script src="../assets/zoom.js" defer></script>
<script src="../assets/logo.js" defer></script>
</body>
</html>
"""


if __name__ == "__main__":
    with open(os.path.join(GUIDE, "index.html"), "w", encoding="utf-8") as f:
        f.write(page())
    print("wrote index.html")
