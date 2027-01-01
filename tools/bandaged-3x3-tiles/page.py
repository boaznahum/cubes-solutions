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

V = "0101b"
N, L = F.NUMBER, M.LAYER
STEP = ["Step 1: the shape", "Step 2: the bottom layer", "Step 3: the top layer"]
WEB = "http://www.multiwingspan.co.uk/puzzle.php?solution=bandaged"
JAAP = "https://www.jaapsch.net/puzzles/bandage.htm"
BACK = '<p class="back"><a href="#contents">↑ Contents</a></p>'
code = lambda s: f"<code>{s}</code>"
at_ = F.AT.get                                         # where a corner lies: "top front left"
corner = lambda p: f"the {p} corner"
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
    """Every letter, once, before step 1: a place, not a colour (Boaz, 1 January: "why it's not in the beginning of the document?")."""
    say = {"U": "the top", "F": "the front", "R": "the right", "B": "the back", "L": "the left"}
    way = {"": "a quarter turn clockwise", "'": "a quarter turn anticlockwise", "2": "a half turn"}
    out = []
    for f in "UFRBL":
        out.append(f'<h3 id="turns-{f}">{code(f)}: {say[f]}</h3>')
        if f == "B":
            out.append("<p>Clockwise is meant as you look at the back <strong>from behind</strong>. In the pictures you see the back through the cube, so there "
                       f"{code('B')} goes round the other way. Your hand doesn't mind: from the front, {code('B')} pulls the top of the back layer to the left.</p>")
        if f == "L":
            out.append(f"<p>You need it only in steps 2 and 3, with orange on top. Clockwise is meant as you look at it <strong>from the left</strong>: {code('L')} pulls the front of the left layer down. "
                       "In the pictures you see the left through the cube, so there it goes round the other way.</p>")
        out += [fig("m-" + (f + s).replace("'", "-back"), f"{code(f + s)}: {say[f]}, {way[s]}.") + ("\n  " + BACK if s != "'" or f == "L" else "") for s in ("", "'", "2") if f + s != "L2"]
    return "\n  ".join(out)


def turn_by_turn():
    follow = {"loop": M.WGR, "back": M.YGR, "front": M.WBR, "top": M.WGO, "swap": M.WGR}
    out = []
    for n, seq in ((n, s) for n, s in L.items() if n in NAMED):
        out.append(f'<h3 id="t-{n}">{big(NAMED[n])}: {code(seq)}</h3>')
        k = 6 if len(seq.split()) > 8 else 9
        out.append(fig(f"t-{n}-a", f"The cube before each turn; the arrow is the turn to do now. Outlined: {corner(follow[n])}, so that you can follow it.") + "\n  " + BACK)
        if len(seq.split()) > k:
            out.append(fig(f"t-{n}-b", f"Then {code(' '.join(seq.split()[k:]))}.") + "\n  " + BACK)
    return "\n  ".join(out)


def now(step, words, second="", outside="", other=""):
    """The "Now" sentences with their pictures. words: what to say at the place where it stops; second: a heading before that place; outside: the place that is not in the loop; other: another way home, after that place."""
    pair, nm, goal, last = F.GO_HOME[step]
    rows, out = F.now(step), []
    part = f"2.{step}" if step < 5 else "3"
    out.append("<p><strong>Where is it now?</strong> Start there, and go on down until it is home:</p>\n  <ul>" + outside
               + "".join(f'\n    <li><a href="#{n}">{at_(x)}</a></li>' for n, x, s, _ in rows if s) + "\n  </ul>\n  " + BACK)
    for n, x, s, y in rows:
        head = f"Now it is {at_(x)}."
        if s:
            say = words + " Bring it home:" if s == last else f"Do {NAMED[s]}:"
            out += [second] if second and s == last else []
            out.append(f'<p id="{n}"><strong>{head}</strong> {say} {do(s)}</p>\n  '
                       + fig(n, f"Where the {'sequence' if s == last else NAMED[s][4:]} takes it: to {at_(y)}.", f' data-now="{part}"') + "\n  " + BACK)
        else:
            out += [other] if other else []
            then = f"Step {part} is finished.</strong> Go on with step {'2.' + str(step + 1) if step < 4 else '3'}." if step < 5 else "The cube is solved.</strong>"
            out.append(f'<p><strong>{head} It is home. {then}</p>\n  '
                       + fig(n, f"{big(corner(pair))} is home." if step < 5 else "The solved cube.", f' data-now="{part}"') + "\n  " + BACK)
    return "\n  ".join(out)


