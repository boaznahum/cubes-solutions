"""A reader who has only the page: reads index.html (the order of the sides and which way each turns, the place of each case and its moves, never
model.py's method or words) and solves the cube with it. The model only turns the cube and says what can be seen.

    python3 -B tools/bandaged-3x3-tiles/page_test.py

Step 1 from all 440 shapes, steps 2 and 3 and the advanced way from all 2,520 exchanges. Fails on a case that isn't on the page, a
sequence that is blocked or does something else than its caption says, and a caption, moves or picture that don't belong together."""
import itertools
import json
import os
import html
import re
import sys

GUIDE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../guides/bandaged-3x3-tiles")
sys.path.insert(0, GUIDE)
import model as M  # noqa: E402

HTML = open(os.path.join(GUIDE, "index.html"), encoding="utf-8").read()
FACE = {c: f for f, c in M.COLOUR.items()}
plain = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()
moves = lambda s: re.findall(r"<code>([^<]*)</code>", s)

# ---- what the page says ------------------------------------------------------------------------------------------------
for text in ("Turn white until the white <strong>centre</strong> points <strong>left</strong>.", "Turn blue until the blue <strong>centre</strong> points <strong>down</strong>.", "Turn orange until the orange <strong>centre</strong> points <strong>to the back</strong>."):
    assert text in HTML, text
PARTS = {k: re.findall(r"\d+: ([^;]+)", html.unescape(alt).replace("&#39;", "'")) for k, alt in re.findall(r'img/part-(blue|orange|last)\.svg[^>]*alt="([^"]+)"', HTML)}
assert [len(PARTS[k]) for k in ("blue", "orange", "last")] == [4, 9, 9]
assert "<strong>white to the left, blue down, orange to the back.</strong>" in HTML
ARMS = {"U": "L", "F": "D", "R": "B"}
VIEW = [(0, 1, 0), (0, 0, 1), (1, 0, 0)]
LETTERS = re.findall(r"<tr><td><code>([UFRBL])</code></td><td>(\w+)</td><td>([\w ]+)</td><td>([\w ]+)</td></tr>", HTML)      # letter, face, colour in step 1, in steps 2 and 3
assert {h: FACE[c] for h, _, c, _ in LETTERS if c != "not needed"} == {f: f for f in "UFRB"} and "L2</code>:" not in HTML
HAND = {h: FACE[c] for h, _, _, c in LETTERS if c != "not needed"}      # the letters of steps 2 and 3
assert sorted(HAND) == sorted("UFRL")
assert "red, the face that never turns, is at the bottom" in HTML
SIDE = {"top": "orange", "front": "white", "right": "blue", "left": "green", "bottom": "red", "back": "yellow"}
assert all(SIDE[s] == c for _, s, _, c in LETTERS if c != "not needed")
turned = lambda seq: " ".join(HAND[m[0]] + m[1:] for m in seq.split())
WORDS = r"((?:top|bottom) (?:front|back) (?:left|right))"
AT = lambda words: next(p for p in M.PAIRS if set(p.split("-")) == {SIDE[w] for w in words.lower().split()})     # where three centres meet
LIES = {AT(f"{a} {b} {c}"): f"{a} {b} {c}" for a in ("top", "bottom") for b in ("front", "back") for c in ("left", "right") if (a, b, c) != ("top", "front", "right")}


def pictured(inside, seq, at, to):
    """The picture shows these moves, and this pair on its way."""
    drawn = open(os.path.join(GUIDE, re.search(r'src="(img/[^"?]+)', inside)[1]), encoding="utf-8").read()
    assert f"Before and after {seq.replace(chr(39), '&#39;')}:" in drawn and f"from {at} to {to}" in drawn, (seq, at, to)


# the advanced way: a picture for each place
ROWS, PAIR_OF = {}, {}
for tag, inside in re.findall(r"<figure( data-step[^>]*)>(.*?)</figure>", HTML, re.S):
    d = dict(re.findall(r'data-(\w+)="([^"]*)"', tag))
    said, seq = re.search(rf"It is {WORDS}\.", inside), moves(inside)[0]
    assert AT(said[1]) == d["at"], said[0]
    ROWS[d["step"], d["at"]], PAIR_OF[d["step"]] = [turned(seq)], d["pair"]
    pictured(inside, seq, said[1], LIES[d["to"]])
    after = re.search(rf"It is {WORDS} now", inside)
    assert not after or AT(after[1]) == d["to"], plain(inside)
assert HTML.index('id="stuck"') < HTML.index('id="loop-1"') < HTML.index('data-times="2.1"') < HTML.index('id="now-1-5"') < HTML.index('id="part-2"')      # only forward (Boaz, 31 December)
NOW = re.findall(rf'<p[^>]*><strong>Now it is {WORDS}\.([^\n]*)</p>\s*<figure data-(now)="([\d.]+)">(.*?)</figure>', HTML, re.S)


