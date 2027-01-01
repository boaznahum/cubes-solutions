"""The one solve that goes through the whole video: a mixed cube, solved by the rules of the guide page (guides/polaris-cube/model.py).

    python3 solve.py                 # checks solve.txt: every move, every step's goal, the end
    python3 solve.py --texts         # and that the `do` lines of part2, part3 and part4 are exactly this solve; how long the texts are
    python3 solve.py --pick 60       # looks for a short solve that meets the cases of the page, for 60 seconds, and writes solve.txt

solve.txt: `mix` = the moves that mix the solved puzzle; `1`, `2`, `3` = the steps; `close` = for each corner that closes wrong, how many
more clicks. Moves as on the page. `hold:L,D` = the whole puzzle turned: what was at L comes on top, what was at D comes in front.
A `/` stands where the page begins again: the next corner, the next star moves, the next leaf.
"""
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "polaris-cube"))
import model as G  # noqa: E402
from model import AXIS, CORNERS, START, corner, faces_of, piece_at, whole  # noqa: E402

FILE = os.path.join(HERE, "solve.txt")
RIGHT, FRONT, LEFT, BACK, DOWN = (corner(n) for n in ("URF", "DLF", "ULF", "URB", "DRF"))
HOLDS = {f"hold:{t},{f}": r for r in G.ROTATIONS for t in AXIS for f in AXIS if r(AXIS[t]) == AXIS["U"] and r(AXIS[f]) == AXIS["F"]}
assert len(HOLDS) == 24
STILL = "hold:U,F"


def do(s, moves):
    for m in moves.split():
        s = s if m == "/" else whole(s, HOLDS[m]) if m in HOLDS else G.play(m, s)
    return s


def step1(s):
    """As the page: a white corner at Down, then three times y, and R', R, nothing, or y2 R y2 R. -> (state, moves, the cases)"""
    hold = random.choice([h for h, r in HOLDS.items() if G.WHITE in piece_at(whole(s, r), DOWN)])
    s, out, cases = do(s, hold), [hold], []
    for _ in range(3):
        s = do(s, "y")
        want = {G.WHITE, G.next_colour(s, FRONT)}
        at = next(p for p in CORNERS if want <= set(piece_at(s, p)) and p != FRONT)
        move, case = {LEFT: ("R'", "left"), BACK: ("R", "back"), DOWN: ("", "there")}.get(at, ("y2 R y2 R", "hidden"))
        s = do(s, move)
        out += ["/ y", move]
        cases.append(case)
    assert G.corners_placed(s)
    return s, " ".join(x for x in out if x), cases


def homes(s):
    """({side: home side of its star}, with the sides named by the corners around them: where the star of that side belongs)."""
    t = G.home_or_none(s)
    turn = next(r for r in G.ROTATIONS if whole(s, r) == t)
    side = {f: next(g for g in AXIS if turn(AXIS[g]) == AXIS[f]) for f in AXIS}              # home name of a side -> where it is now
    return {f: t[(AXIS[f], AXIS[f])].split()[1] for f in AXIS}, side


def step2(s):
    st, _ = homes(s)
    first, out, cases = next((f for f in ("B", "F", "L", "R", "U", "D") if st[f] == f), None), [], []
    while True:
        st, side = homes(s)
        case, holds, safe = G.star_next(st, first)
        if case == "done":
            return s, " ".join(out), cases
        ways = [h for h, r in HOLDS.items() if any(r(AXIS[side[t]]) == AXIS["U"] and r(AXIS[side[b]]) == AXIS["B"] for t, b in holds)]
        hold = STILL if STILL in ways else random.choice(ways)
        out += ["/"] + [hold] * (hold != STILL) + [G.STAR_RUN]
        s, first = do(s, out[-2] + " " + out[-1] if hold != STILL else out[-1]), first or G.FIRST_STAR
        cases.append(case)


def wrong(s, c):
    return [f for f in faces_of(c) if s[("leaf", c, f)][5:] != s[(c, f)][7:]]


