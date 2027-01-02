"""Six photos of a real cube -> its state in the model, and the way on. Each side as read from its photo, in any turn of the photo:
three rows of tile letters, and the colour of each letter. The centre names the side.
python3 -B tools/bandaged-3x3-tiles/from_photos.py"""
import itertools
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "guides/bandaged-3x3-tiles"))
import model as M

# Boaz's cube, 31 December, stuck at "2. Blue"
PHOTOS = {"R": ("aab ccb def", "OBORRG"), "L": ("abc abd eef", "RRRROO"), "B": ("aab ccd eff", "WYGGBG"),
          "D": ("abc dde ffe", "YYRYBG"), "F": ("abb cde cde", "GYBBW"), "U": ("abb cdd cee", "WYWWO")}
cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def tiles_of(f):
    """The photo in its four turns: {frozenset of places: colour}."""
    rows, colours = PHOTOS[f]
    colour = {}
    for c in rows.replace(" ", ""):
        colour.setdefault(c, colours[len(colour)] if c not in colour else None)
    n, rows = M.NORMAL[f], rows.split()
    for up in M.NORMAL.values():
        if sum(a * b for a, b in zip(up, n)) == 0:
            right = cross(up, n)
            out = {}
            for y, row in enumerate(rows):
                for x, c in enumerate(row):
                    out.setdefault(c, []).append(tuple(n[k] + (x - 1) * right[k] + (1 - y) * up[k] for k in range(3)))
            yield {frozenset(ps): colour[c] for c, ps in out.items()}


def seen(st):
    out = {}
    for c, n, ps in M.tiles(st):
        out.setdefault(next(f for f, m in M.NORMAL.items() if m == tuple(n)), {})[frozenset(tuple(p) for p in ps)] = c
    return out


if __name__ == "__main__":
    photo = {f: list(tiles_of(f)) for f in PHOTOS}
    _, states, _ = M.shape_graph()
    score = []
    for st in states:
        s = seen(st)
        fit = {f: any(set(t) == set(s[f]) for t in photo[f]) for f in PHOTOS}
        score.append((sum(fit.values()), "".join(f for f in fit if fit[f]), st))
    score.sort(key=lambda r: -r[0])
    LETTER = {c: M.COLOUR[f] for c, f in zip("WYBGRO", "UDFBRL")}
    LETTER.update({"O": M.COLOUR["R"], "R": M.COLOUR["L"]})
    for k, which, st in score[:3]:
        print(k, "sides fit:", which, "| corner", M.block_places(st, "single")[0], "arms", {f: M.points_at(st, f) for f in "UFRB"}, "moves", M.free(st))
    # the colours: every choice of photo turns whose colours of the known blocks agree; the pairs named by their three colours
    for k, which, st in score:
        if k < 6:
            break
        s = seen(st)
        for turn in itertools.product(*[[t for t in photo[f] if set(t) == set(s[f])] for f in PHOTOS]):
            got = {f: {p: LETTER[c] for p, c in t.items()} for f, t in zip(PHOTOS, turn)}
            blocks = {b: sorted((f, got[f][p]) for f in got for p in got[f] if p <= set(M.block_places(st, b))) for b in M.BLOCKS}
            wrong = [b for b in M.BLOCKS if b not in M.PAIRS and any(s[f][p] != got[f][p] for f in got for p in got[f] if p <= set(M.block_places(st, b)))]
            print("fits; blocks with other colours than in the model:", wrong)
            for b, v in blocks.items():
                print("   ", M.block_places(st, b), v, "" if b not in M.PAIRS else "pair")
        print("side turns to ready:", [m for m in ("U", "U'", "U2") if M.shape(M.move(st, m)) == M.shape(M.SOLVED)])
        # the pairs by their colours, on this cube turned to ready; then the page's way, step by step
        _, more = 0, [M.SOLVED]
        want = {}
        for b in M.PAIRS:
            who = next(p for p in M.PAIRS if set(p.split("-")) == {c for _, c in blocks[b]})
            want[frozenset(M.block_places(M.move(st, "U2"), b))] = who
        place = {M.BLOCK_OF[p]: who for ps, who in want.items() for p in ps}
        number = {b: n for n, b in enumerate(("white-green-red", "white-green-orange", "white-blue-red", "yellow-blue-red", "yellow-blue-orange", "yellow-green-orange", "yellow-green-red"), 1)}
        for b in number:
            print("place", number[b], "has the", place[b], "pair")
        met = {M.order(M.SOLVED)}
        for x in more:
            if all(M.block_places(x, place[b]) == M.BLOCKS[b] for b in M.PAIRS):
                break
            for c in M.CIRCLES.values():
                y = M.run(c, x)
                if M.order(y) not in met:
                    met.add(M.order(y))
                    more.append(y)
        else:
            raise SystemExit("these pairs can't be reached: a photo was read wrong")
        way = M.Solver(x)
        way.solve()
        assert way.st == M.SOLVED or M.shape(way.st) == M.shape(M.SOLVED) and all(way.at(b) == b for b in M.PAIRS)
        y = x
        for c in way.used:
            y = M.run(M.CIRCLES[c], y)
            print(f"{c}: {M.CIRCLES[c]}   ->", ", ".join(f"{b} at {number[M.BLOCK_OF[M.block_places(y, b)[0]]]}" for b in M.PAIRS[:0] + list(number)))
        print(len(way.moves), "turns")
