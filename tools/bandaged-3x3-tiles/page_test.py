"""A reader who has only the page: reads index.html (the order of the sides and which way each turns, the place of each case and its moves, never
model.py's method or words) and solves the cube with it. The model only turns the cube and says what can be seen.

    python3 -B tools/bandaged-3x3-tiles/page_test.py

Step 1 from all 440 shapes, steps 2 to 4 and the advanced way from all 2,520 exchanges. Fails on a case that isn't on the page, a
sequence that is blocked or does something else than its caption says, and a caption, moves or picture that don't belong together."""
import itertools
import os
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
ORDER = [FACE[c.lower()] for c in re.search(r"<strong>(\w+) before (\w+) before (\w+) before (\w+)\.</strong>", HTML).groups()]
WAY = {FACE[c.lower()]: {"clockwise": "", "anticlockwise": "'"}[way] for way, said, shown in re.findall(r'<li data-way="(\w+)">([^:]+): <strong>(\w+)', HTML) if way == shown for c in re.findall(r"\w+", said) if c != "or"}
assert sorted(WAY) == sorted(ORDER) == sorted("UFRB")
assert "<strong>white to the left, blue down, orange to the back.</strong>" in HTML
ARMS = {"U": "L", "F": "D", "R": "B"}
VIEW = [(0, 1, 0), (0, 0, 1), (1, 0, 0)]
ROWS, seen = {}, 0
for tag, inside in re.findall(r"<figure( data-step[^>]*)>(.*?)</figure>", HTML, re.S):
    d = dict(re.findall(r'data-(\w+)="([^"]*)"', tag))
    said = re.search(r"It lies at place \d \(([\w-]+)\)", inside)
    assert said[1] == d["at"], said[0]
    seq = moves(inside)[0]
    ROWS[d["step"], d["at"]] = [seq]
    drawn = open(os.path.join(GUIDE, re.search(r'src="(img/[^"?]+)', inside)[1]), encoding="utf-8").read()
    assert f"Before and after {seq.replace(chr(39), '&#39;')}:" in drawn and f"from the place {d['at']} to the place {d['to']}" in drawn, (d, "another picture")
    after = re.search(r"It is at place \d \(([\w-]+)\) now", inside)
    assert not after or after[1] == d["to"], plain(inside)
    seen += 1
for step, at, inside in re.findall(r'<ol class="way" data-step="(\w+)" data-at="([^"]+)">(.*?)</ol>', HTML, re.S):
    ROWS[step, at] = moves(inside)
TOGETHER = {s: moves(x)[0] for s, x in re.findall(r'<p data-step="(\w+)">(.*?)</p>', HTML)}
PAIR_OF = {f"A{k}": p for k, p in re.findall(r'data-step="A(\d)" data-pair="([^"]+)"', HTML)}
print(f"ok  read from the page: the rule of step 1, {seen} cases with a picture, {len(ROWS) - seen} with several circles")

# ---- step 1 ------------------------------------------------------------------------------------------------------------
small = lambda st: [ps[0] for _, n, ps in M.tiles(st) if n in VIEW and len(ps) == 1]
ready = lambda st: small(st) == [(1, 1, 1)] * 3 and all(M.points_at(st, f) == g for f, g in ARMS.items())


def free_sides(st):
    """What a hand finds: the sides that meet at the single corner and move."""
    corner = M.block_places(st, "single")[0]
    free = [f for f in M.free(st) if sum(a * b for a, b in zip(corner, M.NORMAL[f])) == 1]
    assert free == M.free(st), "a side turns that doesn't meet at the single corner"
    return free


def shape(st):
    """The loop of the page, quarter by quarter."""
    before, n = None, 0
    while not ready(st):
        side = [f for f in ORDER if f in free_sides(st) and f != before][0]
        for quarter in range(4):
            st, n = M.move(st, side + WAY[side]), n + 1
            if ready(st) or quarter < 3 and len(free_sides(st)) > 1:
                break
        before = side
        assert n < 300, "the loop doesn't end"
    return st, n


_, states, _ = M.shape_graph()
ns = []
for st in states:
    end, n = shape(st)
    assert M.shape(end) == M.shape(M.SOLVED)
    ns.append(n)
print(f"ok  step 1 from all {len(ns)} shapes: {sum(ns) / len(ns):.1f} quarter turns on average, {max(ns)} at most")
assert max(ns) == int(re.search(r"never more than (\d+)\.</p>", HTML)[1])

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
    for s, first, second, gate in (("2", M.WGR, M.WGO, M.YGR), ("3", M.YGO, M.YBR, M.YBO)):
        if lies[first] == first and lies[second] == second:
            continue
        lies, a = bring(lies, first, second, s + "a")
        lies, b = bring(lies, second, gate, s + "b")
        assert lies[first] == second
        lies, n = play(lies, TOGETHER[s + "c"]), n + a + b + len(TOGETHER[s + "c"].split())
        assert lies[first] == first and lies[second] == second and (s == "2" or lies[M.WGR] == M.WGR and lies[M.WGO] == M.WGO)
    lies, a = bring(lies, M.YGR, M.YGR, "4")
    return lies, n + a


def advanced(lies):
    n = 0
    for k in range(1, 6):
        lies, a = bring(lies, PAIR_OF[f"A{k}"], PAIR_OF[f"A{k}"], f"A{k}")
        n += a
    return lies, n


for name, way in (("steps 2 to 4", beginner), ("the advanced way", advanced)):
    ns = []
    for perm in itertools.permutations(M.PAIRS):
        if sum(a > b for a, b in itertools.combinations(perm, 2)) % 2 == 0:
            end, n = way(dict(zip(M.PAIRS, perm)))
            assert all(a == b for a, b in end.items())
            ns.append(n)
    print(f"ok  {name} from all {len(ns)} exchanges: {sum(ns) / len(ns):.1f} turns on average, {max(ns)} at most")