def waits(s, c):
    """Its own three leaves, each one place round."""
    return len(wrong(s, c)) == 3 and {s[("leaf", c, f)][5:] for f in faces_of(c)} == {s[(c, f)][7:] for f in faces_of(c)}


def turned(s, good, still=True):
    """The holds in which good(state) is true; the one we have, if it is good."""
    ways = [h for h, r in HOLDS.items() if good(whole(s, r))]
    return STILL if still and STILL in ways else random.choice(ways)


def step3(s):
    """As the page: four corners of one side first, one leaf after the other from Right to Front; a corner that is only one place round waits."""
    place = lambda p: next(c for c in CORNERS if piece_at(s, c) == p)      # noqa: E731
    side = random.choice(list(AXIS.values()))
    one = {piece_at(s, c) for c in CORNERS if G.dot(c, side) > 0}
    out, cases = [], []
    for group in (one, {piece_at(s, c) for c in CORNERS} - one):
        me = None
        while True:
            todo = [p for p in group if wrong(s, place(p)) and not waits(s, place(p))]
            if not todo:
                break
            me = me if me in todo else random.choice(todo)
            away = [f for f in wrong(s, place(me)) if next(q for q in s if q[0] == "leaf" and s[q][5:] == s[(place(me), f)][7:])[1] != place(me)]
            moves = []
            if away:
                leaf = "leaf " + s[(place(me), random.choice(away))][7:]
                hold = turned(s, lambda t: piece_at(t, FRONT) == me and any(t[("leaf", RIGHT, f)] == leaf for f in faces_of(RIGHT)))
                t = do(s, hold)
                src = next(m for m in ("", "r", "r'") if do(t, m)[("leaf", RIGHT, AXIS["F"])] == leaf)
                tgt = next(m for m in ("", "f", "f'") if do(t, m)[(FRONT, AXIS["L"])][7:] == leaf[5:])
                cases.append("fetch" + " source" * bool(src) + " target" * bool(tgt))
            else:
                done = {piece_at(s, c) for c in CORNERS if G.leaves_done(s, c)}
                free = lambda t: piece_at(t, FRONT) == me and piece_at(t, RIGHT) not in done      # noqa: E731
                if not any(free(whole(s, r)) for r in G.ROTATIONS):
                    return None
                hold = turned(s, free)
                t = do(s, hold)
                leaf = s[("leaf", place(me), random.choice(wrong(s, place(me))))]
                src, tgt = "", next(m for m in ("", "f", "f'") if do(t, m)[("leaf", FRONT, AXIS["L"])] == leaf)
                cases.append("swapped")
            moves = [m for m in (hold if hold != STILL else "", src, tgt, G.ELEVATOR) if m]
            s = do(s, " ".join(moves))
            out += ["/"] + moves
            if len(cases) > 14:
                return None
    while any(wrong(s, c) for c in CORNERS):
        hold = turned(s, lambda t: waits(t, RIGHT))
        t = do(s, hold)
        last = next(m for m in (G.LAST, G.LAST_BACK) if G.leaves_done(do(t, m), RIGHT))
        out += ["/"] + [hold] * (hold != STILL) + [last]
        cases.append("last")
        s = do(t, last)
    return s, " ".join(out), cases


def close(s):
    """{place: clicks clockwise that this corner needs more after the half click}"""
    clicks = {}
    for c in CORNERS:
        n, t = 0, s
        while any(G.shows(t, c, f) != t[(f, f)].split()[1] for f in faces_of(c)):
            n += 1
            t = G.twist(t, G.cname(c).lower())
            assert n < 3
        s = t
        if n:
            clicks[G.cname(c)] = n
    assert any(whole(s, r) == START for r in G.ROTATIONS), "not solved"
    return clicks


def read():
    return dict(line.strip().split(None, 1) for line in open(FILE, encoding="utf-8") if line.strip() and not line.startswith("#"))