SECOND_2 = f"""<h4 id="home-2">Step 2.2.2: from there to its home</h4>
  <p><strong>Now:</strong> the corner is bottom front left.</p>
  <p><strong>Main goal:</strong> the corner is home, bottom front right.</p>
  <p><strong>What to do:</strong> {code(L["front"])}. Or use only the loop: go to <a href="#only-loop">the other way</a>.</p>
  <p>It is easy to remember: it is the loop, only each letter is the next one: F → U, U → R, R → F.</p>"""
SECOND_4 = f"""<h4 id="home-4">Step 2.4.2: from there to its home</h4>
  <p><strong>Now:</strong> the corner is top back left.</p>
  <p><strong>Main goal:</strong> the corner is home, bottom front left.</p>
  <p><strong>What to do:</strong> {code(L["swap"])}.</p>"""
OTHER_2 = f"""<p id="only-loop"><strong>The other way, only with the loop.</strong> Is the corner still bottom front left? Do {code("y' x'")}, the loop once, and {code("x y")}. After {code("y' x'")} blue is on top and orange in front. The picture shows all of it: follow the blue arrows.</p>
  """ + fig("loop-home", "Before, the algorithm, after ... until the corner is home. The arrows show what the next algorithm does.", ' data-flow="2.2.2"') + "\n  " + BACK


def colours(p):
    a, b, c = p.split("-")
    return f"Look for the corner with these three colours: <strong>{a}, {b} and {c}</strong>. Look at the left, the back and the bottom too. Its home is where the {a}, the {b} and the {c} centre meet: <strong>{at_(p)}</strong>."


def matters(p, home):
    """Two lines before the goal picture of a step; home: the corners that are home already."""
    stay = (", and that " + " and ".join(corner(h) for h in home) + (" stay" if len(home) > 1 else " stays") + " home") if home else ""
    if len(home) == 3:
        stay = f", and that the three corners of steps 2.1 to 2.{len(home)} stay home"
    return f"<p><strong>Matters:</strong> {corner(p)}{stay}.<br><strong>Doesn't matter:</strong> the grey corners.</p>"


