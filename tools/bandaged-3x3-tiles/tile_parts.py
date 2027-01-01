"""The parts of "white, orange, blue, last" (or white, blue, orange) as a hand does them: which shapes are done by turning only the sides that
don't spoil the arms made before, which are stuck, and one short sequence that frees them. The endings: ten shapes, do the three visible sides tell them apart?
python3 -B tools/bandaged-3x3-tiles/tile_parts.py"""
import contextlib
import io
import itertools
with contextlib.redirect_stdout(io.StringIO()):
    import human_step1 as H
T, M = H.T if hasattr(H, "T") else H.table, H.M
WHITE, BLUE, ORANGE = "white arm to red", "blue arm to yellow", "orange arm to green"
have = lambda *g: {s for s in T if all(T[s][n] for n in g)}


def reach(s, sides):
    out, line = {s}, [s]
    for x in line:
        for m, t in H.near[x]:
            if m[0] in sides and t not in out:
                out.add(t)
                line.append(t)
    return out


def view(st):
    """What an eye sees on top, front and right: the tiles, single corner and arms known by colour, the pairs only as long or small."""
    sees = lambda p: p[0] == 1 or p[1] == 1 or p[2] == 1
    out = []
    for b in M.BLOCKS:
        name = "pair" if b in M.PAIRS else b
        for f in "UFR":
            on = tuple(sorted(p for p in M.block_places(st, b) if sum(x * y for x, y in zip(p, M.NORMAL[f])) == 1))
            if on:
                out.append((f, on))
    return tuple(sorted(out))


def after(s, seq):
    for m in seq:
        s = dict(H.near[s]).get(m)
        if s is None:
            return None
    return s


MOVES = [f + q for f in "UFRB" for q in ("", "2", "'")]
SEQS = [c for n in (1, 2, 3, 4) for c in itertools.product(MOVES, repeat=n) if all(a[0] != b[0] for a, b in zip(c, c[1:]))]
for name, first, keep, sides in (("orange second", ORANGE, (WHITE,), "FRB"), ("blue third", BLUE, (WHITE, ORANGE), "F"), ("blue third, also green", BLUE, (WHITE, ORANGE), "FB"),
                                 ("blue second", BLUE, (WHITE,), "FRB"), ("orange third", ORANGE, (WHITE, BLUE), "R"), ("orange third, also green", ORANGE, (WHITE, BLUE), "RB")):
    start, want = have(*keep), have(first, *keep)
    good = {s for s in start if reach(s, sides) & want}
    stuck = start - good
    print(f"{name}: {len(start)} shapes, {len(start & want)} there, {len(good)} by turning only {sides}, stuck {len(stuck)}")
    frees = sorted(((sum(after(s, q) in good for s in stuck), -len(q)), " ".join(q)) for q in SEQS)[::-1] if stuck else []
    print("    frees the most:", [(n, q) for (n, _), q in frees[:6]])
ten = have(WHITE, ORANGE, BLUE)
print("endings:", len(ten), "different to the eye:", len({view(H.shapes[s]) for s in ten}))
for s in sorted(ten, key=H.d.get):
    c = M.block_places(H.shapes[s], "single")[0]
    print("  ", H.d[s], "corner at", c, "moves:", M.free(H.shapes[s]))
print("\nthe stuck ones, by group (one group = one can be turned into the other without spoiling an arm):")
for name, first, keep, sides in (("orange second", ORANGE, (WHITE,), "FRB"), ("blue third", BLUE, (WHITE, ORANGE), "FB"), ("blue second", BLUE, (WHITE,), "FRB"), ("orange third", ORANGE, (WHITE, BLUE), "RB")):
    start, want = have(*keep), have(first, *keep)
    left, groups = {s for s in start if not reach(s, sides) & want}, []
    while left:
        g = reach(next(iter(left)), sides) & start
        groups.append(g)
        left -= g
    print(f"{name}: {len(groups)} groups")
    for g in groups:
        # one shape of the group, and the shortest sequence from it to one that isn't stuck, or straight to the goal
        out = min((len(q), " ".join(q), s) for s in g for q in SEQS if after(s, q) in want)if any(after(s, q) in want for s in g for q in SEQS) else None
        s = out[2] if out else next(iter(g))
        print("   ", len(g), "shapes; to the goal:", out and out[1], "| corner at", M.block_places(H.shapes[s], "single")[0], "moves:", M.free(H.shapes[s]), "arms F R B:", [M.points_at(H.shapes[s], f) for f in "FRB"])