def check():
    """Plays solve.txt and looks at the goal of every step. -> the states after the mixing and after every step"""
    p = read()
    states = [do(START, p["mix"])]
    for k in "123":
        states.append(do(states[-1], p[k]))
    assert not G.corners_placed(states[0])
    assert all(G.corners_placed(s) for s in states[1:]), "a corner is not in its place"
    assert all(all(a == b for a, b in homes(s)[0].items()) for s in states[2:]), "a star is not in its place"
    assert all(G.leaves_done(states[3], c) for c in CORNERS), "a leaf is not in its place"
    want = {a: int(b) for a, b in (x.split(":") for x in p.get("close", "").split() if x != "none")}
    assert close(states[3]) == want, (close(states[3]), want)
    return states


def texts():
    """In the slow parts, what stands under a `show` of another puzzle (solved open, hidden) isn't the solve; all else is, move by move."""
    p = read()
    for k, name in (("", "part1-story"), ("1", "part2-step1"), ("2", "part3-step2"), ("3", "part4-step3")):
        ours, moves, said = True, [], []
        for line in open(os.path.join(HERE, name + ".txt"), encoding="utf-8"):
            what, _, rest = line.strip().partition(" ")
            if what == "show":
                ours = rest in ("after-mix", "after-1", "after-2")
            elif what == "do" and ours and not rest.startswith("close"):
                moves += rest.split()
            elif what == "text":
                said.append(rest.replace("|", " "))
        assert not k or moves == [m for m in p[k].split() if m != "/"], (name, moves)
        print(f"{name}: {'the moves of solve.txt, ' if k else ''}{len(said)} texts, {sum(map(len, said))} characters")
    s = do(whole(START, HOLDS["hold:F,D"]), "y")                         # the hidden case ends as the page says
    gone = do(s, "R' y2 R' y2")
    assert piece_at(gone, corner("DLB")) == piece_at(s, DOWN) and piece_at(do(gone, "y2 R y2 R"), DOWN) == piece_at(s, DOWN)


def pick(seconds):
    best, end, tries = None, time.time() + seconds, 0
    while time.time() < end:
        tries += 1
        mix = " ".join(random.choice(("R", "R'", "L", "L'", "B", "B'", "F", "F'", "r", "r'", "f", "f'", "y")) for _ in range(random.randint(8, 16)))
        try:
            s = do(START, mix)
            s, one, c1 = step1(s)
            if set(c1) != {"left", "back", "there"}:
                continue
            s, two, c2 = step2(s)
            if len(c2) != 3 or "white" not in c2[0] or c2[1] != "opposite star":
                continue
        except (AssertionError, StopIteration):
            continue
        for _ in range(12):
            r = step3(s)
            if not r:
                continue
            _, three, c3 = r
            if c3.count("last") != 1 or "fetch source target" not in c3:
                continue
            cost = len([m for m in three.split() if m != "/"]) + (0 if "swapped" in c3 else 6) + sum(close(r[0]).values())
            if best is None or cost < best[0]:
                best = cost, mix, one, two, three, close(r[0]), (c1, c2, c3)
                print(cost, c1, c2, c3, flush=True)
    assert best, f"nothing in {tries} tries"
    with open(FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write("# The one solve of all parts of the video. Made by solve.py --pick, which also says how to read it. No line by hand.\n")
        for k, v in zip(("mix", "1", "2", "3"), best[1:5]):
            f.write(f"{k} {v}\n")
        f.write("close " + (" ".join(f"{a}:{b}" for a, b in best[5].items()) or "none") + "\n")
    print(tries, "tries")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--pick"]:
        pick(float(sys.argv[2]))
    check()
    if sys.argv[1:2] == ["--texts"]:
        texts()
    p = read()
    print("solve.txt: ok, every step reaches its goal, solved at the end;", ", ".join(f"step {k}: {len([m for m in p[k].split() if m != '/'])} moves" for k in "123"))
