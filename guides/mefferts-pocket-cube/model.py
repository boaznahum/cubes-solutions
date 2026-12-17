"""Model of Meffert's Pocket Cube (designed by Justin Eplett).

The puzzle is a 3x3x3 mechanism with pieces glued ("bandaged") into
bigger blocks, and the turning centre is off the cube's centre.

Pieces, as 3x3x3 cubies at slots (x, y, z), each -1, 0 or 1.
x points right, y up, z to the front. Hold the puzzle with the small
pieces (the "pocket") at the top-front-right corner: they are the
cubies with every coordinate 0 or 1. The slot -1 layers are twice as
thick as the others, so every other cubie belongs to one of 7 big
purple blocks, each a 2x2x2 cube. Cubies are glued into one block when
they have -1 in the same coordinates.

The turning centre is the 3x3x3 core, at slot (0, 0, 0). Every turn
rotates a layer of slots about an axis through the core. A turn is
possible only if no block sits across its cut.

Notation (as the Pocket Cube solution guide uses it): R turns the part to the right of
the cube's middle cut, clockwise as seen from the right; L the left
part, clockwise as seen from the left; and so on for U, D, F, B.
x, y and z turn the whole puzzle like R, U and F. The "middle cut" is
the middle of the cube as it is held, so after a whole-puzzle turn the
cut moves with it.

Assumptions (see README.md): the mechanism is a 3x3x3 whose turns all
go through the core; the pocket stickers are yellow on top, green in
front and blue on the right; Meffert's logo and Justin's signature sit
on the top face, logo diagonal to the pocket, signature to its left.

Run: python3 model.py   (checks every sequence on the page)
"""
import itertools
import random

SLOTS = [(x, y, z) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1)]
I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def mat_mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3))
                 for i in range(3))


def apply(m, v):
    return tuple(sum(m[i][k] * v[k] for k in range(3)) for i in range(3))


# +90 degrees about +x, +y, +z (right-hand rule)
ROT = [((1, 0, 0), (0, 0, -1), (0, 1, 0)),
       ((0, 0, 1), (0, 1, 0), (-1, 0, 0)),
       ((0, -1, 0), (1, 0, 0), (0, 0, 1))]


def power(m, k):
    r = I3
    for _ in range(k % 4):
        r = mat_mul(m, r)
    return r


def block_of(home):
    """Glue group of a cubie: which coordinates are -1. Pocket cubies are alone."""
    key = tuple(c == -1 for c in home)
    return ('small', home) if not any(key) else ('big',) + key


BLOCKS = {}
for h in SLOTS:
    BLOCKS.setdefault(block_of(h), []).append(h)
BIG = [k for k in BLOCKS if k[0] == 'big']
POCKET = [h for h in SLOTS if min(h) >= 0]

COLOUR = {0: 'B', 1: 'Y', 2: 'G'}   # blue right, yellow top, green front
LOGO = ((-1, 1, -1), (0, 1, 0))     # cubie and face of Meffert's logo
SIGN = ((-1, 1, 1), (0, 1, 0))      # cubie and face of Justin's signature


class State:
    """pos[home] = slot, rot[home] = rotation matrix; centre = cube centre."""

    def __init__(self):
        self.pos = {h: h for h in SLOTS}
        self.rot = {h: I3 for h in SLOTS}
        self.centre = (-0.5, -0.5, -0.5)

    def copy(self):
        s = State.__new__(State)
        s.pos = dict(self.pos)
        s.rot = dict(self.rot)
        s.centre = self.centre
        return s

    def key(self):
        return (tuple(sorted(self.pos.items())), tuple(sorted(self.rot.items())), self.centre)

    # --- the cut test ---------------------------------------------------
    def free(self, axis, cut):
        """True if no block straddles the plane axis = cut (cut is +-0.5)."""
        for k, cubies in BLOCKS.items():
            sides = {self.pos[h][axis] > cut for h in cubies}
            if len(sides) > 1:
                return False
        return True

    def turn_layers(self, axis, pred, m):
        for h in SLOTS:
            if pred(self.pos[h][axis]):
                self.pos[h] = apply(m, self.pos[h])
                self.rot[h] = mat_mul(m, self.rot[h])


