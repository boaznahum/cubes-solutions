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

V = "1231m"
N, C, W = F.NUMBER, M.CIRCLES, M.WORDS
STEP = [W["steps"][k]["en"] for k in ("shape", "white-green", "yellow", "last")]
BACK = '<p class="back"><a href="#contents">↑ Contents</a></p>'
code = lambda s: f"<code>{s}</code>"
place = lambda p: f"place {N[p]}"                # only the number: a name in brackets reads as the pair that lies there (Boaz, 31 December)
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


def turn_by_turn():
    out = []
    follow = {"white-green": M.WGR, "white-green back": M.WGR, "yellow": M.YGO, "yellow back": M.YGO, "last": M.WGO, "last back": M.WGO}
    for c, seq in C.items():
        nm = "c-" + c.replace(" ", "-")
        half = 6 if len(seq.split()) == 12 else 5
        t = seq.split()
        out.append(f'<p id="t-{c.replace(" ", "-")}"><strong>{big(named(c))}</strong>, {code(seq)}:</p>')
        out.append(fig("round-" + c.replace(" ", "-"), "What it does: the arrows show where each pair goes.") + "\n  " + BACK)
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
    """The longest case: four pictures like all the others, each with its own moves."""
    want, *_ = F.IN_THE_WAY[step]
    figs = []
    for k, (c, at, moved) in enumerate(F.way_steps(step), 1):
        st = M.run(C[c], F.lying(at))
        goes = " and ".join(f"{pair(b)} goes to {place(F.where(st, b))}" for b in moved)
        then = "Now do picture " + str(k + 1) + "." if k < 4 else go_to(step + "b")
        figs.append(fig(f"s{step}-way-{k}", f"<strong>Picture {k} of 4.</strong> {code(C[c])} ({named(c)}, {link(c)}). {big(goes)}. {then}", f' data-way="{step}b" data-at="{want[second]}"'))
    return (f'<p><strong>It lies at {place(want[second])}?</strong> Then do these four pictures, one after the other.</p>\n'
            "  " + grid(figs))


NEXT = {"2a": ("white-green-second", "2.2"), "2b": ("white-green-together", "2.3"), "3a": ("yellow-second", "3.2"), "3b": ("yellow-together", "3.3")}
go_to = lambda step: f'Go to <a href="#{NEXT[step][0]}">step {NEXT[step][1]}</a>.'
AGAIN = lambda to: f"It is at {place(to)} now: do the picture for {place(to)} next."
GATE = lambda gate, step: lambda to: f"It is at the gate now. {go_to(step)}" if to == gate else AGAIN(to)


def rows(step, says, order):
    by = {r[1][r[3][0]]: r for r in F.CASES[step]}
    return grid([case(step, by[a], says(a)) for a in order])


