"""The stress test: the app's own solution (src/engine.js) against the guide's model.py.
The solution gets only the page, the step, the 24 colours, and what it said to keep in mind. The model turns the cube, and after EVERY case a referee
checks that the case did what the guide says, and that everything that was done is still done. After Step 1 the cube must also be the one that the
guide's own Solver makes. It fails too when no case fits, or after 100 answers (a circle).
    python3 test/stress.py SEED N          # N random cubes
    python3 test/stress.py broken          # is the test strict? Spoils the page and the solution in many ways: each must be found
Runs of 1000 cubes and more: ask the 2x2 QA."""
import json, multiprocessing as mp, os, random, shutil, subprocess, sys, tempfile, time  # noqa: E401
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cube_model import M, squares  # noqa: E402

APP = os.path.abspath(os.path.join(HERE, ".."))
PAGE = os.path.abspath(os.path.join(APP, "..", "..", "guides", "2x2", "index.html"))
STEPS = ["first", "next", "places", "twist"]
P, N = M.pos, M.NORMAL
TOP, LOW = ["UFR", "UBR", "UBL", "UFL"], ["DFR", "DBR", "DBL", "DFL"]
FULL = {v: k for k, v in {"yellow": "Y", "white": "W", "blue": "B", "green": "G", "red": "R", "orange": "O"}.items()}


def see(st, at, face):
    return M.col(st, P(at), N[face])


def rows(st):
    """All rows of white corners on top that fit side by side: their colours."""
    up = [see(st, k, "U") == "white" for k in TOP]
    side = {("UFL", "UFR"): "F", ("UFR", "UBR"): "R", ("UBR", "UBL"): "B", ("UBL", "UFL"): "L"}
    fits = {a: up[TOP.index(a)] and up[TOP.index(b)] and see(st, a, f) == see(st, b, f) for (a, b), f in side.items()}
    out = []
    for k in [k for k in TOP if up[TOP.index(k)]]:
        now = [k]
        while len(now) < 4 and fits[now[-1]]:
            now.append(next(b for a, b in side if a == now[-1]))
        out.append({M.colours(st, P(k)) for k in now})
    return out


def layer(st, face, places, colour):
    """The whole layer done: this colour on its face, and one colour in its row of each side."""
    return all(see(st, k, face) == colour for k in places) and all(len({see(st, k, f) for k in places if f in k}) == 1 for f in "FRBL")


def in_place(st):
    return [k for k in TOP if M.colours(st, P(k)) - {"yellow"} == M.colours(st, P("D" + k[1:])) - {"white"}]


def done(step, st):
    """Is this step's goal reached, and what was done before it? (Asked at the end of every step.)"""
    if step == "first":
        return see(st, "UFL", "U") == "white"
    if step == "next":
        return layer(st, "U", TOP, "white")
    return M.solved(st) if step == "twist" else layer(st, "D", LOW, "white") and len(in_place(st)) == 4


def referee(step, was, now, hit, ready, again):
    """One case was played: what is wrong, or ''. ready: the corners that are done in Step 1."""
    case, piece = hit["rule"]["case"], frozenset(FULL[c] for c in hit.get("piece", ""))
    at = next((k for k in TOP + LOW if M.colours(now, P(k)) == piece), None)
    if case.startswith("corner"):
        for k in TOP:
            if M.colours(was, P(k)) in ready and was[P(k)] != now[P(k)]:
                return "a corner that was done has moved"
        if case == "corner-out":
            return "" if at in LOW else "the corner is not at the bottom"
        if hit["rule"]["shows"] == "white D":
            return "" if at == "DFR" and see(now, at, "D") != "white" else "white does not face a side now"
        return "" if at == "UFR" and see(now, at, "U") == "white" and see(now, at, "F") == see(now, "UFL", "F") else "the corner is not in its place"
    if step == "places" and not layer(now, "D", LOW, "white"):
        return "the first layer is broken"
    before, after = in_place(was), in_place(now)
    if case == "places":                                        # one is in its place, at the front right; the other three go round, once or twice
        if before != ["UFR"]:
            return "not one corner in its place, at the front right"
        if any(M.colours(now, P(b)) != M.colours(was, P(a)) for a, b in (("UFL", "UBR"), ("UBR", "UBL"), ("UBL", "UFL"))):
            return "the three corners did not go anticlockwise"
        return "" if len(after) == 4 or after == ["UFR"] and not again else "the corners are not in their places"
    if case.startswith("places-"):
        wrong, across = set(TOP) - set(before), set(before) in ({"UFR", "UBL"}, {"UFL", "UBR"})
        if len(before) != 2:
            return "not two corners in their places"
        if case == "places-swap" and not across:
            return "" if wrong == {"UFL", "UFR"} and len(after) == 4 else "the two swapped ones were not in front, or are not swapped back"
        if case == "places-swap":                               # from any side; after it a turn of the top brings two side by side
            return "" if any(len(in_place(M.run(u, now))) == 2 for u in ("", "U", "U2", "U'")) else "no two corners after it"
        if case == "places-parity":                             # the front right one stays, the two at the left change places; then all are right, or only that one
            if "UFR" not in before or any(M.colours(now, P(b)) != M.colours(was, P(a)) for a, b in (("UFR", "UFR"), ("UBR", "UBR"), ("UFL", "UBL"), ("UBL", "UFL"))):
                return "no corner in its place at the front right, or not the two at the left were swapped"
            return "" if len(after) == 4 or after == ["UFR"] else "still parity after it"
    if case == "twist":
        return "" if see(now, "UFR", "U") == "yellow" and all(was[P(k)] == now[P(k)] for k in TOP[1:]) else "not only this corner turned"
    return "an unknown case: " + case


