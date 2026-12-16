"""Computer model for the Void Cube Pyraminx page.

The puzzle is a tetrahedron. Each of its 4 faces has a centre (with a hole)
and each of its 6 edges has an edge piece: a long strip along the edge, with
one sticker on each of the two faces beside it. A turn takes one face (its
centre and its 3 edges) and turns it 120 deg (a third of a turn). The centres
turn in place but never move, so they set each face's colour.

Holding it: yellow face down (D), one face towards you (F), the top is a tip.
The two back faces are R (back right) and L (back left).

Vertices: T top tip, A front left, B front right, C back.
Faces: F = TAB, R = TBC, L = TAC, D = ABC.
Edges are named by their two faces: FL (T-A), FR (T-B), RL (T-C, the back
top edge), FD (A-B), RD (B-C), LD (A-C).

Notation (the leaflet's): F R L (and D) turn that face 120 deg clockwise,
seen from outside the face; ' = the other way.

Colours (the leaflet's): F green, R blue, L red, D yellow.

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""
import itertools
import math

SQ = math.sqrt
R0 = 2 * SQ(2) / 3
VERT = {"T": (0.0, 1.0, 0.0),
        "A": (-R0 * SQ(3) / 2, -1 / 3, R0 / 2),
        "B": (R0 * SQ(3) / 2, -1 / 3, R0 / 2),
        "C": (0.0, -1 / 3, -R0)}
FACES = {"F": "TAB", "R": "TBC", "L": "TAC", "D": "ABC"}
OPP = {f: next(v for v in "TABC" if v not in s) for f, s in FACES.items()}
COLOUR = {"F": "green", "R": "blue", "L": "red", "D": "yellow"}


def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def normal(f):
    """Outward unit normal of face f."""
    v = VERT[OPP[f]]
    n = sub((0, 0, 0), v)
    k = SQ(dot(n, n))
    return tuple(x / k for x in n)


def face_of(vs):
    return next(f for f, s in FACES.items() if set(s) == set(vs))


def edge_name(e):
    """Name of the edge between vertex pair e: its two faces, F/R/L before D, F before R before L."""
    fs = [f for f, s in FACES.items() if set(e) <= set(s)]
    return "".join(sorted(fs, key="FRLD".index))


EDGES = [edge_name(e) for e in itertools.combinations("TABC", 2)]
EDGE_VERTS = {edge_name(e): frozenset(e) for e in itertools.combinations("TABC", 2)}
TOP = ["FL", "FR", "RL"]
BOTTOM = ["FD", "RD", "LD"]


def cw_cycle(f):
    """The face's 3 vertices in clockwise order, seen from outside: each goes to the next under f."""
    n = normal(f)
    vs = list(FACES[f])
    c = tuple(sum(VERT[v][i] for v in vs) / 3 for i in range(3))
    u = sub(VERT[vs[0]], c)
    w = cross(n, u)
    ang = lambda v: math.atan2(dot(sub(VERT[v], c), w), dot(sub(VERT[v], c), u))
    ccw = sorted(vs, key=ang)
    return ccw[::-1]


VMAP = {}
for _f in FACES:
    _c = cw_cycle(_f)
    VMAP[_f] = {_c[i]: _c[(i + 1) % 3] for i in range(3)}
    VMAP[_f][OPP[_f]] = OPP[_f]

SLOTS = [(e, f) for e in EDGES for f in e]                   # sticker slots: (edge, face)
SOLVED = {s: s[1] for s in SLOTS}                            # slot -> home face of the sticker there


def move(st, name):
    f = name[0]
    n = {"": 1, "'": 2}[name[1:]]
    m = VMAP[f]
    for _ in range(n):
        new = {}
        for (e, g), col in st.items():
            if f in e:
                e2 = edge_name({m[v] for v in EDGE_VERTS[e]})
                g2 = face_of([m[v] for v in FACES[g]])
                new[(e2, g2)] = col
            else:
                new[(e, g)] = col
        st = new
    return st


def run(seq, st=None):
    st = dict(SOLVED) if st is None else dict(st)
    for mv in seq.split():
        st = move(st, mv)
    return st


def inverse(seq):
    return " ".join(m[0] if m.endswith("'") else m + "'" for m in reversed(seq.split()))


# Turning the whole puzzle about the vertical axis (yellow stays down) so that the
# left face comes to the front. Every piece moves with it, and so do the centres, so
# a sticker's colour is renamed after the face its centre is now on.
WHOLE = {"T": "T", "A": "B", "C": "A", "B": "C"}


