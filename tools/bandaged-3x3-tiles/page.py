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

V = "1231n"
N, L = F.NUMBER, M.LAYER
STEP = ["Step 1: the shape", "Step 2: the bottom layer", "Step 3: the top layer"]
SHEET = False                                           # True when the cheat sheets tell the layer method too
WEB = "http://www.multiwingspan.co.uk/puzzle.php?solution=bandaged"
JAAP = "https://www.jaapsch.net/puzzles/bandage.htm"
BACK = '<p class="back"><a href="#contents">↑ Contents</a></p>'
code = lambda s: f"<code>{s}</code>"
place = lambda p: f"place {N[p]}"                # only the number: a name in brackets reads as the pair that lies there (Boaz, 31 December)
pair = lambda p: f"the {p} pair"
big = lambda s: s[0].upper() + s[1:]
NAMED = {"loop": "the loop", "back": "home at the back", "front": "home in front", "top": "the top circle", "swap": "home on the left"}
link = lambda n: f'<a href="#t-{n}">turn by turn</a>'
do = lambda n: f"{code(L[n])} ({link(n)})"


def fig(name, caption, attrs=""):
    svg = open(os.path.join(GUIDE, "img", name + "-wide.svg"), encoding="utf-8").read(3000)
    w = int(re.search(r'viewBox="0 0 (\d+)', svg)[1])
    alt = re.search(r'aria-label="([^"]*)"', svg)[1]
    return (f'<figure{attrs}>\n    <picture><source media="(min-width: 700px), print" srcset="img/{name}-wide.svg?v={V}">'
            f'<img src="img/{name}.svg?v={V}" style="max-width:{max(w, 340)}px" alt="{alt}"></picture>\n    <figcaption>{caption}</figcaption>\n  </figure>')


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


def new_turns():
    way = {"": "a quarter turn clockwise, as seen from the left", "'": "a quarter turn anticlockwise", "2": "a half turn"}
    return "\n  ".join(fig("m-" + ("L" + s).replace("'", "-back"), f"{code('L' + s)}: the green side, {way[s]}.") + ("\n  " + BACK if s != "'" else "") for s in ("", "'", "2"))


def turn_by_turn():
    follow = {"loop": M.WGR, "back": M.YGR, "front": M.WBR, "top": M.WGO, "swap": M.WGR}
    out = []
    for n, seq in L.items():
        out.append(f'<h3 id="t-{n}">{big(NAMED[n])}: {code(seq)}</h3>')
        k = 6 if len(seq.split()) > 8 else 9
        out.append(fig(f"t-{n}-a", f"The cube before each turn; the arrow is the turn to do now. Outlined: {pair(follow[n])}, so that you can follow it.") + "\n  " + BACK)
        if len(seq.split()) > k:
            out.append(fig(f"t-{n}-b", f"Then {code(' '.join(seq.split()[k:]))}.") + "\n  " + BACK)
    return "\n  ".join(out)


TIMES = {0: "Nothing. Go on below.", 1: "once", 2: "twice", 3: "3 times", 4: "4 times"}


def times(part, name, home, goal):
    """The table of one part: where the pair lies, and how often to do the sequence until it lies at the goal."""
    goes, rows = dict(F.way_of(name)), []
    for at in goes:
        k, x = 0, at
        while x != goal:
            k, x = k + 1, goes[x]
        rows.append((k, N[at]))
    say = lambda k: TIMES[0] if not k else f"{NAMED[name]}, {TIMES[k]}"
    tr = "".join(f'\n    <tr><td><strong>{n}</strong></td><td>{big(say(k))}</td></tr>' for k, n in sorted(rows) if n not in home)
    return f'<table class="tight" data-part="{part}">\n    <tr><th>It lies at place</th><th>Do</th></tr>{tr}\n  </table>'