FACES = {'R': (0, 1), 'L': (0, -1), 'U': (1, 1), 'D': (1, -1), 'F': (2, 1), 'B': (2, -1)}


class Blocked(Exception):
    pass


def parse(seq):
    out = []
    for tok in seq.replace('(', ' ').replace(')', ' ').replace('’', "'").split():
        f, rest = tok[0], tok[1:]
        n = {'': 1, "'": 3, '2': 2, "2'": 2}[rest]
        out.append((f, n))
    return out


def do(state, seq):
    """Apply a sequence; raises Blocked if a turn cuts through a block."""
    for f, n in parse(seq):
        move(state, f, n)
    return state


def move(s, f, n=1):
    if f in 'xyz':
        a = 'xyz'.index(f)
        m = power(ROT[a], -n)          # like R, U, F: clockwise = -90 deg
        s.turn_layers(a, lambda c: True, m)
        s.centre = apply(m, s.centre)
        return
    a, side = FACES[f]
    cut = s.centre[a]
    if not s.free(a, cut):
        raise Blocked(f)
    m = power(ROT[a], -n * side)       # clockwise seen from that side
    s.turn_layers(a, (lambda c: c > cut) if side > 0 else (lambda c: c < cut), m)


def solved():
    return State()


def colours(s):
    """Visible coloured stickers: {(slot, facing direction): colour}."""
    out = {}
    for h in POCKET:
        for a in range(3):
            if h[a] == 1:
                d = tuple(1 if i == a else 0 for i in range(3))
                out[(s.pos[h], apply(s.rot[h], d))] = COLOUR[a]
    for name, (h, d) in (('logo', LOGO), ('sign', SIGN)):
        out[(s.pos[h], apply(s.rot[h], d))] = name
    return out


def shape(s):
    """Which slots each big block fills (blocks look alike except the logos)."""
    return sorted(tuple(sorted(s.pos[h] for h in c)) for k, c in BLOCKS.items() if k in BIG)


SOLVED_SHAPE = shape(solved())


def cube_shape(s):
    return shape(s) == SOLVED_SHAPE and s.centre == (-0.5, -0.5, -0.5)


def looks_solved(s):
    return cube_shape(s) and colours(s) == colours(solved())




def inverse(seq):
    return ' '.join(f + {1: "'", 2: '2', 3: ''}[n] for f, n in reversed(parse(seq)))


def applied(s, seq):
    t = s.copy()
    do(t, seq)
    return t


# ---------------------------------------------------------------- the page's sequences
A1_FIRST = "R U' R' U' R U R' U' R' U"
ALG1 = A1_FIRST + " y R' F R2 F' R2 U' R U R' z"
ALG2 = "F R' F' D R' D R' D2 F' D F' D R' F' R"
ALG3 = ' '.join([A1_FIRST] * 3)
CASES = {   # Step 1 table: (left hand, right hand)
    1: ("L' U' L U L' U' L' U L U' L' U' L", "R U R' U' R U R U' R' U R U R'"),
    2: ("L U L'", "R' U' R"),
    3: ("L U' L' x'", "R' U R x'"),        # leads to Case 1
    4: ("L' F L2 U L' U' L", "R F' R2 U' R U R'"),
    5: ("L F' L' F L' U' L", "R' F R F' R U R'"),
}
AUF = ['', 'U', 'U2', "U'"]
TURN3 = ("x y", "y' x'")   # whole puzzle about the pocket's corner, pocket stays put

# ---------------------------------------------------------------- shapes
R24 = []
for _a in ['', 'x', 'x2', "x'", 'z', "z'"]:
    for _b in ['', 'y', 'y2', "y'"]:
        _m = applied(solved(), _a + ' ' + _b).rot[(1, 1, 1)]
        if _m not in R24:
            R24.append(_m)
assert len(R24) == 24


def canon(sh):
    """A shape as seen by a person: the same however the puzzle is held."""
    return min(tuple(sorted(tuple(sorted(apply(r, p) for p in b)) for b in sh)) for r in R24)


CUBE = canon(SOLVED_SHAPE)