def first_rows(step, wait, gate, order):
    def says(at):
        return lambda to: f"Now it waits. {go_to(step)}" if to == wait else AGAIN(to)
    return rows(step, says, order)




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
    body = f"""
  <h2 id="cheat-sheet">Cheat sheet</h2>
  <p>Everything on one printable page: step 1, the three circles, and the advanced way. <a href="cheat-sheet.html"><strong>Open the cheat sheet</strong></a>, then print it from your browser.</p>
  <p>For a black-and-white printer, one page too: <a href="cheat-sheet-bw.html"><strong>black-and-white cheat sheet</strong></a>. Letters stand for the colours, and grey pieces don't matter.</p>
  {BACK}

  <h2 id="puzzle">The puzzle</h2>
  <p>A <strong>tile</strong> is one coloured plate on the cube, what is a sticker on other cubes. Here there are two sizes: a <strong>small tile</strong> covers one square, a <strong>long tile</strong> covers two.</p>
  {fig("tiles", "Two tiles, outlined: L is a long one, S a small one.")}
  {BACK}
  <p>A long tile joins the two pieces under it. So the pieces don't move alone, but in <strong>blocks</strong>. That is all that is new, and it is a lot: most of the time most sides are blocked.</p>
  <p>As on every 3x3 there are three kinds of pieces: a <strong>centre</strong>, in the middle of a side, has one colour; an <strong>edge</strong> has two; a <strong>corner</strong> has three.</p>
  {BACK}

  <h3 id="puzzle-hold">How to hold it</h3>
  <p><strong>White on top, blue in front, orange on the right.</strong> Look at the big centres: they stay in this place all the time. Then red is on the left, green at the back, yellow at the bottom.</p>
  <p>You never turn the whole cube, from the first turn to the last. All pictures show it like this.</p>
  {fig("hold", "The solved cube in its hold, with its three hidden sides.")}
  <p><strong>Is it the same puzzle as yours?</strong> When yours is solved, its long tiles lie as in this picture. When it is mixed: one centre block joins red and yellow, and the single corner is white-blue-orange. Other bandaged cubes need another solution.</p>
  {BACK}

  <h2 id="parts">The parts and their names</h2>
  <p>There are 13 blocks, of only four kinds. Count the tiles of a block, and you know which kind it is:</p>
  <table class="tight">
    <tr><th>Name</th><th>How many</th><th>What it is</th><th>Its tiles</th></tr>
    <tr><td><strong><a href="#parts-pair">Pair</a></strong></td><td>7</td><td>a corner and the edge next to it</td><td>2 long, 1 small</td></tr>
    <tr><td><strong><a href="#parts-arms">Arm</a></strong></td><td>4</td><td>a centre and an edge</td><td>1 long, 1 small</td></tr>
    <tr><td><strong><a href="#parts-others">Fixed block</a></strong></td><td>1</td><td>two centres and the edge between them</td><td>2 long</td></tr>
    <tr><td><strong><a href="#parts-others">Single corner</a></strong></td><td>1</td><td>a corner, joined to nothing</td><td>3 small</td></tr>
  </table>
  <p>In the pictures below only the part with the name is in colour. A hidden side floats beside the cube, as if you saw through it.</p>
  {BACK}

  <h3 id="parts-pair">What is a pair?</h3>
  <p><strong>A pair is one corner and the edge next to it, stuck together.</strong> Two long tiles lie across both pieces, round the corner of the cube, and hold them together. A small tile sits on the third side of the corner.</p>
  <p>On a normal 3x3 a turn can take the corner and the edge apart. Here it can't: they always move as one piece.</p>
  {fig("pair", "One pair, outlined. C is its corner, E its edge. After a turn of the right side the pair lies on top, and C and E are still together.")}
  {BACK}

  <h3 id="parts-pairs">The seven pairs</h3>
  <p>A pair has three colours, and <strong>these three colours are its name</strong>. The white-green-red pair has a white, a green and a red tile. No two pairs have the same three.</p>
  {fig("pairs-white", "The three pairs with white, each at its home.")}
  {BACK}
  {fig("pairs-yellow", "The four pairs with yellow, each at its home.")}
  {BACK}
  <p>A pair keeps its name wherever it lies: look at its colours, not at its place.</p>
  {fig("same-pair", "Twice the same pair, white-green-red: at home, and somewhere else.")}
  {BACK}

  <h3 id="parts-arms">The four arms</h3>
  <p>An arm is named after <strong>the colour of its long tile</strong>, which has the centre in it. The arm turns round this centre, like the hand of a clock, and never leaves its side.</p>
  <p>It <strong>points at</strong> the side where its small tile lies. That changes when it turns; its name doesn't.</p>
  {fig("arms", "The four arms, and where each one points on the solved cube.")}
  {BACK}

  <h3 id="parts-others">The fixed block and the single corner</h3>
  <p><strong>The fixed block</strong> holds the red and the yellow centre. It never moves, so <strong>the red and the yellow side never turn</strong>.</p>
  <p><strong>The single corner</strong> is white, blue and orange. It is the only piece that moves alone.</p>
  {fig("others", "The fixed block, on the left side and the bottom. The single corner, in front.")}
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
  <p>First the <strong>shape</strong>, which is the pattern that the long and the small tiles make, without looking at their colours. Then the <strong>colours</strong>: the pairs are in each other's places, and sequences that keep the shape bring them home.</p>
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
    <li>for step 1: three middle tiles, one after the other, and then one picture;</li>
    <li>for steps 2 to 4: one sequence of six turns, {six}, also backwards, and the ending {code("F R2 B' R2")};</li>
    <li>which circle to use from which place. Until you know that, look at the pictures.</li>
  </ul>
  <p>No bad surprise waits at the end: when four pairs are home, the last three are either home too, or one circle takes all three home.</p>
  <p>A whole solve takes about 150 turns. The <a href="#advanced">advanced way</a> replaces steps 2 to 4 and needs far fewer, about 40 instead of 95, but it has 19 sequences.</p>
  {BACK}

  <h2 id="shape">{STEP[0]}</h2>
  <p><strong>Starts from:</strong> any mixed cube.</p>
  <p><strong>Goal:</strong> the pattern is right. The colours of the pairs can still be mixed.</p>
  <p><strong>The pattern</strong> is the picture that the black lines make: where a long tile lies (the coloured plate over two squares), and where a small one (one square).</p>
  {BACK}

  <h3 id="ready">Ready: how do you know?</h3>
  <p>Hold the cube right: white centre on top, blue in front, orange on the right. Look only at the three sides that you see.</p>
  <p><strong>These colours matter:</strong></p>
  <ol>
    <li><strong>The three arms.</strong> The arm is the long tile in the middle of a side, and it has the colour of that side. It must point the right way: <strong>white to the left, blue down, orange to the back.</strong></li>
    <li><strong>The single corner,</strong> white, blue and orange. It lies in the middle, where the three sides meet. Its three tiles are the only small ones that you see.</li>
  </ol>
  <p><strong>These colours don't matter:</strong> all the other tiles that you see. They only have to be long. They are grey in the picture.</p>
  {fig("ready", "<strong>Ready:</strong> only three small tiles, all at the single corner (outlined), and the arrows go left on white, down on blue, to the back on orange. <strong>Not ready:</strong> 1 and 2 are small tiles too many, 3 points up in place of to the back.")}
  {BACK}
  <p><strong>And left, back and bottom?</strong> You don't have to look at them. It is a rule of this cube: when the three sides in front are right, there is only one way in which the other blocks can lie behind them, and that is the right one. The green arm then points at red by itself.</p>
  <p><strong>Matters:</strong> the arms, the single corner, and that all other tiles in front are long.<br><strong>Doesn't matter:</strong> which pair is where.</p>
  {fig("goal-1", "The goal of step 1, with the hidden sides. In colour: the arms, the fixed block and the single corner. Grey: the pairs; any pair may be in any of these places.")}
  {BACK}

  <h3 id="shape-rule">What to do</h3>
  <p>Like on a 3x3 cube, you begin with white. Hold the cube with <strong>white on top, blue in front, orange on the right</strong>, all the time.</p>
  <p>A side doesn't turn? <strong>Push the sides at the single corner.</strong> Only these can turn.</p>
  <p><strong>The middle tile</strong> of a side is the long tile that covers the centre. It points to the edge that it covers. Other long tiles of the same colour don't count.</p>

  <h4 id="part-white">Step 1.1: White</h4>
  <p>Turn white until the <strong>middle</strong> white tile points <strong>left</strong>.</p>
  <p>White doesn't turn? Turn another side, until white turns. Three turns are always enough.</p>
  {fig("part-1", "The middle white tile points left.")}
  {BACK}

  <h4 id="part-blue">Step 1.2: Blue</h4>
  <p>From now on, don't turn white.</p>
  <p>Turn blue until the <strong>middle</strong> blue tile points <strong>down</strong>.</p>
  <p>It points down already? Go to <a href="#part-orange">step 1.3</a>.</p>
  <p>Blue doesn't turn? Turn orange or green, until blue turns.</p>
  {fig("part-2", "The middle blue tile points down, and white still points left.")}
  {BACK}
  <p><strong>Only white turns, nothing else?</strong> Then your cube is number 1, 3 or 4 here. Look where the single corner is (outlined).</p>
  <p><strong>Only white and green turn?</strong> Then it is number 2. Turn green until your cube looks like the picture.</p>
  <p>Do the moves above the picture. Then the cube is ready: step 1 is finished.</p>
  {fig("part-blue", "Blue doesn't turn: four cubes, each with its moves.")}
  {BACK}

  <h4 id="part-orange">Step 1.3: Orange</h4>
  <p>From now on, don't turn white and blue.</p>
  <p>Turn orange until the <strong>middle</strong> orange tile points <strong>to the back</strong>.</p>
  <p>It points to the back already? Go to <a href="#part-last">step 1.4</a>.</p>
  <p>Orange doesn't turn? Turn green, until orange turns.</p>
  {fig("part-3", "The middle orange tile points to the back, and white and blue are still right.")}
  {BACK}
  <p><strong>It never turns?</strong> Find your cube here and do its moves. Then the cube is ready: step 1 is finished.</p>
  {fig("part-orange", "Orange doesn't turn: nine cubes, each with its moves.")}
  {BACK}

  <h4 id="part-last">Step 1.4: The last moves</h4>
  <p>The three middle tiles are right. Now only ten cubes are possible. One is <a href="#ready">ready</a>. The other nine are here: find yours and do its moves.</p>
  {fig("part-last", "White, blue and orange are right: nine cubes, each with its moves. Look first where the single corner is (outlined). You don't see it? Then it is behind.")}
  {BACK}

  <h2 id="pairs">Places and circles: instructions for steps 2 to 4</h2>
  <p>Steps 2 to 4 all work the same way: <strong>look at which place a pair lies, and do the circle that sends it on.</strong> For that you need two things: the names of the places, and three circles. <strong>Read this once and turn nothing yet.</strong> Then go to <a href="#white-green">step 2</a>.</p>
  {BACK}

  <h3 id="places">Seven places</h3>
  <p>After step 1 the pattern is right. So there are only seven places for the seven pairs. <strong>A pair has colours, a place has a number.</strong> The table says which pair belongs at each place on the solved cube. On your mixed cube another pair can lie there.</p>
  {fig("places", "The seven places, on the solved cube. Number 7 is at the back, below: you don't see it from the front.")}
  <table class="tight">
      <tr><th>Place</th><th>Home of the pair</th></tr>{six_t}
  </table>
  <p>A pair never lies turned the wrong way round. At its own place, it is right.</p>
  {BACK}

  <h3 id="six">The six</h3>
  <p>One short sequence is in nearly everything of steps 2 to 4. We call it <strong>the six</strong>:</p>
  <p>The six: {six}<br>The six backwards: {back}</p>
  <p><strong>What does it do?</strong></p>
  <ul>
    <li>Good: two times, two pairs change places. The pairs at places <strong>1 and 7</strong>, and the pairs at places <strong>4 and 5</strong>.</li>
    <li>Bad: the middle tiles of blue and green are turned away. So the cube isn't ready any more.</li>
  </ul>
  {fig("six-does", "The six. Before: the arrows show where each pair goes. After: the two middle tiles that were turned away are outlined.")}
  {BACK}
  <p>So you never do the six alone. The three circles below are made of it, and they put blue and green right again. Do each circle <strong>to its end</strong>.</p>
  {fig("six", f"The six, {six}. The cube before each turn, with the turn to do now.")}
  {BACK}
  <p>The six backwards sends the pairs the same way. Only blue and green are turned away to other sides:</p>
  {fig("six-back-does", "The six backwards: where each pair goes, and the two middle tiles that were turned away.")}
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
  <p><strong>Starts from:</strong> the pattern is right, the colours are mixed.</p>
  <p><strong>Goal:</strong> the white-green-red and the white-green-orange pair are home.</p>
  <p><strong>Matters:</strong> these two pairs, and that the shape stays.<br><strong>Doesn't matter:</strong> the five other pairs. They are grey.</p>
  {fig("goal-2", "The goal of step 2: both white-green pairs (outlined) are home.")}
  {BACK}

  <h3 id="white-green-plan">What to do</h3>
  <p>Both pairs come home together, with one white-green circle:</p>
  <ul>
    <li><a href="#white-green-first">Step 2.1</a>: the white-green-red pair <strong>waits</strong> at {place(M.WGO)}.</li>
    <li><a href="#white-green-second">Step 2.2</a>: the white-green-orange pair goes to the <strong>gate</strong>, {place(M.YGR)}.</li>
    <li><a href="#white-green-together">Step 2.3</a>: the circle moves each of them on by one place: home.</li>
  </ul>
  <p>Are both home already? Then go to <a href="#yellow">step 3</a>.</p>
  {BACK}

  <h3 id="white-green-first">Step 2.1: The white-green-red pair waits</h3>
  <p><strong>Goal:</strong> it lies at {place(M.WGO)}. Does it lie there already? Go to <a href="#white-green-second">step 2.2</a>.</p>
  {fig("s2a-goal", "The goal of this part: the white-green-red pair lies at place 2.")}
  {BACK}
  <p><strong>Find your case.</strong> Look for the pair with these three colours: <strong>white, green and red</strong>. All three must be there. Look at the left, the back and the bottom too. Then find the picture where the <strong>pink</strong> pair lies at the same place, and do the moves of that picture.</p>
  <p>Cyan is the place it goes to. After the moves look again where the pair is.</p>
  {first_rows("2a", M.WGO, M.YGR, [M.YGR, M.WGR, M.WBR, M.YBO, M.YBR, M.YGO])}

  <h3 id="white-green-second">Step 2.2: The white-green-orange pair goes to the gate</h3>
  <p><strong>Goal:</strong> it lies at the gate, {place(M.YGR)}. The other pair stays where it waits.</p>
  {fig("s2b-goal", "The goal of this part: the white-green-orange pair lies at place 7, at the back.")}
  {BACK}
  <p>Does it lie there already? Go to <a href="#white-green-together">step 2.3</a>.</p>
  <p><strong>Find your case.</strong> Look for the pair with these three colours: <strong>white, green and orange</strong>. All three must be there. Look at the left, the back and the bottom too. Then find the picture where the <strong>pink</strong> pair lies at the same place, and do the moves of that picture.</p>
  {rows("2b", lambda at: GATE(M.YGR, "2b"), [M.WBR, M.YBO, M.YBR, M.YGO])}
  {in_the_way("2", M.WGR, M.WGO)}

  <h3 id="white-green-together">Step 2.3: Both go home</h3>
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
  <ul>
    <li><a href="#yellow-first">Step 3.1</a>: the yellow-green-orange pair <strong>waits</strong> at {place(M.YBR)}.</li>
    <li><a href="#yellow-second">Step 3.2</a>: the yellow-blue-red pair goes to the <strong>gate</strong>, now {place(M.YBO)}.</li>
    <li><a href="#yellow-together">Step 3.3</a>: the yellow circle moves each of them on by one place: home.</li>
  </ul>
  <p>Are both home already? Then go to <a href="#last">step 4</a>.</p>
  {BACK}

  <h3 id="yellow-first">Step 3.1: The yellow-green-orange pair waits</h3>
  <p><strong>Goal:</strong> it lies at {place(M.YBR)}. Does it lie there already? Go to <a href="#yellow-second">step 3.2</a>.</p>
  {fig("s3a-goal", "The goal of this part: the yellow-green-orange pair lies at place 4.")}
  {BACK}
  <p><strong>Find your case.</strong> Look for the pair with these three colours: <strong>yellow, green and orange</strong>. All three must be there. Look at the left, the back and the bottom too. Then find the picture where the <strong>pink</strong> pair lies at the same place, and do the moves of that picture.</p>
  {first_rows("3a", M.YBR, M.YBO, [M.YBO, M.YGO, M.WBR, M.YGR])}

  <h3 id="yellow-second">Step 3.2: The yellow-blue-red pair goes to the gate</h3>
  <p><strong>Goal:</strong> it lies at the gate, {place(M.YBO)}. Does it lie there already? Go to <a href="#yellow-together">step 3.3</a>.</p>
  {fig("s3b-goal", "The goal of this part: the yellow-blue-red pair lies at place 5.")}
  {BACK}
  <p><strong>Find your case.</strong> Look for the pair with these three colours: <strong>yellow, blue and red</strong>. All three must be there. Look at the left, the back and the bottom too. Then find the picture where the <strong>pink</strong> pair lies at the same place, and do the moves of that picture.</p>
  {rows("3b", lambda at: GATE(M.YBO, "3b"), [M.WBR, M.YGR])}
  {in_the_way("3", M.YGO, M.YBR)}

  <h3 id="yellow-together">Step 3.3: Both go home</h3>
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