def advanced():
    out, home = [], []
    for k, (p, rows) in enumerate(M.JAAP.items(), 1):
        goal = f"{corner(p)} is home." if not home else "the cube is solved: the last three corners come home together." if k == 5 else f"{corner(p)} is home too."
        out.append(f'<h3 id="advanced-{k}">{k}. {big(corner(p))}</h3>')
        out.append(f"<p><strong>Goal:</strong> {goal}<br><strong>Matters:</strong> where {corner(p)} lies" + (", and that the corners that are home stay there" if home else "")
                   + ".<br><strong>Doesn't matter:</strong> " + ("nothing any more." if k == 5 else "the grey corners.") + "</p>")
        out.append(fig(f"a-goal-{N[p]}", f"The goal: {corner(p)} is home."))
        out.append(BACK + f"\n  <p>Is it home already? Then go on. If not, where does it lie?</p>")
        for at in sorted(set(rows) | {b for q, b in M.JAAP_FIRST if q == p}, key=N.get):
            seq = rows.get(at) or M.JAAP_FIRST[p, at]
            to = F.where(M.run(seq, F.lying({**{b: b for b in home}, p: at})), p)
            more = "" if to == p else f" It is {at_(to)} now: go on with that one."
            out.append(fig(f"a-{N[p]}-{N[at]}", f"<strong>It is {at_(at)}.</strong> {code(M.to_hand(seq))}{more}", f' data-step="A{k}" data-pair="{p}" data-at="{at}" data-to="{to}"') + "\n  " + BACK)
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
    body = f"""
  <h2 id="cheat-sheet">Cheat sheet</h2>
  <p>Everything on one printable page: step 1, the five sequences, and the advanced way. <a href="cheat-sheet.html"><strong>Open the cheat sheet</strong></a>, then print it from your browser.</p>
  <p>For a black-and-white printer, one page too: <a href="cheat-sheet-bw.html"><strong>black-and-white cheat sheet</strong></a>. Letters stand for the colours, and grey pieces don't matter.</p>
  {BACK}

  <h2 id="puzzle">The puzzle</h2>
  <p>A <strong>tile</strong> is one coloured plate on the cube, what is a sticker on other cubes. Here there are two sizes: a <strong>small tile</strong> covers one square, a <strong>long tile</strong> covers two.</p>
  {fig("tiles", "Two tiles, outlined: L is a long one, S a small one.")}
  {BACK}
  <p>A long tile joins the two pieces under it. So the pieces don't move alone, but in <strong>blocks</strong>. That is all that is new, and it is a lot: most of the time most faces are blocked.</p>
  <p>As on every 3x3 there are three kinds of pieces: a <strong>centre</strong>, in the middle of a face, has one colour; an <strong>edge</strong> has two; a <strong>corner</strong> has three.</p>
  {BACK}

  <h3 id="puzzle-hold">How to hold it</h3>
  <p><strong>White on top, blue in front, orange on the right.</strong> Look at the centres, the tiles in the middle of the faces: they never change their face. Then red is on the left, green at the back, yellow at the bottom.</p>
  <p>Keep it like this until step 1 is finished. After step 1 you turn the whole cube once, and then <strong>orange</strong> is on top until the end.</p>
  {fig("hold", "The solved cube in its hold, with its three hidden faces.")}
  <p><strong>Is it the same puzzle as yours?</strong> When yours is solved, its long tiles lie as in this picture. When it is mixed: the red and the yellow centre are stuck together, and the single corner is white-blue-orange. Other bandaged cubes need another solution.</p>
  {BACK}

  <h2 id="parts">The parts and their names</h2>
  <p>The names are those of every 3x3: <strong>corners</strong> and <strong>centres</strong>. Only, here most of them have an edge stuck to them.</p>
  <table class="tight">
    <tr><th>Name</th><th>How many</th><th>What it is</th><th>Its tiles</th></tr>
    <tr><td><strong><a href="#parts-corner">Corner</a></strong></td><td>7</td><td>a corner, with the edge next to it stuck to it</td><td>2 long, 1 small</td></tr>
    <tr><td><strong><a href="#parts-others">Single corner</a></strong></td><td>1</td><td>a corner with nothing stuck to it</td><td>3 small</td></tr>
    <tr><td><strong><a href="#parts-centres">Centre</a></strong></td><td>4</td><td>a centre, with an edge stuck to it</td><td>1 long, 1 small</td></tr>
    <tr><td><strong><a href="#parts-others">Red and yellow centre</a></strong></td><td>1</td><td>two centres, stuck together by the edge between them</td><td>2 long</td></tr>
  </table>
  <p>In the pictures below only the part with the name is in colour. A hidden face floats beside the cube, as if you saw through it.</p>
  {BACK}

  <h3 id="parts-corner">The corners</h3>
  <p><strong>Each corner has one edge stuck to it.</strong> Two long tiles lie across both, round the corner of the cube, and hold them together. A small tile sits on the third face of the corner. They always move as one piece, so forget the edge: <strong>it comes along with its corner</strong>.</p>
  {fig("pair", "One corner, outlined. C is the corner, E the edge that is stuck to it. After a turn of the right face they are still together.")}
  {BACK}
  <p>A corner has three colours, and <strong>these three colours are its name</strong>: white-green-red, for example.</p>
  {fig("pairs-white", "The three corners with white, each at its home. (The fourth is the single corner.)")}
  {BACK}
  {fig("pairs-yellow", "The four corners with yellow, each at its home.")}
  {BACK}

  <h3 id="parts-home">Where does a corner go?</h3>
  <p><strong>As on every 3x3: where the three centres of its colours meet.</strong> The white-blue-red corner goes to where the white, the blue and the red centre meet. The centres never change their face, so you always see where that is.</p>
  {fig("where-home", "A corner somewhere on the cube, and its home.")}
  {BACK}

  <h3 id="parts-centres">The four centres that turn</h3>
  <p>The white, the blue, the orange and the green centre each have an edge stuck to them. So each one is a long tile in the middle of its face, and it turns round like the hand of a clock.</p>
  <p>A centre <strong>points at</strong> the face where its small tile lies. That changes when it turns. Its face never changes.</p>
  {fig("arms", "The four centres, and where each one points on the solved cube.")}
  {BACK}

  <h3 id="parts-others">The red and yellow centre, and the single corner</h3>
  <p><strong>The red and the yellow centre</strong> are stuck together. They never move, so <strong>the red and the yellow face never turn</strong>.</p>
  <p><strong>The single corner</strong> is white, blue and orange. It is the only piece that moves alone.</p>
  {fig("others", "The red and yellow centre, on the left face and the bottom. The single corner, in front.")}
  {BACK}

  <h2 id="turns">The turns</h2>
  <h3 id="turns-free">When a face can turn</h3>
  <p>A face is <strong>free</strong> when nothing crosses its edge: every block lies whole inside its layer, or whole outside. Otherwise it is <strong>blocked</strong>. Never use force.</p>
  <ul>
    <li><strong>A centre points at a face: that face is blocked.</strong></li>
    <li>A corner that stands half in the layer blocks it too.</li>
    <li><strong>A shortcut: a free face always has the single corner in it.</strong> So find the single corner, and try only its faces.</li>
  </ul>
  {fig("free", "Is the white face free? Outlined: what is in the way. (In the first cube a corner is in the way as well.)")}
  {BACK}

  <h3 id="turns-letters">The letters</h3>
  <p>A letter says <strong>which face</strong> you turn, as you hold the cube. {code("U")} is always the top, whatever colour is there. After step 1 you turn the whole cube, so then the top has another colour:</p>
  <table class="tight" id="hand">
    <tr><th>Letter</th><th>Face</th><th>Step 1</th><th>Steps 2 and 3</th></tr>
    <tr><td>{code("U")}</td><td>top</td><td>white</td><td>orange</td></tr>
    <tr><td>{code("F")}</td><td>front</td><td>blue</td><td>white</td></tr>
    <tr><td>{code("R")}</td><td>right</td><td>orange</td><td>blue</td></tr>
    <tr><td>{code("B")}</td><td>back</td><td>green</td><td>not needed</td></tr>
    <tr><td>{code("L")}</td><td>left</td><td>not needed</td><td>green</td></tr>
  </table>
  <p>{code("U")} alone is a quarter turn <strong>clockwise</strong>, as you look straight at that face. A stroke, {code("U'")}, means anticlockwise. A {code("2")}, {code("U2")}, means a half turn.</p>
  {BACK}
  {moves()}

  <h2 id="story">The story: three steps</h2>
  <p>First the <strong>shape</strong>, which is the pattern that the long and the small tiles make, without looking at their colours. Then the corners go home, <strong>layer by layer, like on a 3x3</strong>: first the bottom layer, then the top layer.</p>
  <table class="story">
    <tr><th>Step</th><th>Starts from</th><th>Goal</th></tr>
    <tr><td><a href="#shape">{STEP[0]}</a></td><td>any mixed cube</td><td>every tile has the right shape and direction; the corners are still mixed</td></tr>
    <tr><td><a href="#bottom">{STEP[1]}</a></td><td>the shape is right</td><td>the four corners with red are home</td></tr>
    <tr><td><a href="#top">{STEP[2]}</a></td><td>the bottom layer is ready</td><td>the three corners with orange are home: solved</td></tr>
  </table>
  {fig("story", "The way to the solved cube. Grey: a corner that doesn't matter yet.")}
  {BACK}
  <p><strong>What there is to remember:</strong></p>
  <ul>
    <li>for step 1: three centres, one after the other, and then one picture;</li>
    <li>for step 2: <strong>the loop</strong>, {code(L["loop"])}, and three short ways home;</li>
    <li>for step 3: one circle, done once or twice.</li>
  </ul>
  <p>A whole solve takes about 80 turns. The <a href="#advanced">advanced way</a> replaces steps 2 and 3 and needs about 40 turns instead of 73, but it has 19 sequences.</p>
  {BACK}

  <h2 id="read">How to read a picture</h2>
  <p>An example, from step 2:</p>
  {fig("now-1-1", "The corner is bottom back right. The moves take it to top back right.")}
  {BACK}
  <ul>
    <li><strong>Pink outline:</strong> the part to look at now. Find it on your cube.</li>
    <li><strong>Light blue outline:</strong> where it goes.</li>
    <li><strong>Purple arrow:</strong> the way it goes. In a picture of one turn: which way to turn.</li>
    <li><strong>Grey:</strong> doesn't matter now. Your cube can have any colour there.</li>
    <li><strong>The faces beside the cube:</strong> left, back and bottom, which you can't see from the front. You see them as if you look through the cube.</li>
    <li><strong>Blue arrow between two cubes:</strong> do the moves beside it. Then your cube looks like the next one.</li>
  </ul>
  {BACK}

  <h2 id="shape">{STEP[0]}</h2>
  <p><strong>Starts from:</strong> any mixed cube.</p>
  <p><strong>Goal:</strong> the pattern is right. The colours of the corners can still be mixed.</p>
  <p><strong>The pattern</strong> is the picture that the black lines make: where a long tile lies (the coloured plate over two squares), and where a small one (one square).</p>
  {BACK}

  <h3 id="ready">Ready: how do you know?</h3>
  <p>Hold the cube right: white centre on top, blue in front, orange on the right. Look only at the three faces that you see.</p>
  <p><strong>These colours matter:</strong></p>
  <ol>
    <li><strong>The three centres,</strong> the long tiles in the middle of the faces. They must point the right way: <strong>white to the left, blue down, orange to the back.</strong></li>
    <li><strong>The single corner,</strong> white, blue and orange. It lies in the middle, where the three faces meet. Its three tiles are the only small ones that you see.</li>
  </ol>
  <p><strong>These colours don't matter:</strong> all the other tiles that you see. They only have to be long. They are grey in the picture.</p>
  {fig("ready", "<strong>Ready:</strong> only three small tiles, all at the single corner (outlined), and the arrows go left on white, down on blue, to the back on orange. <strong>Not ready:</strong> 1 and 2 are small tiles too many, 3 points up in place of to the back.")}
  {BACK}
  <p><strong>And left, back and bottom?</strong> You don't have to look at them. It is a rule of this cube: when the three faces in front are right, there is only one way in which the other blocks can lie behind them, and that is the right one. The green centre then points at red by itself.</p>
  <p><strong>Matters:</strong> the centres, the single corner, and that all other tiles in front are long.<br><strong>Doesn't matter:</strong> which corner is where.</p>
  {fig("goal-1", "The goal of step 1, with the hidden faces. In colour: the centres and the single corner. Grey: the other corners; any of them may be in any of these places.")}
  {BACK}

  <h3 id="shape-rule">What to do</h3>
  <p>Like on a 3x3 cube, you begin with white. Hold the cube with <strong>white on top, blue in front, orange on the right</strong>, all the time.</p>
  <p>A face doesn't turn? <strong>Push the faces at the single corner.</strong> Only these can turn.</p>
  <p><strong>The centre</strong> of a face is the long tile in its middle. It points to the edge that it covers. Other long tiles of the same colour don't count.</p>

  <h4 id="part-white">Step 1.1: White</h4>
  <p>Turn white until the white <strong>centre</strong> points <strong>left</strong>.</p>
  <p>White doesn't turn? Turn another face, until white turns. Three turns are always enough.</p>
  {fig("part-1", "The white centre points left.")}
  {BACK}

  <h4 id="part-blue">Step 1.2: Blue</h4>
  <p>From now on, don't turn white.</p>
  <p>Turn blue until the blue <strong>centre</strong> points <strong>down</strong>.</p>
  <p>It points down already? Go to <a href="#part-orange">step 1.3</a>.</p>
  <p>Blue doesn't turn? Turn orange or green, until blue turns.</p>
  {fig("part-2", "The blue centre points down, and white still points left.")}
  {BACK}
  <p><strong>Only white turns, nothing else?</strong> Then your cube is number 1, 3 or 4 here. Look where the single corner is (outlined).</p>
  <p><strong>Only white and green turn?</strong> Then it is number 2. Turn green until your cube looks like the picture.</p>
  <p>Do the moves above the picture. Then the cube is ready, and step 1 is finished: go to <a href="#new-hold">the new hold</a>.</p>
  {fig("part-blue", "Blue doesn't turn: four cubes, each with its moves.")}
  {BACK}

  <h4 id="part-orange">Step 1.3: Orange</h4>
  <p>From now on, don't turn white and blue.</p>
  <p>Turn orange until the orange <strong>centre</strong> points <strong>to the back</strong>.</p>
  <p>It points to the back already? Go to <a href="#part-last">step 1.4</a>.</p>
  {fig("part-3", "The orange centre points to the back, and white and blue are still right.")}
  {BACK}
  <p><strong>Orange doesn't turn?</strong> Turn green, until orange turns.</p>
  <p><strong>Green doesn't turn either?</strong> Then your cube is one of these nine. Look where the single corner is (outlined), find your cube, and do its moves. Then the cube is ready, and step 1 is finished: go to <a href="#new-hold">the new hold</a>.</p>
  {fig("part-orange", "Orange and green don't turn: nine cubes, each with its moves.")}
  {BACK}

  <h4 id="part-last">Step 1.4: The last moves</h4>
  <p>The three centres are right. Now only ten cubes are possible. One is <a href="#ready">ready</a>. The other nine are here: find yours and do its moves. Then go to <a href="#new-hold">the new hold</a>.</p>
  {fig("part-last", "White, blue and orange are right: nine cubes, each with its moves. Look first where the single corner is (outlined). You don't see it? Then it is behind.")}
  {BACK}

  <h2 id="pairs">The new hold and the loop: instructions for steps 2 and 3</h2>
  <p>Read this once and turn nothing yet. Only the first part, the new hold, you do now.</p>
  {BACK}

  <h3 id="new-hold">Turn the whole cube: orange on top</h3>
  <p>Step 1 is finished, the cube is ready. Now take the whole cube and turn it, without turning any face:</p>
  <p><strong>Orange on top, white in front, blue on the right.</strong></p>
  <p>The single corner stays where it is: on top, in front, on the right. Then green is on the left, and red, the face that never turns, is at the bottom. Hold it like this until the end.</p>
  <p>The letters stay the same: {code("U")} is the top, {code("F")} the front, {code("R")} the right, {code("L")} the left.</p>
  {fig("new-hold", "The same cube, held in the two ways. The single corner (outlined) stays in its place.")}
  {BACK}

  <h3 id="places">Where a corner lies</h3>
  <p>There are only three words to say it: <strong>top or bottom, front or back, left or right</strong>. "Top front left" is the corner of the cube that is on top, in front, on the left.</p>
  <p>A corner goes home <a href="#parts-home">where its three centres meet</a>. There it is right at once: it never lies turned the wrong way round.</p>
  {BACK}

  <h3 id="the-loop">The loop</h3>
  <p><strong>The loop</strong> is one short sequence that you do again and again:</p>
  <p>{do("loop")}</p>
  <p>Each time it sends five corners on by one place: <strong>{" → ".join(at_(x) for x, _ in F.way_of("loop"))} → {at_(M.WGR)}</strong>. All other tiles come back to where they were.</p>
  {fig("loop", "One loop: each arrow shows where a corner goes. Only two corners are not in the loop: the grey ones, bottom front right and bottom back left.")}
  <p>So you can bring a corner to any of these five places: do the loop, look where the corner is, and do the loop again.</p>
  {BACK}
  <p><strong>Your corner is not in the loop? Turn the whole cube</strong>, with the single corner still on top, in front, on the right. Then the same loop runs through other corners, and yours is in it. Afterwards turn the cube back.</p>
  <p>Only one corner is never in the loop, however you turn the cube: the one opposite the single corner, bottom back left.</p>
  <p><strong>Shorter:</strong> 4 loops do the same as 1 loop backwards, {code("U F2 R F' U' R' F'")}.</p>
  {BACK}

  <h2 id="bottom">{STEP[1]}</h2>
  <p><strong>Starts from:</strong> the shape is right, and you hold the cube with <a href="#new-hold">orange on top and white in front</a>.</p>
  <p><strong>Goal:</strong> the four corners with red are home, in the bottom layer.</p>
  <p><strong>Matters:</strong> these four corners.<br><strong>Doesn't matter:</strong> the three corners without red. They are grey.</p>
  {fig("goal-2", "The goal of step 2: the four corners with red (outlined) are home, and the whole bottom is red.")}
  {BACK}
  <h3 id="bottom-plan">What to do</h3>
  <p>One corner after the other goes home:</p>
  <ul>
    <li><a href="#part-1">Step 2.1</a>: {corner(a)} goes home, {at_(a)}.</li>
    <li><a href="#part-2">Step 2.2</a>: {corner(b)} goes home, {at_(b)}.</li>
    <li><a href="#part-3">Step 2.3</a>: {corner(c)} goes home, {at_(c)}.</li>
    <li><a href="#part-4">Step 2.4</a>: {corner(d)} goes home, {at_(d)}.</li>
  </ul>
  {BACK}

  <h3 id="part-1">Step 2.1: the {a} corner</h3>
  <p>{colours(a)} Is it home already? Go to <a href="#part-2">step 2.2</a>.</p>
  {matters(a, [])}
  {fig("p1-goal", f"The main goal of step 2.1: {corner(a)} is home, {at_(a)}.")}
  {BACK}
  <p><strong>The story:</strong> the home of this corner is <strong>not in the loop</strong>. So the loop brings it to a <strong>temporary destination</strong>, top front left, and from there one sequence brings it home. Maybe the corner itself is not in the loop either. Then you first bring it in. So there are two sub-goals on the way to the main goal:</p>
  <ul>
    <li><a href="#stuck">Step 2.1.1</a>, <strong>sub-goal 1:</strong> bring it into the loop. (Is it there already? Skip this.)</li>
    <li><a href="#loop-1">Step 2.1.2</a>, <strong>sub-goal 2:</strong> the loop brings it to the temporary destination, top front left.</li>
    <li><a href="#home-1">Step 2.1.3</a>, <strong>main goal:</strong> from there, bring it home, bottom back left.</li>
  </ul>
  {fig("sub-goals-1", "The two sub-goals and the main goal of step 2.1.")}
  {BACK}
  <h4 id="stuck">Step 2.1.1: into the loop</h4>
  <p><strong>Now:</strong> the corner is anywhere, in the loop or not.</p>
  <p><strong>Sub-goal 1:</strong> the corner is in the loop.</p>
  <p><strong>What to do:</strong> look at <strong>bottom front right</strong>. It is the only place that is not in the loop. Is your corner there?</p>
  <ul>
    <li><strong>No:</strong> it is in the loop already. Do nothing here, go to <a href="#loop-1">step 2.1.2</a>.</li>
    <li><strong>Yes:</strong> do {code("x y")}, the loop, the loop again, and {code("y' x'")}. The picture shows all of it: follow the blue arrows.</li>
  </ul>
  <p>{code("x")} turns the whole cube the way of {code("R")}, {code("y")} turns the whole cube the way of {code("U")}. After {code("x y")} white is on top and blue in front.</p>
  {BACK}
  {fig("into-loop", "Before, the algorithm, after, the next algorithm, after ... until the corner is in the loop. The arrows show what the next algorithm does.", ' data-flow="2.1.1"')}
  {BACK}
  <p>Now the corner is <strong>top front left</strong>. That is the temporary destination already, so skip step 2.1.2 and go to <a href="#home-1">step 2.1.3</a>.</p>

  <h4 id="loop-1">Step 2.1.2: the loop, to the temporary destination</h4>
  <p><strong>Now:</strong> the corner is in the loop.</p>
  <p><strong>Sub-goal 2:</strong> the corner is top front left.</p>
  <p><strong>What to do:</strong> do the loop, {code(L["loop"])}, again and again, until the corner is top front left.</p>
  {fig("loop", "What one loop does: every corner goes along its arrow, to the next place.")}
  {BACK}
  {now(1, "This is the temporary destination: sub-goal 2 is reached.", '<h4 id="home-1">Step 2.1.3: from there to its home</h4>\n  <p><strong>Now:</strong> the corner is top front left.</p>\n  <p><strong>Main goal:</strong> the corner is home, bottom back left.</p>', '\n    <li><strong>bottom front right</strong>: not in the loop. <a href="#stuck">Step 2.1.1</a> first.</li>')}

  <h3 id="part-2">Step 2.2: the {b} corner</h3>
  <p>{colours(b)} Is it home already? Go to <a href="#part-3">step 2.3</a>.</p>
  {matters(b, [a])}
  {fig("p2-goal", f"The goal of step 2.2: {corner(b)} is home, {at_(b)}.")}
  {BACK}
  <p><strong>The story:</strong> two places are not in the loop. In one of them, bottom back left, the corner of step 2.1 is already home. The other one is <strong>the home of this corner</strong>. So your corner is always in the loop, but its home is not. The loop brings it to a <strong>temporary destination</strong>, bottom front left, and from there one sequence brings it home. So there is one sub-goal on the way to the main goal:</p>
  <ul>
    <li><a href="#loop-2">Step 2.2.1</a>, <strong>sub-goal:</strong> the loop brings it to the temporary destination, bottom front left.</li>
    <li><a href="#home-2">Step 2.2.2</a>, <strong>main goal:</strong> from there, bring it home, bottom front right.</li>
  </ul>
  {fig("sub-goals-2", "The sub-goal and the main goal of step 2.2.")}
  {BACK}
  <h4 id="loop-2">Step 2.2.1: the loop, to the temporary destination</h4>
  <p><strong>Now:</strong> the corner is in the loop.</p>
  <p><strong>Sub-goal:</strong> the corner is bottom front left.</p>
  <p><strong>What to do:</strong> do the loop, {code(L["loop"])}, again and again, until the corner is bottom front left.</p>
  {now(2, "This is the temporary destination: the sub-goal is reached.", SECOND_2, other=OTHER_2)}

  <h3 id="part-3">Step 2.3: the {c} corner</h3>
  <p>{colours(c)} Is it home already? Go to <a href="#part-4">step 2.4</a>.</p>
  {matters(c, [a, b])}
  {fig("p3-goal", f"The goal of step 2.3: {corner(c)} is home, {at_(c)}.")}
  {BACK}
  <p><strong>The story:</strong> the corner is in the loop, and <strong>its home too</strong>. So the loop alone brings it home.</p>
  <p><strong>Now:</strong> the corner is in the loop.</p>
  <p><strong>Main goal:</strong> the corner is home, bottom back right. There are no sub-goals here.</p>
  <p><strong>What to do:</strong> do the loop, {code(L["loop"])}, again and again, until the corner is home.</p>
  {now(3, "")}

  <h3 id="part-4">Step 2.4: the {d} corner</h3>
  <p>{colours(d)} Is it home already? Go to <a href="#top">step 3</a>.</p>
  {matters(d, [a, b, c])}
  {fig("p4-goal", f"The goal of step 2.4: {corner(d)} is home, {at_(d)}.")}
  {BACK}
  <p><strong>The story:</strong> no loop now, it would move a corner that is home. <strong>The top circle</strong> moves only the three corners on top. It brings the corner to a <strong>temporary destination</strong>, top back left, and from there one sequence brings it home. So there is one sub-goal on the way to the main goal:</p>
  <ul>
    <li><a href="#top-circle-4">Step 2.4.1</a>, <strong>sub-goal:</strong> the top circle brings it to the temporary destination, top back left.</li>
    <li><a href="#home-4">Step 2.4.2</a>, <strong>main goal:</strong> from there, bring it home, bottom front left.</li>
  </ul>
  {fig("sub-goals-4", "The sub-goal and the main goal of step 2.4.")}
  {BACK}
  <h4 id="top-circle-4">Step 2.4.1: the top circle, to the temporary destination</h4>
  <p><strong>Now:</strong> the corner is on top, at one of three places.</p>
  <p><strong>Sub-goal:</strong> the corner is top back left.</p>
  <p><strong>What to do:</strong> do the top circle, {code(L["top"])}, until the corner is top back left.</p>
  {now(4, "This is the temporary destination: the sub-goal is reached.", SECOND_4)}

  <h2 id="top">{STEP[2]}</h2>
  <p>Hold the cube as in step 2: orange on top, white in front. Look for the corner with these three colours: <strong>white, green and orange</strong>. Its home is <strong>top front left</strong>. Is it home already? Then the cube is solved.</p>
  <p><strong>Matters:</strong> the three corners on top, and that the bottom layer stays as it is.<br><strong>Doesn't matter:</strong> nothing any more.</p>
  {fig("goal-3", f"The goal of step 3: {corner(M.WGO)} is home, {at_(M.WGO)}, and the cube is solved.")}
  {BACK}
  <p><strong>The story:</strong> only the three corners on top are left. They are all home, or none of them is. <strong>The top circle</strong> moves just these three, each to the next place. So when one of them comes home, <strong>all three come home</strong>. You look at one corner only.</p>
  <p><strong>Now:</strong> the bottom layer is ready. The white-green-orange corner is on top, but not home.</p>
  <p><strong>Main goal:</strong> the corner is home, top front left, and the cube is solved. There are no sub-goals here.</p>
  <p><strong>What to do:</strong> do the top circle, {code(L["top"])}, until the corner is home. That is once or twice.</p>
  {now(5, "")}

  <h2 id="turn-by-turn">Every sequence, turn by turn</h2>
  <p>Orange on top, white in front, blue on the right.</p>
  {BACK}
  {turn_by_turn()}

  <h2 id="advanced">The advanced way</h2>
  <p>By <a href="{JAAP}">Jaap Scherphuis</a>. It replaces steps 2 and 3: <strong>one corner after the other goes straight home</strong>, each with a sequence of its own. That is 19 sequences, but only about 40 turns in place of 73, and never more than 59.</p>
  <p>It begins with the right shape: do <a href="#shape">step 1</a> first. The <a href="#new-hold">hold</a> with orange on top is the same as in steps 2 and 3. His page holds the cube another way, so there the same sequences have other letters. It also has a second solution, which is easier to remember, and another way to the shape.</p>
  {BACK}
  {advanced()}

  <h2 id="sources">Sources and assumptions</h2>
  <ul>
    <li>Steps 2 and 3: <a href="{WEB}">Bandaged Cube</a> on Multiwingspan, Twisting Puzzles. The order of the corners, the loop, the top circle and the last way home are from there. The first way home (step 2.1) is a shorter one of our own.</li>
    <li>The advanced way: <a href="{JAAP}">Bicube / Bandaged Rubik's Cube</a> on Jaap's Puzzle Page, solution 1, written here for our hold.</li>
    <li>Step 1 and all pictures are our own.</li>
    <li><strong>The name:</strong> Jaap's page calls this puzzle Bicube, and Multiwingspan calls it Meffert's Bandaged Cube.</li>
    <li><strong>Assumption:</strong> your cube has its long tiles where the one in the pictures has them, and the same colours. The Bicube of Uwe Meffert, the puzzle on Jaap's page, has its blocks in the same places, but it can have other colours.</li>
  </ul>
  {BACK}
"""
    body = breaks(body)
    toc, open_ = [], False
    # Only the sections, the steps and the sub-steps 1.1 to 2.4 (Boaz, 1 January 2027: shorter, like the 5x5), and the loop, which the reader looks up.
    for lv, i, title in re.findall(r'<h([234]) id="([^"]+)">(.*?)</h\1>', body):
        if lv != "2" and i != "the-loop" and not re.match(r"Step \d\.\d:", title):
            continue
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
  <div class="crumb"><img class="logo" src="../assets/logo/logo-round-96.png" width="28" height="28" alt=""><a href="../">← All puzzles</a><a class="print-btn" href="cheat-sheet-bw.html">B&amp;W cheat</a><a class="print-btn" href="cheat-sheet.html">Cheat sheet</a></div>
  <h1>Bicube (Meffert's Bandaged Cube): How to Solve It</h1>
  <p class="credit"><strong>Credit.</strong> Steps 2 and 3, the layer method, are from <a href="{WEB}">Multiwingspan: Bandaged Cube</a>. The advanced way is by Jaap Scherphuis, from <a href="{JAAP}">Jaap's Puzzle Page: Bicube / Bandaged Rubik's Cube</a>.</p>
  <p class="lead">First bring every tile into its shape. Then solve the bottom layer and the top layer, like on a 3x3. One short sequence does most of the work.</p>
  {contact.INTRO}
  {photo}

  <nav class="toc-box" id="contents" data-short aria-labelledby="contents-title">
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