def is_cube(s):
    return canon(shape(s)) == CUBE


def block_centre(slots):
    """Centre of a big (2x2x2) block in space, from the slots it fills."""
    c = []
    for a in range(3):
        vals = frozenset(p[a] for p in slots)
        c.append({frozenset({-1, 0}): -0.5, frozenset({0, 1}): 0.5,
                  frozenset({1}): 1.5, frozenset({-1}): -1.5}[vals])
    return tuple(c)


def rotated(s, r):
    t = s.copy()
    for h in SLOTS:
        t.pos[h] = apply(r, t.pos[h])
        t.rot[h] = mat_mul(r, t.rot[h])
    t.centre = apply(r, t.centre)
    return t


def bottom_layer_frames(s):
    """All ways to hold s with four big blocks as a flat bottom layer.
    The middle cuts are then the cuts of that layer."""
    out = []
    for r in R24:
        t = rotated(s, r)
        cs = [block_centre(b) for b in shape(t)]
        low = min(c[1] for c in cs)
        g = [c for c in cs if c[1] == low]
        for c0 in g:
            sq = {(c0[0] + dx, c0[2] + dz) for dx in (0, 2) for dz in (0, 2)}
            if sq <= {(c[0], c[2]) for c in g}:
                t2 = t.copy()
                t2.centre = (c0[0] + 1, low + 1, c0[2] + 1)
                out.append(t2)
    return out


def core_turns(s):
    """Every possible turn (by quarter turns of the layer away from the core)."""
    for a in range(3):
        for cut, val in ((-0.5, -1), (0.5, 1)):
            if s.free(a, cut):
                for n in (1, 2, 3):
                    t = s.copy()
                    t.turn_layers(a, lambda c, v=val: c == v, power(ROT[a], n))
                    yield t


def all_shapes():
    rep = {tuple(SOLVED_SHAPE): solved()}
    todo = [solved()]
    while todo:
        s = todo.pop()
        for t in core_turns(s):
            k = tuple(shape(t))
            if k not in rep:
                rep[k] = t
                todo.append(t)
    return rep


def table_moves(s):
    """(case, hand, top turn, shape after) for every table entry that fits s."""
    out = []
    for t in bottom_layer_frames(s):
        for auf in AUF:
            for case, pair in CASES.items():
                for hand, alg in zip('LR', pair):
                    try:
                        u = applied(t, auf + ' ' + alg)
                    except Blocked:
                        continue
                    out.append((case, hand, auf, canon(shape(u))))
    return out


def case_start(case, hand):
    """A shape where the table entry fits as drawn (no top turn first), held
    with its bottom layer down and the case's cut as the middle cut."""
    alg = CASES[case]['LR'.index(hand)]
    if case == 3:
        nxt = case_start(1, hand)
        cand = [applied(nxt, inverse(alg))]
    else:
        cand = []
        for r in R24:
            try:
                cand.append(applied(rotated(solved(), r), inverse(alg)))
            except Blocked:
                pass
    for s in cand:
        for t in bottom_layer_frames(s):
            if t.centre == s.centre and t.pos == s.pos:
                return s
    raise AssertionError((case, hand))


def picture_shapes():
    """{shape as seen: [(case, hand, top turn)]} for the drawn case pictures."""
    pics = {}
    for case in CASES:
        for hand in 'LR':
            s = case_start(case, hand)
            for auf in AUF:
                try:
                    t = applied(s, inverse(auf)) if auf else s
                except Blocked:
                    continue
                pics.setdefault(canon(shape(t)), []).append((case, hand, auf))
    return pics


def sub_cases(case, hand):
    """[(top turn, start)] : the case's shape with the top half turned the other
    way first, so that the top turn brings it to the drawn case. Top turn ''
    is the drawn case itself. Case 0 is the cube with only the top turned."""
    out = []
    for auf in AUF:
        if case == 0:
            if not auf:
                continue
            base = solved()
        else:
            base = case_start(case, hand)
        try:
            s = applied(base, inverse(auf)) if auf else base
        except Blocked:
            continue
        out.append((auf, s))
    return out


