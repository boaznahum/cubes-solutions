"""The stress test: the app's own solution (src/engine.js) against guides/4x4/model.py.
The app gets only the pages and the cube; here the guide's model turns the same cube by what the app says, and after EVERY case a referee checks that
the case did what the page says, and that everything that was done is still done. Each cube is solved in Beginner and in Advanced.
    python3 test/stress.py SEED N          # N mixed cubes, the same ones as tools/4x4/solve_test.py N SEED; prints both tables of turns
    python3 test/stress.py SEED N pairs    # only until centres and pairs are done
    python3 test/stress.py broken          # is the test strict? Spoils the pages in many ways: each must be found"""
import importlib.util, json, multiprocessing as mp, os, random, re, subprocess, sys, tempfile, time  # noqa: E401
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, HERE)
from cube_model import CELL, COLOUR, M as four, PLACES  # noqa: E402
import referee3 as three  # noqa: E402

_spec = importlib.util.spec_from_file_location("solve_4x4", os.path.join(ROOT, "tools/4x4/solve_test.py"))
guide = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(guide)                                     # the same method in Python; here: its mixed cubes, its turns, and a 4x4 read as a 3x3

STEPS = ["centres", "pairs", "cross", "corners", "middle", "up", "sides", "places", "twist"]
WAYS = ["beginner", "advanced"]
FACE = [COLOUR[four.big.NAME[face]] for _, face in PLACES]         # the colour of each square on the solved cube
MIDDLE = {f: [CELL[f + x] for x in ("22", "23", "32", "33")] for f in "FRBLUD"}
WORD = {"Y": "yellow", "W": "white", "B": "blue", "G": "green", "R": "red", "O": "orange"}
EDGES = list(guide.EDGE)
CORNER = [i for i in range(96) if four.big.Cube(4).kind(i) == "corner"]


def centre(c, f):
    return [FACE[c.state[i]] for i in MIDDLE[f]]


def whole(c):
    return {centre(c, f)[0] for f in MIDDLE if len(set(centre(c, f))) == 1}


def order_right(c):
    """All centres whole, and their colours as on the solved cube, however it is held"""
    return len(whole(c)) == 6 and [WORD[centre(c, f)[0]] for f in "UDLRFB"] in HOLDS


HOLDS = []
for a in ("", "x", "x2", "x'", "z", "z'"):
    for b in ("", "y", "y2", "y'"):
        t = four.cube(f"{a} {b}")
        HOLDS.append([WORD[centre(t, f)[0]] for f in "UDLRFB"])


def joined(c):
    """The joined pairs, each by its two colours"""
    h = guide.Hands(c)
    return {frozenset(h.pieces(e)[0]) for e in EDGES if len(set(h.pieces(e))) == 1}


def small(c):
    return guide.Hands(c).as_3x3()


def legal(s, page):
    """Every kind of turn only where the page has it, and every case with the moves that the real page shows."""
    before, moves, after, step, name = s["before"], s["moves"], s["after"], s["step"], s["name"]
    if name == "again":
        return "" if (step, s["to"]) in (("up", "pairs"), ("places", "sides")) else f"back from {step} to {s['to']}"
    if name == "hold":
        return "" if all(m[0] in "xyz" for m in moves) and not before + after else f"the whole cube with {moves}"
    if name == "set":
        ok = "UDLRFB" if step == "pairs" else "UD"
        return "" if all(m[0] in ok and "w" not in m for m in moves) and not before + after else f"a layer with {moves}"
    if step == "centres":
        return "" if all(m[0] in "zxFD" and "w" not in m for m in before) and after == (["x'"] if "x" in before else []) and sum(m[0] in "zx" for m in before) <= 2 else f"to its place with {before}, back with {after}"
    if step not in ("pairs",) and name not in ("flipped", "corner-swap") and any(m[0] in "udlrfb" or "w" in m for m in before + moves + after):
        return "an inner layer turns in a 3x3 step"
    return "" if not page or name not in PAGE4 or " ".join(moves) in page[name] else f"{name}: other moves than on the page: {moves}"


PAGE4 = {"centre-row": [four.CHECKS[0][1]], "centre-one": [four.CHECKS[1][1]], "edge-flip": [four.FLIP], "edge-pair": [four.PAIR],
         "flipped": [" ".join(four.flat(four.FLIPPED)), four.FLIPPED_LONG], "corner-swap": [four.SWAP]}


