"""Writes cases.txt: the barrels of the cases that our solve doesn't meet, for the step videos.

    python3 cases.py

One line for each: name | set-up, from a solved barrel | the moves of the page for it. The set-ups are the shortest of many tried ones;
the moves are those of the page's own reader (../solve_by_page.py), not typed by hand.
"""
import pathlib, random, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE))
import solve_by_page as P  # noqa: E402
from solve import tidy, corner_turns  # noqa: E402

M = P.M


def back(seq):
    """The moves that undo seq, with the turns of the whole barrel."""
    return tidy([t for m in reversed(seq.split()) for t in {"y": ["y"] * 3, "flip": ["flip"]}.get(m, [m[0] if m.endswith("i") else m + "i"])])


def moves_of(part, st):
    r = P.Reader(st); part(r)
    return tidy(" ".join(r.log).split()), r.met


def one_place(st):
    """1b for the place at the top left only: what the page does until it is filled."""
    r = P.Reader(st); P.first_end(r)
    out, now = [], st
    assert r.log[:4] == ["y"] * 4                            # the look at the four corners, which lie flat
    for seq in r.log[4:]:
        see = P.Reader(now)
        if see.shape("UL") == "end edge" and see.colour("UL") == see.colour("UFL") and see.flat_end_looks("UL") == "up": break
        out += seq.split(); now = M.run(seq, now)
    return tidy(out)


def top_flat(st): return all(P.Reader(st).flat_end_looks(w) == "up" for w in ("UFL", "UFR", "UBR", "UBL"))


def best(wanted, number=4000, seed=1, last=""):
    """The shortest (moves, set-up) of many: wanted(state) gives the moves, or nothing."""
    rnd, found = random.Random(seed), []
    for _ in range(number):
        setup = " ".join(tidy(wanted.setup(rnd)))
        st = M.run(setup); m = wanted(st)
        if m: found.append((corner_turns(m), len(m), len(setup), setup, " ".join(m)))
    return min(found)[3:]


def turns(rnd, n, of="1234"): return [rnd.choice(of) + rnd.choice(["", "i"]) for _ in range(n)]


def out(st):
    """The wrong blue one is in the launch position, and the one that fits is in a wrong place of the first end."""
    if not top_flat(st): return
    r = P.Reader(st)
    if r.shape("FL") != "end edge" or r.colour("FL") != r.colour("UFL") or r.flat_end_looks("FL") != "front": return
    if not any(r.shape(w) == "end edge" and r.colour(w) == r.colour("UFL") and r.flat_end_looks(w) != "down" for w in ("UF", "UB", "UR")): return
    if sum(r.colour(w) == r.colour(c) and r.shape(w) == "end edge" and r.flat_end_looks(w) == "up" for w, c in (("UF", "UFR"), ("UR", "UBR"), ("UB", "UBL"))) < 2: return
    return one_place(st)


out.setup = lambda rnd: turns(rnd, rnd.randrange(1, 4), "34") + sum(([*("y " * k).split(), *back(P.LIFT), *("y " * (4 - k)).split(), *turns(rnd, rnd.randrange(0, 4), "34")]
                                                                      for k in (rnd.randrange(4), rnd.randrange(4))), [])


def below(rnd):
    """A few turns of the corners at the bottom; the same two colours are in front after them."""
    return sum((["y"] * k + turns(rnd, 1, "4") + ["y"] * (4 - k) for k in [rnd.randrange(4) for _ in range(rnd.randrange(1, 5))]), [])


def from_side(places):
    def wanted(st):
        r = P.Reader(st)
        if not top_flat(st) or r.shape("UL") == "end edge" and r.colour("UL") == r.colour("UFL"): return
        if not any(r.shape(w) == "end edge" and r.colour(w) == "blue" for w in places): return
        if any(r.shape(w) == "end edge" and r.colour(w) == "blue" for w in ("FL", "DF", "DL")): return       # no other blue one nearer
        m = one_place(st)
        came = M.name(M.app(st[M.at(M.run(" ".join(m), st), M.place("UL"))], M.at(M.run(" ".join(m), st), M.place("UL"))))      # where the edge that fills the place was
        return m if came in places and " ".join(m).count(P.LIFT) == 1 and corner_turns(m) == 6 else None
    wanted.setup = lambda rnd: tidy(below(rnd) + back(P.LIFT) + below(rnd))
    return wanted