def check_sub_cases():
    """Every sub-case picture is solved by its top turn and its case's moves,
    and the sub-cases are exactly the 42 flat-layer shapes."""
    shapes = set()
    case1 = {canon(shape(case_start(1, h))) for h in 'LR'}
    for case in [0] + list(CASES):
        for hand in ('LR' if case else 'L'):
            alg = CASES[case]['LR'.index(hand)] if case else ''
            for auf, s in sub_cases(case, hand):
                assert bottom_layer_frames(s)
                u = applied(s, (auf + ' ' + alg).strip())
                if case == 3:
                    assert canon(shape(u)) in case1
                else:
                    assert is_cube(u)
                shapes.add(canon(shape(s)))
    assert len(shapes) == 42, len(shapes)
    return len(shapes)


# ---------------------------------------------------------------- checks
def check_algorithms():
    s = solved()
    a1 = applied(s, ALG1)
    assert cube_shape(a1)
    moved = {k for k in BIG if any(a1.pos[h] != h for h in BLOCKS[k])}
    # the big blocks diagonal to the pocket on F and U swap
    assert moved == {('big', True, True, False), ('big', True, False, True)}, moved
    sw = {k: sorted(a1.pos[h] for h in BLOCKS[k]) for k in moved}
    assert sw[('big', True, True, False)] == sorted(BLOCKS[('big', True, False, True)])
    # Algorithm 1 twice: only the small corner turns (clockwise), logo back
    a11 = applied(s, ALG1 + ' ' + ALG1)
    c = colours(a11)
    vis = {k: v for k, v in c.items() if v != colours(s).get(k)}
    assert cube_shape(a11) and all(a11.pos[h] == h for h in SLOTS)
    corner = (1, 1, 1)
    assert set(k[0] for k in vis) == {corner}, vis
    # clockwise seen from the corner: top colour goes to the right face
    assert c[(corner, (1, 0, 0))] == 'Y' and c[(corner, (0, 0, 1))] == 'B' and c[(corner, (0, 1, 0))] == 'G'
    assert looks_solved(applied(s, ' '.join([ALG1] * 6)))
    # Algorithm 2: corner turns, the three small edges cycle
    a2 = applied(s, ALG2)
    assert cube_shape(a2) and colours(a2)[(('logo' and LOGO[0]), (0, 1, 0))] == 'logo'
    edges = [(0, 1, 1), (1, 0, 1), (1, 1, 0)]
    assert sorted(a2.pos[e] for e in edges) == sorted(edges) and all(a2.pos[e] != e for e in edges)
    assert a2.rot[corner] != I3 and a2.pos[corner] == corner
    assert looks_solved(applied(s, ' '.join([ALG2] * 3)))
    # Algorithm 3: the two small edges on the front face flip, nothing else shows
    a3 = applied(s, ALG3)
    diff = {k[0] for k, v in colours(a3).items() if colours(s).get(k) != v}
    assert cube_shape(a3) and diff == {(0, 1, 1), (1, 0, 1)}, diff
    assert all(a3.pos[e] == e for e in edges)


def cube_states():
    """Every position in cube shape (colours and logos), from a full search."""
    from collections import deque
    def vkey(s):
        return (tuple(shape(s)), tuple(sorted(colours(s).items())))
    seen = {vkey(solved()): solved()}
    q = deque([solved()])
    while q:
        s = q.popleft()
        for t in core_turns(s):
            k = vkey(t)
            if k not in seen:
                seen[k] = t
                q.append(t)
    return seen, [s for s in seen.values() if shape(s) == SOLVED_SHAPE]


def logo_home(s):
    return colours(s).get((LOGO[0], LOGO[1])) == 'logo'


def logo_face(s):
    """Which face of the puzzle the logo is on: 'U', 'F' or 'R'."""
    (slot, d), = [k for k, v in colours(s).items() if v == 'logo']
    return {(0, 1, 0): 'U', (0, 0, 1): 'F', (1, 0, 0): 'R'}[d]


STEP2 = {'U': '', 'F': ALG1, 'R': "y' x' " + ALG1 + " x y"}   # the page's rule