def purpose(step, now, hit, ready, way):
    """The cube or a layer was turned to bring something somewhere: is it there now? What is wrong, or ''."""
    piece = frozenset(FULL[c] for c in hit.get("piece", ""))
    at = next((k for k in TOP + LOW if M.colours(now, P(k)) == piece), None)
    if step == "first":
        return "" if at == "UFL" and see(now, at, "U") == "white" else "the first corner is not at the top front left"
    if step == "next" and hit["do"] == "set":
        return "" if at == "DFR" else "the corner is not below its place"
    if step == "next" and hit.get("out"):
        return "" if at == "UFR" else "the corner is not at the top front right"
    if step == "next":
        return "" if M.colours(now, P("UFL")) in ready and M.colours(now, P("UFR")) not in ready else "not a done corner at the front left and an open place beside it"
    if step == "places" and hit["do"] == "hold":
        return "" if hit.get("over") or ("UFR" in in_place(now) if way == "beginner" else set(in_place(now)) == {"UBR", "UBL"}) else "held the wrong way"
    if step == "places" and way == "beginner":
        return "" if in_place(now) else "no corner is in its place after the turn of the top"
    if step == "twist":
        return "" if (see(now, "UFR", "F") == see(now, "DFR", "F") if hit.get("last") else see(now, "UFR", "U") != "yellow") else "the top was turned to the wrong place"
    return ""


class Solution:
    def __init__(self, page, app):
        self.p = subprocess.Popen(["node", os.path.join(app, "test", "ask.mjs"), page], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)

    def ask(self, step, st, mine, way):
        self.p.stdin.write(json.dumps({"step": step, "squares": squares(st), "mine": mine, "way": way}) + "\n")
        self.p.stdin.flush()
        return json.loads(self.p.stdout.readline())


def solve(bot, st, way):
    """-> (end, the cases that were played, number of turns)"""
    used, turns, asked = [], 0, 0
    for step in STEPS:
        mine, rounds, others, ready = None, 0, 0, set()
        if step == "next":
            ready = {M.colours(st, P("UFL"))}
            own = M.Solver(st)                                  # the guide's own way, from the same first corner
            own.white_layer(M.colours(st, P("UFL")))
        while True:
            hit, asked = bot.ask(step, st, mine, way), asked + 1
            if asked > 100:
                return f"{step}: in a circle", used, turns
            if hit["do"] == "none":
                return f"{step}: no case fits", used, turns
            if step == "first" and hit["do"] == "done" and hit["row"] < max(map(len, rows(st))):
                return "first: a longer row was there", used, turns
            mine = hit.get("mine")
            if step == "next":                                  # what the reader keeps in mind must be true
                ready = {frozenset(FULL[c] for c in p) for p in mine["done"]}
                if not any(ready <= r for r in rows(st)):
                    return "next: a corner is called done and is not", used, turns
            if hit["do"] == "done":
                break
            moves = hit["moves"]
            if not moves or hit["do"] == "hold" and any(m[0] not in "xyz" for m in moves) or hit["do"] == "set" and any(m[0] != ("D" if step == "next" else "U") for m in moves):
                return f"{step}: {hit['do']} with {moves}", used, turns
            if step == "first" and hit["do"] != "hold" or step == "twist" and hit["do"] == "hold":
                return f"{step}: {hit['do']} is not allowed here", used, turns
            now = M.run(" ".join(moves), st)
            if hit["do"] != "hold":
                turns += len(moves)
            if hit["do"] != "case":
                bad = purpose(step, now, hit, ready, way)
                if bad:
                    return f"{step}: {bad}", used, turns
            if hit["do"] == "case":
                r = hit["rule"]
                bad = referee(step, st, now, hit, ready, rounds > 0)
                used.append(" ".join(x for x in (r["case"], r.get("at", ""), r.get("shows", "")) if x))
                if bad:
                    return f"{step}: {r['case']}: {bad}", used, turns
                rounds = rounds + 1 if r["case"] == "places" else 0
                others += r["case"].startswith("places-")
                if rounds > 2 or others > (2 if way == "advanced" else 1):
                    return "places: played too often", used, turns
            st = now
        if not done(step, st):
            return f"{step}: over, but the goal is not reached", used, turns
        if step == "next" and st != own.st:
            return "next: another cube than the guide's Solver makes", used, turns
    return "finished", used, turns