def turn_whole(st):
    m = WHOLE
    fm = {f: face_of([m[v] for v in FACES[f]]) for f in FACES}
    assert fm["L"] == "F"
    return {(edge_name({m[v] for v in EDGE_VERTS[e]}), fm[g]): fm[c] for (e, g), c in st.items()}


def piece_at(st, e):
    """The home edge of the piece in slot e, and whether it is flipped."""
    cols = {g: st[(e, g)] for g in e}
    home = "".join(sorted(cols.values(), key="FRLD".index))
    ok = all(cols[g] == g for g in e)
    return home, (not ok and home == e)


def solved_edges(st):
    return [e for e in EDGES if all(st[(e, g)] == g for g in e)]


def changed(a, b):
    """Edges whose stickers differ between states a and b."""
    return sorted({e for (e, g) in SLOTS if a[(e, g)] != b[(e, g)]})


# ---------------------------------------------------------------- the page's sequences

ALG_STEP1_RIGHT = "F"           # leaflet Step 1 case 2: edge on the front's right side
ALG_STEP1_LEFT = "F'"           # leaflet Step 1 case 1: edge on the front's left side
ALG1 = "F' L F L'"              # leaflet Algorithm 1
ALG2 = "F R' F' R"              # leaflet Algorithm 2
ALG3 = "L' R L R' F R' F' R"    # leaflet Algorithm 3

CHECKS = []


def check(name):
    def deco(fn):
        CHECKS.append((name, fn))
        return fn
    return deco


@check("every turn done 3 times is no turn")
def _():
    for f in FACES:
        assert run(f"{f} {f} {f}") == SOLVED
        assert run(f"{f} {f}'") == SOLVED


@check("turning the whole puzzle 3 times is no change; it keeps a solved puzzle solved")
def _():
    st = run("F R L' D F'")
    assert turn_whole(turn_whole(turn_whole(st))) == st
    assert turn_whole(SOLVED) == SOLVED


@check("notation: F clockwise moves the front-right edge to the front-bottom (leaflet's arrow)")
def _():
    st = run("F")
    assert piece_at(st, "FD")[0] == "FR"
    # R: the front-right edge goes up towards the top tip, so it ends at the back top edge
    st = run("R")
    assert piece_at(st, "RL")[0] == "FR"
    # L: the front-left edge goes down, to the left bottom edge
    st = run("L")
    assert piece_at(st, "LD")[0] == "FL"


@check("Step 1 (leaflet cases): F' and F put the front edge into the bottom")
def _():
    # Case 2: the green-yellow edge sits at the front's right side, green on the front. F solves it.
    st = run(inverse(ALG_STEP1_RIGHT))
    assert piece_at(st, "FR")[0] == "FD" and st[("FR", "F")] == "F"
    assert run(ALG_STEP1_RIGHT, st) == SOLVED
    # Case 1: on the front's left side, green on the front. F' solves it.
    st = run(inverse(ALG_STEP1_LEFT))
    assert piece_at(st, "FL")[0] == "FD" and st[("FL", "F")] == "F"
    assert run(ALG_STEP1_LEFT, st) == SOLVED


def step1_table():
    """For each spot of the next yellow edge (the front one), the shortest moves that put it in
    place without breaking the yellow edges already done. Returns {(done, spot, flip): seq}."""
    out = {}
    moves = [f + s for f in "FRLD" for s in ("", "'")]
    for done in ([], ["RD"], ["RD", "LD"]):
        want = ["FD"] + done
        start = {p: p for p in want}                       # piece -> (slot, which of its faces is where)
        # track only the pieces in `want`: map piece -> {its face: slot face}
        def key(trk): return tuple(sorted((p, tuple(sorted(d.items()))) for p, d in trk.items()))
        solved = {p: {g: (p, g) for g in p} for p in want}
        # BFS backwards from solved over tracked pieces
        frontier, seen = [solved], {key(solved): ""}
        while frontier:
            nxt = []
            for trk in frontier:
                for mv in moves:
                    t2 = {}
                    for p, d in trk.items():
                        st = {(e, g): None for (e, g) in SLOTS}
                        t2[p] = {}
                        for h, (e, g) in d.items():
                            probe = {s: None for s in SLOTS}
                            probe[(e, g)] = "x"
                            probe = move(probe, mv)
                            t2[p][h] = next(s for s, v in probe.items() if v == "x")
                    k = key(t2)
                    if k not in seen:
                        seen[k] = (seen[key(trk)] + " " + mv).strip()
                        nxt.append(t2)
            frontier = nxt
        for k, seq in seen.items():
            d = dict(k)
            if any(dict(d[p]) != {g: (p, g) for g in p} for p in done):
                continue
            where = dict(d["FD"])
            slot = where["F"][0]
            green_face = where["F"][1]
            out[(tuple(done), slot, green_face)] = inverse(seq) if seq else ""
    return out