CORNER = (1, 1, 1)
EDGES = {'UF': (0, 1, 1), 'FR': (1, 0, 1), 'UR': (1, 1, 0)}
CENTRES = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]


def faces_of(p):
    return [tuple(1 if i == a else 0 for i in range(3)) for a in range(3) if p[a] == 1]


def corner_matches_edges(s):
    """Step 3 goal: some small edge shows the corner's colours on both its faces."""
    c = colours(s)
    return any(all(c.get((e, d)) == c.get((CORNER, d)) for d in faces_of(e)) for e in EDGES.values())


def corner_matches_centres(s):
    """Step 4 goal: on each face, the small corner has the centre's colour."""
    c = colours(s)
    return all(c.get((CORNER, d)) == c.get((d, d)) for d in faces_of(CORNER))


def flipped(s):
    c = colours(s)
    return sorted(n for n, e in EDGES.items() if any(c.get((e, d)) != c.get((d, d)) for d in faces_of(e)))


STEP5 = {(): '', ('FR', 'UF'): ALG3,
         ('UF', 'UR'): "y' x' " + ALG3 + " x y",     # top pair: top face to the front
         ('FR', 'UR'): "x y " + ALG3 + " y' x'"}      # right pair: right face to the front


def check_method():
    """Follow the page's rules from every cube-shape position."""
    seen, cubes = cube_states()
    assert len(cubes) == 108, len(cubes)
    count = {}
    for s in cubes:
        t = applied(s, STEP2[logo_face(s)]) if STEP2[logo_face(s)] else s
        assert cube_shape(t) and logo_home(t)
        n3 = 0
        while not corner_matches_edges(t):
            t = applied(t, ALG1 + ' ' + ALG1)
            n3 += 1
        n4 = 0
        # the page's Step 4 pictures: yellow of the corner on top = done,
        # on the right = Algorithm 2 once, on the front = twice
        yellow = [d for d in faces_of(CORNER) if colours(t)[(CORNER, d)] == 'Y'][0]
        want4 = {(0, 1, 0): 0, (1, 0, 0): 1, (0, 0, 1): 2}[yellow]
        while not corner_matches_centres(t):
            t = applied(t, ALG2)
            n4 += 1
        assert corner_matches_edges(t) and logo_home(t)
        f = tuple(flipped(t))
        assert f in STEP5, f
        if STEP5[f]:
            t = applied(t, STEP5[f])
        assert looks_solved(t)
        assert n3 <= 2 and n4 <= 2
        assert n4 == want4, (n4, yellow)
        count[(n3, n4, f)] = count.get((n3, n4, f), 0) + 1
    return len(seen), len(cubes)


def check_table():
    """From every shape with a flat layer of four big blocks, the table gets
    to the cube shape in at most two entries (turning the top first if needed)."""
    rep = all_shapes()
    can = {}
    for k, s in rep.items():
        can.setdefault(canon(k), s)
    moves = {ck: table_moves(s) for ck, s in can.items() if bottom_layer_frames(s)}
    dist = {CUBE: 0}
    for lvl in (1, 2):
        for ck, lst in moves.items():
            if ck not in dist and any(dist.get(x[3]) == lvl - 1 for x in lst):
                dist[ck] = lvl
    assert set(moves) <= set(dist), len(set(moves) - set(dist))
    for case in CASES:
        for hand in 'LR':
            s = case_start(case, hand)
            t = applied(s, CASES[case]['LR'.index(hand)])
            if case == 3:
                assert canon(shape(t)) == canon(shape(case_start(1, hand)))
            else:
                assert cube_shape(t) or is_cube(t), (case, hand)
    # every flat-layer shape is one of the pictures (after a top turn),
    # or the cube with only its top half turned
    pics = picture_shapes()
    left = {ck for ck in moves if ck != CUBE and ck not in pics}
    for ck in left:
        assert any(not _blocked(t, a) and is_cube(applied(t, a))
                   for t in bottom_layer_frames(can[ck]) for a in AUF), ck
    assert len(left) == 3
    # the page's counts: 31 shapes are Cases 1, 2, 4, 5; 8 are Case 3
    kinds = [pics[ck][0][0] for ck in moves if ck in pics]
    assert sum(1 for c in kinds if c != 3) == 31 and sum(1 for c in kinds if c == 3) == 8, kinds
    # a flat layer of four big blocks is at most 6 turns from any shape
    flat = {k for k, s in rep.items() if bottom_layer_frames(s)}
    far, d = set(flat), 0
    while len(far) < len(rep):
        d += 1
        far |= {k for k, s in rep.items() if any(tuple(shape(t)) in far for t in core_turns(s))}
    assert d == 6, d
    # Case 3 leads to Case 1; Cases 1, 2, 4, 5 end in the cube shape (checked above)
    # each picture is one entry only, and Cases 1, 2, 4, 5 end in the cube shape
    assert all(len({x[0] for x in v}) == 1 for v in pics.values())
    return len(rep), len(moves) - 1, sum(1 for v in dist.values() if v == 1), sum(1 for v in dist.values() if v == 2)