BOT, WAYS = {}, ("beginner", "advanced")                          # every cube both ways


def job(a):
    page, app, seed, i, way = a
    if (page, app) not in BOT:
        BOT[page, app] = Solution(page, app)
    rng = random.Random(f"{seed}:{i}")
    st = M.run(" ".join(rng.choice("UDLRFB") + rng.choice(["", "'", "2"]) for _ in range(rng.choice((2, 5, 25)) if i % 5 == 0 else 25)))
    try:
        return i, *solve(BOT[page, app], st, way)
    except (json.JSONDecodeError, BrokenPipeError):             # the page can't be read: the app says so too
        del BOT[page, app]
        return i, "the page can't be read", [], 0


def run(pool, page, seed, n, app=APP):
    return pool.map(job, [(page, app, seed, i, way) for i in range(n) for way in WAYS], chunksize=5)


def put(a, b):
    def spoil(s):
        assert s.count(a) == 1, f"{s.count(a)} times: {a}"
        return s.replace(a, b)
    return spoil


def swapped(a, b):
    return lambda s: s.replace(a, "\0").replace(b, a).replace("\0", b)


SPOILS = [                                                      # the page: (what, how): each must make the test fail
    ("step 1: white in front and on the right mixed up", swapped('data-shows="white F"', 'data-shows="white R"')),
    ("step 1: a move left out, white in front", put("D' R' D R</code>.</li>", "D' R' D</code>.</li>")),
    ("step 1: a wrong turn, white on the right", put('data-shows="white R">D F D\' F\'', 'data-shows="white R">D F D F\'')),
    ("step 1: white facing down gone", put(' data-case="corner-in" data-at="DFR" data-shows="white D"', "")),
    ("step 1: white facing down, D the wrong way", put("R' D2 R D</code>", "R' D2 R D'</code>")),
    ("step 1: taken down with R instead of R'", put("R' D' R</code>", "R D' R'</code>")),
    ("step 1: not taken down at all", put(' data-case="corner-out" data-at="UFR"', "")),
    ("step 2: a wrong turn", put('data-case="places" data-at="UFR">U R U\' L\' U R\' U\' L', 'data-case="places" data-at="UFR">U R U\' L\' U R\' U L')),
    ("step 2: the sequence backwards", put('data-case="places" data-at="UFR">U R U\' L\' U R\' U\' L', 'data-case="places" data-at="UFR">L\' U R U\' L U R\' U\'')),
    ("step 2, parity: U between, not U2", put('data-case="places-parity" data-at="UFR">U R U\' L\' U R\' U\' L U2', 'data-case="places-parity" data-at="UFR">U R U\' L\' U R\' U\' L U')),
    ("step 2, parity: the last turn gone", put("U R U' L' U R' U' L U'</code>", "U R U' L' U R' U' L</code>")),
    ("step 2, parity: its mark gone", put(' data-case="places-parity" data-at="UFR"', "")),
    ("advanced: a wrong turn", put('data-case="places-swap">R\' F R\' B2', 'data-case="places-swap">R\' F R\' B')),
    ("advanced: the last turn gone", put('data-case="places-swap">R\' F R\' B2 R F\' R\' B2 R2 U\'', 'data-case="places-swap">R\' F R\' B2 R F\' R\' B2 R2')),
    ("step 3: yellow in front only once", put(' data-times="2"', "")),
    ("step 3: right and in front mixed up", swapped('data-shows="yellow R"', 'data-shows="yellow F" ')),
    ("step 3: a move left out", lambda s: s.replace('data-shows="yellow R">(R\' D\' R D)', 'data-shows="yellow R">(R\' D\' R)')),
]
ENGINE = [                                                      # the solution itself: (what, how)
    ("1a: the shortest row, not the longest", put("Math.max(...all.map", "Math.min(...all.map")),
    ("1a: held a quarter turn wrong", put("moves: [tilt, turn('y', n)]", "moves: [tilt, turn('y', n + 1)]")),
    ("1b: any other white corner is next", put("p.includes('W') && p.includes(front)", "p.includes('W')")),
    ("1b: after taking down, any done corner at the front left", put("&& !done.includes(name(p))), about", "), about")),
    ("1b: D the wrong way", put("(layer, layer === 'D' ? 4 - n : n)", "(layer, n)")),
    ("2: a corner with one colour the same counts", put("name(up).replace('Y', '') === name(low).replace('W', '')", "[...name(up)].some(c => name(low).includes(c))")),
    ("2: two side by side, held a quarter turn wrong, advanced", put("(k + 3) % 4;", "k;")),
    ("2: one corner, held a quarter turn wrong, beginner", put("hold(TOP.indexOf(one)", "hold(TOP.indexOf(one) + 1")),
    ("2: parity taken for none of the three", put("right.length === 1 ? rule('places', 'UFR')", "right.length < 3 ? rule('places', 'UFR')")),
    ("2: two across taken for side by side", put("if (k < 0)", "if (k < -1)")),
    ("2: the top turned the wrong way", put("bring('U', n), ...about, from", "bring('U', n + 1), ...about, from")),
    ("2: counted only twice", put("turned < 3", "turned < 1")),
    ("3: the sides at the end not matched", put("k ? { do: 'set', moves: bring('U', k), last: true } : { do: 'done' }", "{ do: 'done' }")),
]