# Step 1 on the page: the yellow edge whose other colour is in front. Where it is, which face
# shows the front colour -> the moves. These keep the other two yellow edges.
STEP1 = {
    ("FR", "F"): "F",            # case 1: front-right side, front colour on the front
    ("FL", "F"): "F'",           # case 2: front-left side, front colour on the front
    ("FR", "R"): "D R' D'",      # case 3: front-right side, yellow on the front
    ("FL", "L"): "D' L D",       # case 4: front-left side, yellow on the front
    ("RL", "L"): "R' F R",       # case 5: back top edge, front colour on the left face
    ("RL", "R"): "L F' L'",      # case 6: back top edge, front colour on the right face
}
# Draft (Boaz, 2026-12-16): one rule for all six. Find the face showing the front colour.
# Front: turn it so the edge drops in. A side: turn D so the front's bottom spot moves under
# that side, turn the side so the edge drops in, turn D back.
STEP1_RULE = {
    ("FR", "F"): "F",
    ("FL", "F"): "F'",
    ("FR", "R"): "D R' D'",
    ("FL", "L"): "D' L D",
    ("RL", "L"): "D' L' D",
    ("RL", "R"): "D R D'",
}
KICK = "F"                       # an edge in a wrong bottom spot (or flipped): hold that spot in front, F


def hold(st, k):
    for _ in range(k % 3):
        st = turn_whole(st)
    return st


def where(st, piece):
    """Slot of `piece`, and the face showing the sticker of its first face."""
    for e in EDGES:
        if piece_at(st, e)[0] == piece:
            return e, next(g for g in e if st[(e, g)] == piece[0])


def solve_step1(st, log=None, table=None):
    """The page's Step 1. Yellow edges in the order front, left, right (any order works)."""
    for k in range(3):
        st = hold(st, 1)                                   # next side to the front
        if "FD" in solved_edges(st):
            continue
        e, g = where(st, "FD")
        if e in BOTTOM:                                    # wrong bottom spot, or flipped in place
            n = {"FD": 0, "LD": 1, "RD": 2}[e]             # turns that bring that spot to the front
            st = hold(run(KICK, hold(st, n)), 3 - n)
            if log is not None: log.append(KICK)
            e, g = where(st, "FD")
        seq = (table or STEP1)[(e, g)]
        st = run(seq, st)
        if log is not None: log.append(seq)
        assert "FD" in solved_edges(st)
    assert all(b in solved_edges(st) for b in BOTTOM)
    return st


def solve_step2(st, log=None):
    """The page's Step 2: every top edge to its place (flipped or not). Any side in front."""
    if any(piece_at(st, e)[0] == e for e in TOP):
        return st                                          # one in place: the others are too
    p = piece_at(st, "FR")[0]                              # the front-right edge: where does it go?
    assert p in ("FL", "RL")
    seq = ALG1 if p == "FL" else ALG2
    st = run(seq, st)
    if log is not None: log.append(seq)
    assert all(piece_at(st, e)[0] == e for e in TOP)
    return st


def solve_step3(st, log=None):
    """The page's Step 3: flip the last two edges."""
    if len(solved_edges(st)) == 6:
        return st
    for k in range(3):
        if "RL" in solved_edges(st) and "FL" not in solved_edges(st):
            st = run(ALG3, st)
            if log is not None: log.append(ALG3)
            break
        st = hold(st, 1)
    assert len(solved_edges(st)) == 6
    return st


@check("Step 1's cases are the shortest that keep both other yellow edges (search on the model)")
def _():
    t = step1_table()
    for (e, g), seq in STEP1.items():
        assert len(seq.split()) == len(t[(("RD", "LD"), e, g)].split())
        st = run(inverse(seq))
        assert where(st, "FD") == (e, g)
        assert len(solved_edges(run(seq, st))) == 6