def one(place, text, inside):
    """One "Now it is ...": the place, the moves (none: it is home), the place to which the picture and its caption take the corner."""
    seq, to = (moves(text) or [None])[0], re.search(rf"takes it: to {WORDS}\.", inside)
    if seq:
        assert f"before {seq}: the" in html.unescape(inside) and f"from {place} to {to[1]}" in inside, (place, seq)
    else:
        assert "It is home." in text and not to
    return place, seq, to and to[1]


# the corner that is not in the loop goes straight home
STUCK, STRAIGHT, INSIDE = re.search(rf'<h4 id="stuck">Step 2\.1\.1: is it {WORDS}\?</h4>.*?<strong>Yes:</strong> do <code>([^<]*)</code>.*?<figure data-straight="2\.1">(.*?)</figure>\s*<p class="back">.*?</p>\s*<p>Now it is home\. Jump to <a href="#part-2">step 2\.2</a>\.</p>', HTML, re.S).groups()
TO = re.search(rf"straight home, to {WORDS}\.", INSIDE)[1]
assert f"before {STRAIGHT}: the" in html.unescape(INSIDE) and f"from {STUCK} to {TO}" in INSIDE
STUCK, STRAIGHT, TO = AT(STUCK), turned(STRAIGHT), AT(TO)
TABLE = {}                                              # step -> its places in order, each with its moves and the next place
for seq, part, inside in re.findall(r'<p><code>([^<]*)</code>[^\n]*</p>\s*<figure data-times="([\d.]+)">(.*?)</figure>', HTML, re.S):      # the picture with a number at each place
    said = {AT(a): int(k) for a, k in re.findall(rf"{WORDS} (\d)", re.search(r'alt="([^"]*)"', inside)[1])}
    order = sorted(said, key=said.get, reverse=True)
    assert sorted(said.values()) == list(range(len(said))) and f"already, {LIES[order[-1]]}." in inside and f"at one of these {({3: 'three', 5: 'five'})[len(said)]} places" in HTML
    TABLE[part] = [(a, turned(seq), b) for a, b in zip(order, order[1:])]
    drawn = open(os.path.join(GUIDE, re.search(r'src="(img/[^"?]+)', inside)[1]), encoding="utf-8").read()
    assert sorted(re.findall(r'text-anchor="middle">(\d)</text>', drawn)) == sorted(map(str, said.values())), part
for w, text, kind, part, inside in NOW:
    if kind == "now":
        a, q, b = one(w, text, inside)
        TABLE[part].append((AT(a), q and turned(q), b and AT(b)))
for part, rows in TABLE.items():
    assert [b for _, _, b in rows[:-1]] == [a for a, _, _ in rows[1:]] and rows[-1][1:] == (None, None), part
PARTS_2 = re.findall(r'<h3 id="part-\d">Step (2\.\d): the ([\w-]+) corner</h3>', HTML)
assert len(PARTS_2) == 4 and sorted(TABLE) == [k for k, _ in PARTS_2] + ["3"]
assert all(f"centre meet: <strong>{LIES[p]}</strong>" in HTML for _, p in PARTS_2)
print(f"ok  read from the page: the rule of step 1, {len(ROWS)} cases of the advanced way, {sum(map(len, TABLE.values())) + 1} places of the corner in steps 2 and 3")

# ---- step 1 ------------------------------------------------------------------------------------------------------------
small = lambda st: [ps[0] for _, n, ps in M.tiles(st) if n in VIEW and len(ps) == 1]
ready = lambda st: small(st) == [(1, 1, 1)] * 3 and all(M.points_at(st, f) == g for f, g in ARMS.items())


def free_sides(st):
    """What a hand finds: the sides that meet at the single corner and move."""
    corner = M.block_places(st, "single")[0]
    free = [f for f in M.free(st) if sum(a * b for a, b in zip(corner, M.NORMAL[f])) == 1]
    assert free == M.free(st), "a side turns that doesn't meet at the single corner"
    return free


LOOKS = {k: {M.shape(M.part_start(q)): q for q in v} for k, v in PARTS.items()}   # the picture is drawn from the same start
assert "Now the single corner goes to its place: on top, in front, on the right." in HTML and all(M.block_places(M.part_start(q), "single")[0] != (1, 1, 1) for q in PARTS["last"])      # so "Is it there already? Then the cube is ready"
assert "Then your cube is number 1, 3 or 4 here." in HTML and [k for k, q in enumerate(PARTS["blue"], 1) if M.free(M.part_start(q)) == ["U"]] == [1, 3, 4]
assert "Then it is number 2." in HTML and sorted(M.free(M.part_start(PARTS["blue"][1]))) == ["B", "U"]