def colours(p):
    a, b, c = p.split("-")
    return f"Look for the pair with these three colours: <strong>{a}, {b} and {c}</strong>. Look at the left, the back and the bottom too."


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
            out.append(fig(f"a-{N[p]}-{N[at]}", f"<strong>It lies at {place(at)}.</strong> {code(M.to_hand(seq))}{more}", f' data-step="A{k}" data-pair="{p}" data-at="{at}" data-to="{to}"') + "\n  " + BACK)
        home.append(p)
    return "\n  ".join(out)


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
    a, b, c, d = M.LAYER_ORDER
    at = dict(zip(range(1, 8), ("bottom, back left", "bottom, front right", "bottom, back right", "bottom, front left", "top, front left", "top, back left", "top, back right")))
    places = "".join(f"\n    <tr><td>{k}</td><td>{at[k]}</td><td>{big(b)}</td></tr>" for b, k in N.items())
    sheet = "" if not SHEET else f"""  <h2 id="cheat-sheet">Cheat sheet</h2>
  <p>Everything on one printable page: step 1, the five sequences, and the advanced way. <a href="cheat-sheet.html"><strong>Open the cheat sheet</strong></a>, then print it from your browser.</p>
  <p>For a black-and-white printer, one page too: <a href="cheat-sheet-bw.html"><strong>black-and-white cheat sheet</strong></a>. Letters stand for the colours, and grey pieces don't matter.</p>
  {BACK}

"""
    body = f"""
{sheet}  <h2 id="puzzle">The puzzle</h2>
  <p>A <strong>tile</strong> is one coloured plate on the cube, what is a sticker on other cubes. Here there are two sizes: a <strong>small tile</strong> covers one square, a <strong>long tile</strong> covers two.</p>
  {fig("tiles", "Two tiles, outlined: L is a long one, S a small one.")}
  {BACK}
  <p>A long tile joins the two pieces under it. So the pieces don't move alone, but in <strong>blocks</strong>. That is all that is new, and it is a lot: most of the time most sides are blocked.</p>
  <p>As on every 3x3 there are three kinds of pieces: a <strong>centre</strong>, in the middle of a side, has one colour; an <strong>edge</strong> has two; a <strong>corner</strong> has three.</p>
  {BACK}

  <h3 id="puzzle-hold">How to hold it</h3>
  <p><strong>White on top, blue in front, orange on the right.</strong> Look at the big centres: they stay in this place all the time. Then red is on the left, green at the back, yellow at the bottom.</p>
  <p>Keep it like this until step 1 is finished. After step 1 you turn the whole cube once, and then <strong>orange</strong> is on top until the end.</p>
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
  <p>A letter is a quarter turn of one side, <strong>clockwise</strong> as you look straight at that side: {code("U")} the top (white), {code("F")} the front (blue), {code("R")} the right side (orange), {code("B")} the back (green). A stroke, {code("U'")}, means anticlockwise. A {code("2")}, {code("U2")}, means a half turn. For step 1 you need these twelve turns and no others.</p>
  {BACK}
  {moves()}

  <h2 id="story">The story: three steps</h2>
  <p>First the <strong>shape</strong>, which is the pattern that the long and the small tiles make, without looking at their colours. Then the pairs go home, <strong>layer by layer, like on a 3x3</strong>: first the bottom layer, then the top layer.</p>
  <table class="story">
    <tr><th>Step</th><th>Starts from</th><th>Goal</th></tr>
    <tr><td><a href="#shape">{STEP[0]}</a></td><td>any mixed cube</td><td>every tile has the right shape and direction; the pairs are still mixed</td></tr>
    <tr><td><a href="#bottom">{STEP[1]}</a></td><td>the shape is right</td><td>the four pairs with red are home</td></tr>
    <tr><td><a href="#top">{STEP[2]}</a></td><td>the bottom layer is ready</td><td>the three pairs with orange are home: solved</td></tr>
  </table>
  {fig("story", "The way to the solved cube. Grey: a pair that doesn't matter yet.")}
  {BACK}
  <p><strong>What there is to remember:</strong></p>
  <ul>
    <li>for step 1: three middle tiles, one after the other, and then one picture;</li>
    <li>for step 2: <strong>the loop</strong>, {code(L["loop"])}, and three short ways home;</li>
    <li>for step 3: one circle, done once or twice.</li>
  </ul>
  <p>A whole solve takes about 80 turns. The <a href="#advanced">advanced way</a> replaces steps 2 and 3 and needs about 40 turns instead of 75, but it has 19 sequences.</p>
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
  <p>Do the moves above the picture. Then the cube is ready, and step 1 is finished: go to <a href="#new-hold">the new hold</a>.</p>
  {fig("part-blue", "Blue doesn't turn: four cubes, each with its moves.")}
  {BACK}

  <h4 id="part-orange">Step 1.3: Orange</h4>
  <p>From now on, don't turn white and blue.</p>
  <p>Turn orange until the <strong>middle</strong> orange tile points <strong>to the back</strong>.</p>
  <p>It points to the back already? Go to <a href="#part-last">step 1.4</a>.</p>
  <p>Orange doesn't turn? Turn green, until orange turns.</p>
  {fig("part-3", "The middle orange tile points to the back, and white and blue are still right.")}
  {BACK}
  <p><strong>It never turns?</strong> Find your cube here and do its moves. Then the cube is ready, and step 1 is finished: go to <a href="#new-hold">the new hold</a>.</p>
  {fig("part-orange", "Orange doesn't turn: nine cubes, each with its moves.")}
  {BACK}

  <h4 id="part-last">Step 1.4: The last moves</h4>
  <p>The three middle tiles are right. Now only ten cubes are possible. One is <a href="#ready">ready</a>. The other nine are here: find yours and do its moves. Then go to <a href="#new-hold">the new hold</a>.</p>
  {fig("part-last", "White, blue and orange are right: nine cubes, each with its moves. Look first where the single corner is (outlined). You don't see it? Then it is behind.")}
  {BACK}

  <h2 id="pairs">Hold, places and loop: instructions for steps 2 and 3</h2>
  <p>Read this once and turn nothing yet. Only the first part, the new hold, you do now.</p>
  {BACK}

  <h3 id="new-hold">Turn the whole cube: orange on top</h3>
  <p>Step 1 is finished, the cube is ready. Now take the whole cube and turn it, without turning any side:</p>
  <p><strong>Orange on top, white in front, blue on the right.</strong></p>
  <p>The single corner stays where it is: on top, in front, on the right. Then green is on the left, and red, the side that never turns, is at the bottom. Hold it like this until the end.</p>
  {fig("new-hold", "The same cube, held in the two ways. The single corner (outlined) stays in its place.")}
  {BACK}

  <h3 id="new-letters">The letters now</h3>
  <p>The letters mean top, front, right and left, as you hold the cube. So now they are other colours:</p>
  <table class="tight" id="hand">
    <tr><th>Letter</th><th>Side</th><th>Colour now</th></tr>
    <tr><td>{code("U")}</td><td>top</td><td>orange</td></tr>
    <tr><td>{code("F")}</td><td>front</td><td>white</td></tr>
    <tr><td>{code("R")}</td><td>right</td><td>blue</td></tr>
    <tr><td>{code("L")}</td><td>left</td><td>green</td></tr>
  </table>
  <p>{code("L")} is new. Clockwise is meant as you look at the green side <strong>from the left</strong>: {code("L")} pulls the front of the left layer down. In the pictures you see the left side through the cube, so there it goes round the other way.</p>
  {BACK}
  {new_turns()}

  <h3 id="places">Seven places</h3>
  <p>There are seven pairs and seven places. <strong>A pair has colours, a place has a number.</strong> Places 1 to 4 are in the bottom layer, places 5 to 7 in the top layer.</p>
  <table class="tight">
    <tr><th>Place</th><th>Where it is</th><th>Home of</th></tr>{places}
  </table>
  <p>The table says which pair belongs at each place on the solved cube. On your mixed cube another pair can lie there.</p>
  {BACK}
  {fig("places", "The seven places. Place 1 is at the back on the left: you see it only on the left and on the back.")}
  <p>A pair never lies turned the wrong way round. At its own place, it is right.</p>
  {BACK}

  <h3 id="the-loop">The loop</h3>
  <p><strong>The loop</strong> is one short sequence that you do again and again:</p>
  <p>{do("loop")}</p>
  <p>Each time it sends five pairs on by one place: <strong>{" → ".join(str(N[x]) for x, _ in F.way_of("loop"))} → {N[M.WGR]}</strong>. It never moves the pairs at places 1 and 2. All other tiles come back to where they were.</p>
  {fig("loop", "One loop: each arrow shows where a pair goes.")}
  <p>So you can bring a pair to any of these five places: do the loop, look where the pair is, and do the loop again.</p>
  <p><strong>Shorter:</strong> 4 loops do the same as 1 loop backwards, {code("U F2 R F' U' R' F'")}.</p>
  {BACK}

  <h2 id="bottom">{STEP[1]}</h2>
  <p><strong>Starts from:</strong> the shape is right, and you hold the cube with <a href="#new-hold">orange on top and white in front</a>.</p>
  <p><strong>Goal:</strong> the four pairs with red are home, in the bottom layer.</p>
  <p><strong>Matters:</strong> these four pairs.<br><strong>Doesn't matter:</strong> the three pairs without red. They are grey.</p>
  {fig("goal-2", "The goal of step 2: the four pairs with red (outlined) are home, and the whole bottom is red.")}
  {BACK}
  <h3 id="bottom-plan">What to do</h3>
  <p>One pair after the other goes home:</p>
  <ul>
    <li><a href="#part-1">Step 2.1</a>: {pair(a)}, to place 1.</li>
    <li><a href="#part-2">Step 2.2</a>: {pair(b)}, to place 2.</li>
    <li><a href="#part-3">Step 2.3</a>: {pair(c)}, to place 3.</li>
    <li><a href="#part-4">Step 2.4</a>: {pair(d)}, to place 4.</li>
  </ul>
  {BACK}

  <h3 id="part-1">Step 2.1: {big(a)} goes to place 1</h3>
  <p>{colours(a)} Is it at place 1 already? Go to <a href="#part-2">step 2.2</a>.</p>
  {fig("p1-goal", f"The goal of step 2.1: {pair(a)} lies at place 1, at the back on the left, at the bottom.")}
  {BACK}
  <p><strong>First bring it to place 5.</strong> Where does it lie now?</p>
  {times("2.1", "loop", [], M.WGO)}
  <p>At <strong>place 2</strong> the loop doesn't move it: see <a href="#stuck">below</a>.</p>
  {fig("p1-loop", f"<strong>The loop:</strong> {do('loop')}. An example: the pair goes from place 6 to place 4. Then once more, and it lies at place 5.", ' data-seq="2.1 loop"')}
  {BACK}
  <p><strong>It lies at place 5? Bring it home:</strong></p>
  {fig("p1-home", f"<strong>From 5 to 1:</strong> {do('back')}. Go to <a href='#part-2'>step 2.2</a>.", ' data-seq="2.1 home"')}
  {BACK}
  <p id="stuck"><strong>It lies at place 2?</strong> Do the same moves first. Then it lies at place 7, and you go on with 3 loops:</p>
  {fig("p1-stuck", f"<strong>From 2 to 7:</strong> {code(L['back'])}. Now do the loop 3 times.", ' data-seq="2.1 stuck"')}
  {BACK}

  <h3 id="part-2">Step 2.2: {big(b)} goes to place 2</h3>
  <p>{colours(b)} Is it at place 2 already? Go to <a href="#part-3">step 2.3</a>.</p>
  {fig("p2-goal", f"The goal of step 2.2: {pair(b)} lies at place 2, in front on the right, at the bottom.")}
  {BACK}
  <p><strong>First bring it to place 4.</strong> Where does it lie now?</p>
  {times("2.2", "loop", [], M.WGR)}
  {fig("p2-loop", f"<strong>The loop:</strong> {do('loop')}. An example: the pair goes from place 6 to place 4.", ' data-seq="2.2 loop"')}
  {BACK}
  <p><strong>It lies at place 4? Bring it home:</strong></p>
  {fig("p2-home", f"<strong>From 4 to 2:</strong> {do('front')}. Go to <a href='#part-3'>step 2.3</a>.", ' data-seq="2.2 home"')}
  <p>Easy to remember: it is the loop, only each letter is the next one: F → U, U → R, R → F.</p>
  {BACK}

  <h3 id="part-3">Step 2.3: {big(c)} goes to place 3</h3>
  <p>{colours(c)} Is it at place 3 already? Go to <a href="#part-4">step 2.4</a>.</p>
  {fig("p3-goal", f"The goal of step 2.3: {pair(c)} lies at place 3, at the back on the right, at the bottom.")}
  {BACK}
  <p>Here the loop alone is enough. Where does it lie now?</p>
  {times("2.3", "loop", [N[M.YBR]], M.YBR)}
  {fig("p3-loop", f"<strong>The loop:</strong> {do('loop')}. An example: the pair goes from place 5 to place 3. It is home: go to <a href='#part-4'>step 2.4</a>.", ' data-seq="2.3 loop"')}
  {BACK}

  <h3 id="part-4">Step 2.4: {big(d)} goes to place 4</h3>
  <p>{colours(d)} Is it at place 4 already? Go to <a href="#top">step 3</a>.</p>
  {fig("p4-goal", f"The goal of step 2.4: {pair(d)} lies at place 4, in front on the left, at the bottom.")}
  {BACK}
  <p>No loop now: it would move place 3. Use <strong>the top circle</strong>, which only moves the three pairs on top. <strong>First bring the pair to place 6.</strong> Where does it lie now?</p>
  {times("2.4", "top", [], M.YGO)}
  {fig("p4-top", f"<strong>The top circle:</strong> {do('top')}. An example: the pair goes from place 7 to place 6.", ' data-seq="2.4 loop"')}
  {BACK}
  <p><strong>It lies at place 6? Bring it home:</strong></p>
  {fig("p4-home", f"<strong>From 6 to 4:</strong> {do('swap')}. The bottom layer is ready: go to <a href='#top'>step 3</a>.", ' data-seq="2.4 home"')}
  {BACK}

  <h2 id="top">{STEP[2]}</h2>
  <p><strong>Starts from:</strong> the bottom layer is ready. Orange on top, white in front.</p>
  <p><strong>Goal:</strong> the cube is solved.</p>
  {fig("goal-3", "The goal: the solved cube.")}
  {BACK}
  <h3 id="top-plan">What to do</h3>
  <p>Three pairs are left. Either they are home, or all three go round by one place. <strong>Where does {pair(M.WGO)} lie?</strong></p>
  <ul>
    <li>At place 5: the cube is solved.</li>
    <li>At place 6: do the top circle <strong>once</strong>.</li>
    <li>At place 7: do the top circle <strong>twice</strong>.</li>
  </ul>
  {fig("top-1", f"<strong>It lies at place 6.</strong> {do('top')}. The cube is solved.", ' data-seq="3 6"')}
  {BACK}
  {fig("top-2", f"<strong>It lies at place 7.</strong> {do('top')}. Now it lies at place 6: do the same moves once more.", ' data-seq="3 7"')}
  {BACK}

  <h2 id="turn-by-turn">Every sequence, turn by turn</h2>
  <p>Orange on top, white in front, blue on the right.</p>
  {turn_by_turn()}

  <h2 id="advanced">The advanced way</h2>
  <p>By <a href="{JAAP}">Jaap Scherphuis</a>. It replaces steps 2 and 3: <strong>one pair after the other goes straight home</strong>, each with a sequence of its own. That is 19 sequences, but only about 40 turns in place of 75, and never more than 59.</p>
  <p>It begins with the right shape: do <a href="#shape">step 1</a> first. The <a href="#new-hold">hold</a> with orange on top and the <a href="#places">seven places</a> are the same as in steps 2 and 3. His page holds the cube another way, so there the same sequences have other letters. It also has a second solution, which is easier to remember, and another way to the shape.</p>
  {BACK}
  {advanced()}

  <h2 id="sources">Sources and assumptions</h2>
  <ul>
    <li>Steps 2 and 3: <a href="{WEB}">Bandaged Cube</a> on Multiwingspan, Twisting Puzzles. The order of the pairs, the loop, the top circle and the last way home are from there. The first way home (step 2.1) is a shorter one of our own.</li>
    <li>The advanced way: <a href="{JAAP}">Bicube / Bandaged Rubik's Cube</a> on Jaap's Puzzle Page, solution 1, written here for our hold.</li>
    <li>Step 1 and all pictures are our own.</li>
    <li><strong>The name:</strong> Jaap's page calls this puzzle Bicube, and Multiwingspan calls it Meffert's Bandaged Cube.</li>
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
<title>Bicube (Meffert's Bandaged Cube): How to Solve It</title>
<meta name="description" content="Solve the Bicube, Meffert's bandaged 3x3 with long 2x1 tiles, in three steps: the shape, the bottom layer, the top layer. Every case in pictures, and a faster advanced way.">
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
  <div class="crumb"><img class="logo" src="../assets/logo/logo-round-96.png" width="28" height="28" alt=""><a href="../">← All puzzles</a>{'<a class="print-btn" href="cheat-sheet-bw.html">B&amp;W cheat</a><a class="print-btn" href="cheat-sheet.html">Cheat sheet</a>' if SHEET else ""}</div>
  <h1>Bicube (Meffert's Bandaged Cube): How to Solve It</h1>
  <p class="credit"><strong>Credit.</strong> Steps 2 and 3, the layer method, are from <a href="{WEB}">Multiwingspan: Bandaged Cube</a>. The advanced way is by Jaap Scherphuis, from <a href="{JAAP}">Jaap's Puzzle Page: Bicube / Bandaged Rubik's Cube</a>.</p>
  <p class="lead">First bring every tile into its shape. Then solve the bottom layer and the top layer, like on a 3x3. One short sequence does most of the work.</p>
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