def broken(pool):
    html, js, ok = open(PAGE, encoding="utf-8").read(), open(os.path.join(APP, "src", "engine.js"), encoding="utf-8").read(), all(x[1] == "finished" for x in run(pool, PAGE, "broken", 40))
    print("the real page:", "all finished" if ok else "FAILED")
    with tempfile.TemporaryDirectory() as folder:
        jobs = []
        for n, (what, spoil) in enumerate([*SPOILS, *ENGINE]):
            page, app, text = PAGE, APP, html if n < len(SPOILS) else js
            bad = spoil(text)
            assert bad != text, f"couldn't spoil: {what}"
            if n < len(SPOILS):
                page = os.path.join(folder, f"{n}.html")
            else:
                app = os.path.join(folder, str(n))
                for d in ("src", "test"):
                    shutil.copytree(os.path.join(APP, d), os.path.join(app, d), ignore=shutil.ignore_patterns("__pycache__", "sets"))
                shutil.copy(os.path.join(APP, "package.json"), app)
            with open(page if n < len(SPOILS) else os.path.join(app, "src", "engine.js"), "w", encoding="utf-8") as f:
                f.write(bad)
            jobs.append((what, page, app))
        for what, page, app in jobs:
            ends = Counter(x[1] for x in run(pool, page, "broken", 60, app) if x[1] != "finished")
            ok &= bool(ends)
            print(f"{'found' if ends else 'NOT FOUND'} {sum(ends.values())} of {60 * len(WAYS)}: {what} ({ends.most_common(1)[0][0] if ends else ''})", flush=True)
    return ok


if __name__ == "__main__":
    t0 = time.time()
    with mp.Pool() as pool:
        if sys.argv[1] == "broken":
            sys.exit(0 if broken(pool) else 1)
        got = run(pool, PAGE, sys.argv[1], int(sys.argv[2]))
    bad, t = [x for x in got if x[1] != "finished"], [x[3] for x in got]
    print(f"{len(got)} cubes, {len(got) - len(bad)} solved | turns {sum(t) / len(t):.1f} on average, {min(t)} to {max(t)} | cases {sum(len(x[2]) for x in got) / len(got):.1f} on average")
    uses = Counter(u for x in got for u in x[2])
    print(len(uses), "different cases played:", ", ".join(f"{k} {v}" for k, v in sorted(uses.items())))
    for x in bad[:10]:
        print("FAILED:", *x[:2])
    print(f"{time.time() - t0:.0f} s")
    sys.exit(1 if bad else 0)