def _blocked(s, seq):
    try:
        applied(s, seq)
        return False
    except Blocked:
        return True


def step_examples():
    """The example positions drawn for Steps 2-5: one scramble followed to the end,
    so the pictures tell one story. Built backwards from solved with the inverse
    algorithms; check_examples checks each is the case it is drawn as.
    Returns {step: [(case name, before, moves)]}; after = before + moves."""
    inv = inverse
    s5 = applied(solved(), ALG3)                         # Step 5: front pair flipped
    s4 = applied(s5, inv(ALG2))                          # Step 4 needs Algorithm 2 once
    s3 = applied(s4, inv(ALG1 + ' ' + ALG1))             # Step 3 needs Algorithm 1 twice, once
    ex = {}
    ex[2] = [('Logo on the front', applied(s3, inv(STEP2['F'])), STEP2['F']),
             ('Logo on the right', applied(s3, inv(STEP2['R'])), STEP2['R']),
             ('Logo on top', s3, '')]
    a2 = ALG1 + ' ' + ALG1
    ex[3] = [('Corner turned one way', s3, a2),
             ('Corner turned the other way', applied(s3, inv(a2)), a2 + ' ' + a2),
             ('Corner matches', s4, '')]
    ex[4] = [('Corner one turn off', s4, ALG2),
             ('Corner two turns off', applied(s4, inv(ALG2)), ALG2 + ' ' + ALG2),
             ('Corner matches the centres', s5, '')]
    ex[5] = [('Flipped edges on the front', s5, STEP5[('FR', 'UF')]),
             ('Flipped edges on top', applied(solved(), inv(STEP5[('UF', 'UR')])), STEP5[('UF', 'UR')]),
             ('Flipped edges on the right', applied(solved(), inv(STEP5[('FR', 'UR')])), STEP5[('FR', 'UR')]),
             ('No flipped edges', solved(), '')]
    return ex


def step3_done_examples():
    """Step 3 done, one example for each edge that can carry the match (the
    page's pictures A, B, C): {edge name: state}. Only that edge matches, the
    corner doesn't show the centre colours yet, and the logo is home. Found by
    a short search over the page's own algorithms from solved."""
    words = [ALG1 + ' ' + ALG1, ALG2, ALG3, STEP5[('UF', 'UR')], STEP5[('FR', 'UR')]]
    found, frontier = {}, [solved()]
    for _ in range(4):
        nxt = []
        for s in frontier:
            for w in words:
                t = applied(s, w)
                nxt.append(t)
                c = colours(t)
                m = [n for n, e in EDGES.items()
                     if all(c.get((e, d)) == c.get((CORNER, d)) for d in faces_of(e))]
                if len(m) == 1 and not corner_matches_centres(t) and logo_home(t):
                    found.setdefault(m[0], t)
        frontier = nxt
        if len(found) == 3:
            break
    assert len(found) == 3, found.keys()
    return found