def turn_until(st, sides, good):
    """The fewest turns of these sides after which good(cube); None: never. (A hand that tries needs more.)"""
    line, met = [(st, 0)], {M.shape(st)}
    for x, n in line:
        if good(x):
            return x, n
        for f in free_sides(x):
            for q in ("", "2", "'") if f in sides else ():
                new = M.move(x, f + q)
                if M.shape(new) not in met:
                    met.add(M.shape(new))
                    line.append((new, n + 1))
    return None


def shape(st):
    """The four parts of the page."""
    right = lambda *fs: lambda x: all(M.points_at(x, f) == {"U": "L", "F": "D", "R": "B"}[f] for f in fs)
    st, total = turn_until(st, "UFRB", right("U"))
    assert total <= 3
    for goal, sides, part in ((right("U", "F"), "FRB", "blue"), (right("U", "F", "R"), "RB", "orange")):
        found = turn_until(st, sides, goal)
        if part == "orange":                              # "Green doesn't turn either?": then, and only then, it is one of the nine
            assert bool(found) == bool(goal(st) or {"R", "B"} & set(M.free(st))) and "Green doesn't turn either?" in HTML
        if not found:
            st, n = turn_until(st, "B" if part == "blue" else "", lambda x: M.shape(x) in LOOKS[part])
            seq = LOOKS[part][M.shape(st)]
            return M.run(seq, st), total + n + len(seq.split())
        st, total = found[0], total + found[1]
    if ready(st):
        return st, total
    seq = LOOKS["last"][M.shape(st)]
    return M.run(seq, st), total + len(seq.split())


_, states, _ = M.shape_graph()
ns = []
for st in states:
    end, n = shape(st)
    assert M.shape(end) == M.shape(M.SOLVED)
    ns.append(n)
print(f"ok  step 1 from all {len(ns)} shapes: {sum(ns) / len(ns):.1f} turns on average, {max(ns)} at most, with the fewest turns in each part")

# ---- the pairs ---------------------------------------------------------------------------------------------------------
GOES = {}


def play(lies, seq):
    """lies: pair -> place. What a sequence does to the places is asked from the model once, on the solved cube."""
    if seq not in GOES:
        st = M.run(seq)
        assert M.shape(st) == M.shape(M.SOLVED), seq
        GOES[seq] = {b: M.BLOCK_OF[M.block_places(st, b)[0]] for b in M.PAIRS}
    return {b: GOES[seq][p] for b, p in lies.items()}


def bring(lies, pair, to, step):
    """The page's cases, one after the other, until the pair lies there."""
    n = 0
    while lies[pair] != to:
        for seq in ROWS[step, lies[pair]]:
            lies, n = play(lies, seq), n + len(seq.split())
        assert n < 200, (pair, step)
    return lies, n


def beginner(lies):
    n = 0

    def do(seq, k=1):
        nonlocal lies, n
        for _ in range(k):
            lies, n = play(lies, seq), n + len(seq.split())
    done = []
    for part, pair in PARTS_2:
        if lies[pair] != pair:
            places = [a for a, _, _ in TABLE[part]]
            if lies[pair] not in places:
                assert part == "2.1" and lies[pair] == STUCK and TO == pair      # in 2.2 to 2.4 the page says: then it must be in the loop, or on top
                do(STRAIGHT)
                done.append(pair)
                assert lies[pair] == pair
                continue
            for at, seq, _ in TABLE[part][places.index(lies[pair]):]:
                assert lies[pair] == at
                if seq:
                    do(seq)
        done.append(pair)
        assert all(lies[p] == p for p in done), (part, lies)
    if lies[M.WGO] != M.WGO:                              # step 3: only this corner is looked at
        for at, seq, _ in TABLE["3"][[a for a, _, _ in TABLE["3"]].index(lies[M.WGO]):]:
            assert lies[M.WGO] == at
            if seq:
                do(seq)
    return lies, n


def advanced(lies):
    n = 0
    for k in range(1, 6):
        lies, a = bring(lies, PAIR_OF[f"A{k}"], PAIR_OF[f"A{k}"], f"A{k}")
        n += a
    return lies, n


for name, way in (("steps 2 and 3", beginner), ("the advanced way", advanced)):
    ns = []
    for perm in itertools.permutations(M.PAIRS):
        if sum(a > b for a, b in itertools.combinations(perm, 2)) % 2 == 0:
            end, n = way(dict(zip(M.PAIRS, perm)))
            assert all(a == b for a, b in end.items())
            ns.append(n)
    print(f"ok  {name} from all {len(ns)} exchanges: {sum(ns) / len(ns):.1f} turns on average, {max(ns)} at most")