RECIPES = list(P.STEP2.values())


def no_long(st):
    r = P.Reader(st)
    if any(r.shape(w) == "long edge" for w in P.TOP_EDGES) or all(r.colour(w) == r.colour("U" + w) for w in ("FL", "FR", "BR", "BL")): return
    if r.colour("FL") == r.colour("UFL") or r.colour("UFL") != "red": return
    m, _ = moves_of(P.long_edges, st)
    while P.Reader(M.run(" ".join(m), st)).colour("UFL") != "red": m.append("y")
    return tidy(m)


no_long.setup = lambda rnd: ["flip"] + tidy([t for _ in range(rnd.randrange(2, 5)) for t in rnd.choice(RECIPES).split() + ["y"] * rnd.randrange(4)] + [])


def all_four(st):
    r = P.Reader(st)
    if r.colour("UFL") != "red": return
    m, met = moves_of(P.last_end, st)
    return m if met["3 all four wrong"] else None


all_four.setup = lambda rnd: ["flip"] + (lambda k: back(P.STEP3) + ["y"] * k + back(P.STEP3) + ["y"] * (4 - k))(rnd.randrange(1, 4))


def way(p, goal):
    """An edge's one way to lie in the place goal."""
    ways, todo = {p: M.ID}, [p]
    while todo:
        q = todo.pop()
        for a in M.CORNERS:
            if M.dot(a, q) == 2:
                r = M.mul(M.third(a), ways[q]); v = M.app(r, p)
                if v not in ways: ways[v] = r; todo.append(v)
    return ways[goal]


def two_wrong():
    """Two end edges of one colour in each other's places, and two at the top exchanged: the shortest way out, of all such barrels."""
    found, hold = [], M.FLIP
    for c in ("red", "blue", "green", "yellow"):
        up, down = [p for p in M.EDGES if p[1] and M.COLOUR[p] == c]
        if up[1] > 0: up, down = down, up                    # turned over: the piece of the last end is the one from the bottom
        rest = [p for p in M.EDGES if p[1] == up[1] and p != up]
        for i, a in enumerate(rest):
            for b in rest[i + 1:]:
                st = {p: hold for p in M.PIECES}
                for p, w in ((up, down), (down, up), (a, b), (b, a)): st[p] = M.mul(hold, way(p, w))
                r = P.Reader(st); r.do("flip"); P.first_end(r); r.do("flip"); P.long_edges(r); P.last_end(r)
                m = tidy(" ".join(r.log).split())
                while P.Reader(M.run(" ".join(m), st)).colour("UFL") != "red": m.append("y")
                assert M.solved(M.run(" ".join(m), st))
                setup = tidy(["flip"] + back(" ".join(m)))
                assert M.run(" ".join(setup)) == st or all(M.run(" ".join(setup))[p] == st[p] for p in M.PIECES)
                found.append((corner_turns(m), " ".join(setup), " ".join(m)))
    return min(found)[1:]


def main():
    right = " ".join(["flip"] + back(P.STEP3))
    cases = [("twice", "1", "1 1"), ("from-right", *best(from_side(("FR", "DR")), 3000)), ("from-back", *best(from_side(("BL", "DB")), 3000)),
             ("out", *best(out, 30000)), ("no-long", *best(no_long, 6000)), ("to-right", right, P.STEP3), ("all-four", *best(all_four, 60)), ("two-wrong", *two_wrong())]
    (HERE / "cases.txt").write_text("".join(" | ".join(c) + "\n" for c in cases))
    for c in cases: print(" | ".join(c), f"   ({corner_turns(c[2].split())} turns)")


if __name__ == "__main__":
    main()