def check_examples():
    """Each drawn example is the case it is named, and its moves reach that step's goal."""
    ex = step_examples()
    for name, b, m in ex[2]:
        assert cube_shape(b) and STEP2[logo_face(b)] == m and logo_home(applied(b, m)), name
    n = 0
    for name, b, m in ex[3]:
        k, t = 0, b
        while not corner_matches_edges(t):
            t, k = applied(t, ALG1 + ' ' + ALG1), k + 1
        assert logo_home(b) and m == ' '.join([ALG1 + ' ' + ALG1] * k), name
        assert not corner_matches_centres(applied(b, m)), name      # the goal is not the solved look
        n += 1
    # the page: Algorithm 1 twice moves the corner's front colour to the top,
    # right to front, top to right, and moves nothing else
    U, F, R = (0, 1, 0), (0, 0, 1), (1, 0, 0)
    for _, b, _ in ex[3]:
        a = applied(b, ALG1 + ' ' + ALG1)
        cb, ca = colours(b), colours(a)
        assert [ca[(CORNER, d)] for d in (U, F, R)] == [cb[(CORNER, d)] for d in (F, R, U)]
        assert all(ca[k] == cb[k] for k in cb if k[0] != CORNER)
    # Algorithm 2 turns the corner and its 3 edges together, a third of a turn
    # about the corner: top -> front, front -> right, right -> top; centres stay
    turn = {U: F, F: R, R: U}
    for _, b, _ in ex[4]:
        a = applied(b, ALG2)
        cb, ca = colours(b), colours(a)
        for p in [CORNER] + list(EDGES.values()):
            fp = faces_of(p)
            newp = tuple(max(turn[d][i] for d in fp) for i in range(3))   # where the piece goes
            for d in fp:
                assert ca[(newp, turn[d])] == cb[(p, d)]
        assert all(ca[(c, d)] == cb[(c, d)] for c in CENTRES for d in faces_of(c))
    # Algorithm 3 flips the top-front and front-right edges; nothing else moves
    for _, b, m in ex[5][:1]:
        a = applied(b, ALG3)
        cb, ca = colours(b), colours(a)
        for name5 in ('UF', 'FR'):
            e = EDGES[name5]
            d1, d2 = faces_of(e)
            assert ca[(e, d1)] == cb[(e, d2)] and ca[(e, d2)] == cb[(e, d1)]
        assert all(ca[k] == cb[k] for k in cb if k[0] not in (EDGES['UF'], EDGES['FR']))
    for name, b, m in ex[4]:
        k, t = 0, b
        while not corner_matches_centres(t):
            t, k = applied(t, ALG2), k + 1
        assert corner_matches_edges(b) and m == ' '.join([ALG2] * k), name
        assert flipped(applied(b, m)), name                          # edges still to flip in Step 5
        n += 1
    for name, b, m in ex[5]:
        assert corner_matches_centres(b) and STEP5[tuple(flipped(b))] == m, name
        assert looks_solved(applied(b, m)), name
        n += 1
    assert sorted(step3_done_examples()) == ['FR', 'UF', 'UR']    # Step 3 pictures A, B, C
    return n + len(ex[2])


def free_cuts(s):
    """How many cuts can turn (each turns the part away from the core)."""
    return sum(s.free(a, cut) for a in range(3) for cut in (-0.5, 0.5))


def check_layer_tips():
    """Step 1a tips: in most shapes only one cut can turn."""
    can = {}
    for k, s in all_shapes().items():
        can.setdefault(canon(k), s)
    one = sum(1 for s in can.values() if free_cuts(s) == 1)
    assert len(can) == 388 and one == 236 and 2 * one > len(can), (len(can), one)
    assert free_cuts(solved()) == 3
    return one, len(can)


CHECKS = [
    ('Algorithms 1, 2, 3 do what the page says', check_algorithms),
    ('Step 1 table: every flat-layer shape reaches the cube in <= 2 entries', check_table),
    ('Step 1a tips: most shapes have only one cut that can turn', check_layer_tips),
    ('Step 1 sub-cases: each picture is solved by its moves; together all 42 shapes', check_sub_cases),
    ('Steps 2-5: every drawn example is its case', check_examples),
    ('Steps 2-5 solve all 108 cube-shape positions, one choice each', check_method),
]

if __name__ == '__main__':
    for name, fn in CHECKS:
        r = fn()
        print('ok  ', name, '' if r is None else r)