# ---- what the page says about the loop ---------------------------------------------------------------------------------------
LOOP = turned(moves(re.search(r'<h3 id="the-loop">(.*?)<figure', HTML, re.S)[1])[0])
said = [AT(x) for x in re.search(r"on by one place: <strong>([^<]*)</strong>", HTML)[1].split(" → ")]
assert play({b: b for b in M.PAIRS}, LOOP) == {**{b: b for b in M.PAIRS}, **dict(zip(said, said[1:]))} and set(M.PAIRS) - set(said) == {AT("bottom back left"), AT("bottom front right")}
assert "4 loops do the same as 1 loop backwards" in HTML and M.run(turned(re.search(r"loop backwards, <code>([^<]*)</code>", HTML)[1])) == M.run(" ".join([LOOP] * 4))
nxt = dict(re.findall(r"(\w) → (\w)(?=[,.])", re.search(r"each letter is the next one: (.*?)</p>", HTML)[1]))
assert turned(" ".join(nxt[m[0]] + m[1:] for m in M.to_hand(LOOP).split())) == TABLE["2.2"][-2][1]
# the launch positions: the places where the last move begins; how often the loop is needed at most
for part, gate, k in (("2.1", "top front left", 4), ("2.2", "bottom front left", 4), ("2.3", None, 4), ("2.4", "top back left", 2), ("3", None, 2)):
    rows, here = TABLE[part], re.search(rf'<h3 id="part-{part[-1]}">.*?(?=<h[23])' if part != "3" else r'<h2 id="top">.*?(?=<h2)', HTML, re.S)[0]
    assert re.findall(rf"<strong>launch position</strong>(?: is|,) {WORDS}", here) == [gate] * bool(gate) and (not gate or AT(gate) == rows[-2][0]), part
    assert len([1 for _, q, _ in rows if q == rows[0][1]]) == k, part
    for name in ("Bring it to the launch position", "Bring it home") if gate else ():
        assert re.search(rf"<h4 id=\"[\w-]+\">Step {part}\.\d: {name[0].lower() + name[1:]}</h4>", here), (part, name)
print("ok  what the loop does, 4 loops = 1 backwards, step 2.2.2 is the loop with the next letters, the launch positions and how many loops at most")

# ---- "Matters" in steps 2.1 to 3: the corner of the step, and the ones that stay home really stay in every move of the step -----
order = [p for _, p in PARTS_2]
for k, corner in enumerate(order, 1):
    line = re.search(rf'<h3 id="part-{k}">.*?<strong>Matters:</strong> (.*?)<br><strong>Doesn\'t matter:</strong> the grey corners.</p>', HTML, re.S)[1]
    home = re.findall(r"the (\w+-\w+-\w+) corner", line)
    assert home[0] == corner and (home[1:] == order[:k - 1] or k == 4 and "the three corners of steps 2.1 to 2.3 stay home" in line), line
    for _, seq, *_ in TABLE[f"2.{k}"]:
        assert not seq or all(play({b: b for b in M.PAIRS}, seq)[b] == b for b in order[:k - 1]), (k, seq)
assert "<strong>Matters:</strong> the three corners on top, and that the bottom layer stays as it is." in HTML
assert all(play({b: b for b in M.PAIRS}, seq)[b] == b for _, seq, *_ in TABLE["3"] if seq for b in order)
print("ok  what matters in steps 2.1 to 3")

CUBES = {c["id"]: c for c in json.load(open(os.path.join(GUIDE, "..", "..", "apps", "bandaged-3x3-tiles", "cubes.json"), encoding="utf-8"))}      # the links into the app (#270): a cube that is there, and in steps 2 and 3 with the corner of this step at one of the places in the picture
links = re.findall(r'src="img/([\w-]+)\.svg[^>]*>(?:(?!</figure>).)*?bandaged-3x3-tiles/#ready=([\w-]+)&(?:amp;)?step=([\d.]+)"', HTML, re.S)
assert len(links) == 12, links
for img, cube, step in links:
    c = CUBES[cube]
    if step[0] != "1":
        pair = ([*M.LAYER_ORDER, M.WGO])[int(step[-1]) - 1 if "." in step else 4]
        place = next(p for p in M.PAIRS if {dict(U="orange", F="white", R="blue", L="green", D="red", B="yellow")[f] for f in c["from"]} == set(p.split("-")))
        assert c["pair"] == pair and place in ([M.WBR] if img == "straight" else [a for a, _, _ in TABLE[step]]), (img, cube, step)
print(f"ok  {len(links)} links to a ready cube in the app, each at the step of its picture")