def referee(s, was, now, way):
    """One case of the 4x4 was played: what is wrong, or ''. was, now: the guide's cube before and after it, with the turns that come before the case."""
    name, about, h = s["name"], s["about"], guide.Hands(now)
    if s["step"] == "centres":
        colour, done = about["colour"], whole(was)
        n = lambda c, f: centre(c, f).count(colour)  # noqa: E731
        # finished: the colours before this one in the page's order, all in their places. A side can also be whole by chance where its colour
        # doesn't belong: that one must come apart again, and a colour that is whole on a wrong side too
        if not set("WYBRG"[:"WYBRG".index(colour)]) <= done & whole(now):
            return "a finished centre is broken"
        if about.get("behind"):
            return "" if n(now, "D") == n(was, before_face(s, "F")) + 1 else "the piece is not at the bottom"
        gain = n(now, "F") - n(was, "F")
        if name == "centre-one" and sum(a != b for a, b in zip(was.state, now.state)) != 3:
            return "not just three centre pieces have moved"
        return "" if gain == about["brings"] and gain >= (2 if name == "centre-row" else 1) else f"the front got {gain} pieces"
    if len(whole(now)) != 6:
        return "the centres are not whole"
    if s["step"] == "pairs":
        if name == "edge-flip":
            left, right = h.pieces("FL")[1], h.pieces("FR")
            return "" if len(joined(now)) == len(joined(was)) and left == right[1] else "the two pieces don't match in front"
        return "" if len(set(h.pieces("FL"))) == 1 and joined(was) < joined(now) else "the pair at the front left is not joined, or another one came apart"
    up = lambda c: sum(guide.Hands(c).up(e) for e in ("UF", "UR", "UB", "UL"))  # noqa: E731
    if name == "flipped":
        if up(was) not in (1, 3) or guide.Hands(was).up("UF"):
            return "this is not special case A, or the wrong pair is at the top front"
        if way == "beginner" and [was.state[i] for i in CORNER] != [now.state[i] for i in CORNER]:
            return "a corner has moved"
        if way == "beginner":
            return "" if sorted(h.open()) == ["DB", "DF", "UB", "UF"] else "not the four pairs have come apart"
        return "" if not h.open() and up(now) == up(was) + 1 and three.done("middle", small(now)) else "more than the pair at the top front has changed"
    if name == "corner-swap":
        if guide.Hands(was).corners_in_place() != 2 or not three.done("sides", small(was)):
            return "this is not special case B"
        low = len(three.fitting(small(now), three.LOW)) == len(three.LOW)
        return "" if low and not h.open() and three.fitting(small(now), three.TOP) < three.fitting(small(was), three.TOP) else "something below the last layer has changed"
    return "an unknown case: " + name


def before_face(s, f):
    """In which side was this one before the turns s['before']? (Only for a piece from the back: z, x.)"""
    c = four.cube(" ".join(m for m in s["before"] if m[0] in "xyz"))
    return {"B": "F", "R": "R", "G": "B", "O": "L", "Y": "U", "W": "D"}[centre(c, f)[0]]


def goal(step, c):
    if step == "centres":
        return order_right(c)
    if step == "pairs":
        return order_right(c) and not guide.Hands(c).open()
    return three.done(step, small(c))


def judge(mix, answer, page, until=None):
    """Plays the app's answer on the guide's cube. -> what is wrong, or ''"""
    way, c, last, rounds, nones = answer["way"], four.cube(mix), "centres", 0, 0
    if "error" in answer:
        return answer["error"]
    for s in answer["steps"] + [{"step": None, "name": "end"}]:
        step = s["step"]
        if step != last:                                            # every step that the app leaves has reached its goal
            a, b = STEPS.index(last), STEPS.index(step) if step else len(STEPS)
            if b > a:
                for k in STEPS[a:b] if b < len(STEPS) else [last, "twist"]:
                    if k in ("cross", "corners") and centre(c, "U")[0] != "W":
                        continue                                    # looked at below: the white layer is part of "middle"
                    if not goal(k, c):
                        return f"{k}: its goal is not reached"
            last, rounds, nones = step, 0, 0
        if step is None:
            break
        if until and STEPS.index(step) > STEPS.index(until):
            return ""
        bad = legal(s, page)
        if bad:
            return f"{step}: {bad}"
        if s["name"] == "again":
            continue
        was = four.big.Cube(4)
        was.state = list(c.state)
        if s["name"] in ("hold", "set"):
            c.play(" ".join(s["moves"]))
            a, h = s["about"], guide.Hands(c)
            if step == "pairs" and (a["to"] == "FL" and "FL" not in h.open() if "rule" not in a else not any(sorted(WORD[x] for x in a["piece"]) == sorted(p) for p in h.pieces("FR")) or h.pieces("FL") != guide.Hands(was).pieces("FL")):
                return f"{step}: {s['moves']} did not bring the edge to its place"
            continue
        ready = four.big.Cube(4)
        ready.state = list(c.play(" ".join(s["before"])).state)
        c.play(" ".join(s["moves"] + s["after"]))
        if step in STEPS[:2] or s["name"] in ("flipped", "corner-swap"):
            bad = referee(s, was if step == "centres" and s["about"].get("behind") else ready, c, way)
        elif s["name"] == "places-none":                            # the 4x4 page: "once or twice, until one or two are in their places"; a 3x3: once, one
            nones += 1
            n = guide.Hands(c).corners_in_place()
            bad = "" if (n in (1, 2) or n == 0 and nones == 1) and three.done("sides", small(c)) else f"{n} corners in their places after {nones} times"
        else:
            a = s["about"]
            bad = three.referee(step, small(was), small(c), {**a, "rule": {"case": s["name"], **(a.get("rule") or {})}}, {"beginner": "simple", "advanced": "guide"}[way], rounds > 0)
            rounds += s["name"] == "places"
        if bad:
            return f"{step}, {s['name']}: {bad}"
    if answer["A"] > 1 or answer["B"] > 1:
        return f"a special case twice: A {answer['A']}, B {answer['B']}"
    return "" if three.M.solved(small(c)) and answer["solved"] else "not solved"