@check("Step 1 rule (draft): each case is 'set up D, drop with the face showing the front colour, undo D'")
def _():
    for (e, g), seq in STEP1_RULE.items():
        mv = seq.split()
        if g == "F":
            assert mv in (["F"], ["F'"])
        else:
            assert mv[1][0] == g and mv[0] == {"R": "D", "L": "D'"}[g] and mv[2] == inverse(mv[0])
            # the setup brings the front's bottom spot under face g
            probe = run(mv[0])
            assert where(probe, "FD")[0] == g + "D"
        st = run(inverse(STEP1[(e, g)]))                   # same start as the page's case
        assert where(st, "FD") == (e, g)
        after = run(seq, st)
        assert all(b in solved_edges(after) for b in BOTTOM)  # the other yellow edges come back too


@check("Step 1 rule (draft) solves Step 1 on 3000 random scrambles")
def _():
    import random
    rng = random.Random(7)
    for _ in range(3000):
        st = run(" ".join(rng.choice("FRLD") + rng.choice(["", "'"]) for _ in range(25)))
        solve_step1(st, table=STEP1_RULE)


@check("Algorithm 1 and 2: the top edges go round, opposite ways; the yellow layer comes back")
def _():
    for a in (ALG1, ALG2):
        st = run(a)
        assert all(b in solved_edges(st) for b in BOTTOM)
        assert changed(SOLVED, st) == sorted(TOP)
    assert piece_at(run(ALG1), "FL")[0] == "FR"        # ALG1 takes the front-right edge to the front-left
    assert piece_at(run(ALG2), "RL")[0] == "FR"        # ALG2 takes the front-right edge to the back


@check("Algorithm 3 flips the two front top edges and nothing else")
def _():
    st = run(ALG3)
    assert changed(SOLVED, st) == ["FL", "FR"]
    assert piece_at(st, "FL") == ("FL", True) and piece_at(st, "FR") == ("FR", True)


def last_layer_states():
    """Every state with the yellow layer solved that turns can reach."""
    seen, frontier = {}, [SOLVED]
    key = lambda st: tuple(sorted(st.items()))
    seen[key(SOLVED)] = SOLVED
    while frontier:
        nxt = []
        for st in frontier:
            for a in (ALG1, ALG2, ALG3):
                for k in range(3):
                    s2 = hold(run(a, hold(st, k)), 3 - k)
                    if key(s2) not in seen:
                        seen[key(s2)] = s2
                        nxt.append(s2)
        frontier = nxt
    return list(seen.values())


@check("Step 2: if one top edge is in its place, all three are")
def _():
    for st in last_layer_states():
        n = sum(piece_at(st, e)[0] == e for e in TOP)
        assert n in (0, 3)


@check("Step 3: with the top edges in place, 0 or 2 of them are flipped, never 1 or 3")
def _():
    seen = set()
    for st in last_layer_states():
        st = solve_step2(st)
        n = sum(piece_at(st, e)[1] for e in TOP)
        seen.add(n)
    assert seen == {0, 2}


@check("Step 1: the kick F lifts a bottom edge to the front's left side; the flipped one becomes case 4")
def _():
    st = run(KICK)
    assert piece_at(st, "FL")[0] == "FD"
    flipped = run("F'", run(inverse("D' L D")))
    assert where(flipped, "FD") == ("FD", "D")
    assert where(run(KICK, flipped), "FD") == ("FL", "L") and STEP1[("FL", "L")] == "D' L D"


@check("Steps 2 and 3 solve all 12 last-layer cases (3 edges: 3 placings x 4 flips)")
def _():
    sts = last_layer_states()
    assert len(sts) == 12
    for st in sts:
        for k in range(3):
            solve_step3(solve_step2(hold(st, k)))


@check("the whole method solves 3000 random scrambles")
def _():
    import random
    rnd = random.Random(1)
    moves = [f + s for f in "FRLD" for s in ("", "'")]
    used = set()
    for _ in range(3000):
        st = run(" ".join(rnd.choice(moves) for _ in range(25)))
        log = []
        st = solve_step3(solve_step2(solve_step1(st, log), log), log)
        assert len(solved_edges(st)) == 6
        used |= set(log)
    assert used == set(STEP1.values()) | {KICK, ALG1, ALG2, ALG3}


if __name__ == "__main__":
    for name, fn in CHECKS:
        fn()
        print("ok  ", name)
    print("all checks pass")