def ask(mixes, folder=None):
    """Each scramble in both ways, all in one call -> answers, in the same order"""
    lines = "\n".join(json.dumps({"scramble": m, "way": w}) for m in mixes for w in WAYS)
    p = subprocess.run(["node", os.path.join(HERE, "ask.mjs"), *([folder] if folder else [])], input=lines, capture_output=True, text=True)
    return [json.loads(x) for x in p.stdout.splitlines()] if p.returncode == 0 else p.stderr


def mixed(seed, i):
    """The cube number i of tools/4x4/solve_test.py"""
    rnd = random.Random(f"{seed}-{i}-True")
    return " ".join(rnd.choice("UDLRFBudlrfb") + rnd.choice(["", "'", "2"]) for _ in range(60))


def part(job):
    """Some cubes -> (what is wrong, the rows of numbers of the app, those of the Python program)"""
    seed, numbers, until = job
    mixes = [mixed(seed, i) for i in numbers]
    answers, rows = ask(mixes), []
    if isinstance(answers, str):
        return [answers], [], []
    bad = []
    for n, a in enumerate(answers):
        wrong = judge(mixes[n // 2], a, PAGE4, until)
        if wrong:
            bad.append(f"{a['way']}: {wrong}\n   {mixes[n // 2]}")
        first = [m for s in a["steps"][:next((k for k, s in enumerate(a["steps"]) if STEPS.index(s["step"]) > 1), None)] for m in s["before"] + s["moves"] + s["after"]]
        h = guide.Hands(four.cube())
        h.do(" ".join(first))
        rows.append((a["way"], a.get("A"), a.get("B"), a.get("turns"), h.turns, Counter(s["name"] for s in a["steps"]), sum(m[0] in "xyz" for s in a["steps"] for m in s["before"] + s["moves"] + s["after"]), a.get("up")))
    # A comes up in both ways or in none. Without it B too; with it B always in just one of the two
    for m, a, b in zip(mixes, answers[::2], answers[1::2]):
        if not until and "error" not in {**a, **b} and (a["A"] != b["A"] or (a["B"] == b["B"]) != (a["A"] == 0)):
            bad.append(f"Beginner A {a['A']} B {a['B']}, Advanced A {b['A']} B {b['B']}\n   {m}")
    return bad, rows, [] if until else [guide.one((seed, i, True)) for i in numbers]


def table(rows, name):
    """Turns on average: no case, only A, only B, both, all; centres and pairs at the start"""
    mean = lambda v: f"{sum(v) / len(v):.0f}" if v else "-"  # noqa: E731
    kinds = (("no case", (0, 0)), ("only A", (1, 0)), ("only B", (0, 1)), ("A and B", (1, 1)))
    n = len(rows)
    print(f"  {name:26} A in {100 * sum(r[0] for r in rows) / n:.0f} %, B in {100 * sum(r[1] for r in rows) / n:.0f} %; turns: "
          + ", ".join(f"{t} {mean([r[2] for r in rows if r[:2] == k])}" for t, k in kinds) + f", all {mean([r[2] for r in rows])} (centres and pairs {mean([r[3] for r in rows])})")


def run(seed, count, until=None):
    t, size = time.time(), 20
    with mp.Pool() as pool:
        done = pool.map(part, [(seed, range(i, min(i + size, count)), until) for i in range(0, count, size)], chunksize=1)
    bad, rows, python = ([x for d in done for x in d[k]] for k in range(3))
    for b in bad[:5]:
        print(b)
    print(f"{count} mixed cubes, each in Beginner and in Advanced, every case checked by the guide's model: {len(bad)} wrong. {time.time() - t:.0f} seconds")
    if bad:
        return 1
    for k, way in enumerate(WAYS):
        mine = [r for r in rows if r[0] == way]
        if until:
            print(f"  {way}: centres and pairs {sum(r[4] for r in mine) / count:.0f} turns")
            continue
        table([r[1:5] for r in mine], "the app, " + way)
        table([p[k] for p in python], f"solve_test.py, A {('short', 'long')[k]}")
        used = sum((r[5] for r in mine), Counter())
        print(f"      for one cube: " + ", ".join(f"{a} {b / count:.1f}" for a, b in used.most_common()) + f"; the whole cube turned {sum(r[6] for r in mine) / count:.0f} times; A with one up {sum(r[7] == 1 for r in mine)}, three up {sum(r[7] == 3 for r in mine)}")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["broken"]:
        from broken import main
        sys.exit(main())
    sys.exit(run(a[0], int(a[1]), "pairs" if a[2:] == ["pairs"] else None))
