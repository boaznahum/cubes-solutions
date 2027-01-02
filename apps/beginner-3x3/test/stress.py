"""The stress test: the app's own solution (src/engine.js) against the guide's model.py.
The solution gets only the page, the step, and the 54 colours. The model turns the cube, and after EVERY case a referee checks that the
case did what the guide says, and that everything that was done is still done. It fails too when no case fits, or after 250 answers (a circle).
    python3 test/stress.py SEED N          # N random cubes in both ways: the guide's cases, and the beginner mode (src/simple.js)
    python3 test/stress.py broken          # is the test strict? Spoils the page in many ways: each must be found
Runs of 1000 cubes and more are the job of Boaz's session "Bandaged cube tester and watcher"."""
import json, multiprocessing as mp, os, random, re, subprocess, sys, tempfile, time  # noqa: E401
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cube_model import M, squares  # noqa: E402

PAGE = os.path.join(HERE, "..", "..", "..", "guides", "beginner-3x3", "index.html")
STEPS = ["cross", "corners", "middle", "up", "sides", "places", "twist"]
P, U, D = M.pos, M.NORMAL["U"], M.NORMAL["D"]
TOP = [P(k) for k in ("UF", "UR", "UB", "UL")]
CORNERS = [P(k) for k in ("UFR", "UBR", "UBL", "UFL")]
MIDDLE = [P(k) for k in ("FR", "BR", "BL", "FL")]
LOW = [p for p in M.PIECES if p[1] < 1 and M.kind(p) != "centre"]
FULL = {v: k for k, v in {"yellow": "Y", "white": "W", "blue": "B", "green": "G", "red": "R", "orange": "O"}.items()}


def fitting(st, ps):
    """The pieces (their colours) of these places that are right."""
    return {M.colours(st, p) for p in ps if M.fits(st, p)}


def yellow(st, ps):
    return [p for p in ps if M.col(st, p, U) == "yellow"]


def in_place(st):
    return [p for p in CORNERS if M.colours(st, p) == M.wanted(st, p)]


def done(step, st):
    """Is this step's goal reached, and those of all steps before it? (Asked at the end of every step.)"""
    white = fitting(st, TOP if step == "cross" else TOP + CORNERS)
    if step in ("cross", "corners"):
        return len(white) == (4 if step == "cross" else 8) and M.centre(st, U) == "white"
    low = len(fitting(st, LOW)) == len(LOW) and M.centre(st, U) == "yellow"
    return low and {"middle": True, "up": len(yellow(st, TOP)) == 4, "sides": len(fitting(st, TOP)) == 4,
                    "places": len(fitting(st, TOP)) == 4 and len(in_place(st)) == 4, "twist": M.solved(st)}[step]


def referee(step, was, now, hit, way, again=False):
    """One case was played: what is wrong, or ''."""
    case, piece = hit["rule"]["case"], frozenset(FULL[c] for c in hit.get("piece", ""))
    at = M.where(now, piece) if piece else None
    if [M.centre(was, n) for n in M.NORMAL.values()] != [M.centre(now, n) for n in M.NORMAL.values()]:
        return "the centres are not where they were"
    keep = {"cross": TOP, "corners": TOP + CORNERS, "middle": LOW}.get(step, LOW)
    if step != "twist" and not fitting(was, keep) <= fitting(now, keep):
        return "something that was done is broken"
    if step in ("sides", "places") and len(yellow(now, TOP)) != 4 or step == "places" and len(fitting(now, TOP)) != 4:
        return "the yellow cross is broken"
    if case == "cross-out":
        return "" if at == P("FR") else "the edge is not at the front right"
    if case == "corner-out":
        return "" if at[1] == -1 else "the corner is not at the bottom"
    if case == "corner-in" and hit["rule"]["shows"] == "white D":
        return "" if at == P("DFR") and M.col(now, at, D) != "white" else "white does not face a side now"
    if case in ("cross-in", "corner-in", "middle-in"):
        return "" if M.fits(now, at) and at == P(hit["to"]) or case == "middle-in" and M.fits(now, at) else "the piece is not in its place"
    if case == "middle-out":
        return "" if at in TOP else "the edge is not on top"
    if case == "cross-up":
        a, b = (yellow(x, TOP) for x in (was, now))
        if way == "guide":
            return "" if len(b) == 4 else "no yellow cross"
        line = len(b) == 2 and b[0][0] == -b[1][0] and b[0][2] == -b[1][2]
        ok = {"dot": line, "line": len(b) == 2 and not line, "L": len(b) == 4}[hit["shape"]]      # one sequence, that of the L (#278)
        return "" if ok and len(a) < 4 else "not dot to line, line to L, L to cross"
    if case == "sides":
        return "" if M.fits(now, P("UR")) and M.fits(now, P("UB")) else "the back edge does not fit"
    if case == "swap":
        return "" if len(fitting(now, TOP)) == 4 else "the edges do not fit"
    if case == "places-none":
        return "" if len(in_place(now)) == 1 else "no corner in its place"
    if case == "places":
        n = len(in_place(now))                                  # once or twice; the second time all four must be home
        if any(M.colours(now, P(b)) != M.colours(was, P(a)) for a, b in (("UFL", "UBR"), ("UBR", "UBL"), ("UBL", "UFL"))):
            return "the three corners did not go anticlockwise"
        return "" if P("UFR") in in_place(now) and (n == 4 or not again) else "the corners are not in their places"
    if case == "twist":
        others = CORNERS[1:]
        return "" if M.col(now, P("UFR"), U) == "yellow" and all(was[p] == now[p] for p in TOP + others) else "not only this corner turned"
    return "an unknown case: " + case


def simple_rules(step, moves, rule, way):
    """Boaz's rules (2026-12-25), whatever the page says: his moves for the cross, one swap, one corner sequence; Beginner: a white corner is taken down only at the front right, and nothing is turned on the back in the cross."""
    text = " ".join(moves)
    if rule["case"] == "corner-out" and way == "simple":
        return "" if text == "R' D' R" else "a corner is taken down with " + text
    if step == "cross":
        white, place = rule.get("shows", " ")[-1], rule["at"]
        ok = {" ".join(x for x in (t, M.CROSS_OUT, M.inverse(t)) if x) for t in ("", "U", "U2", "U'")} if rule["case"] == "cross-out" else {M.CROSS_CASES.get((place, white))}
        if way == "guide":
            ok |= {{("BR", "R"): M.CROSS_BACK_RIGHT_ADV, ("BL", "L"): M.CROSS_BACK_LEFT_ADV}.get((place, white))}
        return "" if text in ok else "not the moves of the cross: " + text
    if step == "sides":
        s = M.SWAP
        return "" if text in (s, f"U' {s} U", f"{s} U' {s} U") else "not the swap: " + text
    return "" if step != "places" or text == M.CYCLE else "not the corner sequence: " + text


class Solution:
    def __init__(self, page, way):
        self.p = subprocess.Popen(["node", os.path.join(HERE, "ask.mjs"), page, way], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)

    def ask(self, step, st, mine):
        self.p.stdin.write(json.dumps({"step": step, "squares": squares(st), "mine": mine}) + "\n")
        self.p.stdin.flush()
        return json.loads(self.p.stdout.readline())


def solve(bot, st, way):
    """-> (end, the cases that were played, number of turns)"""
    used, turns, asked, rounds = [], 0, 0, 0
    st = M.run("x2", st)                                        # white on top
    for step in STEPS:
        mine = None
        while True:
            hit, asked = bot.ask(step, st, mine), asked + 1
            if asked > 250:
                return f"{step}: in a circle", used, turns
            if hit["do"] == "none":
                return f"{step}: no case fits", used, turns
            if hit["do"] == "done":
                break
            mine, moves = hit.get("piece"), hit.get("before", []) + hit["moves"] + hit.get("after", [])
            if not moves or hit["do"] == "hold" and any(m[0] not in "xy" for m in moves) or hit["do"] == "set" and any(m[0] not in "UD" for m in moves):
                return f"{step}: {hit['do']} with {moves}", used, turns
            if step == "twist" and hit["do"] == "hold":
                return "twist: the whole cube was turned", used, turns
            now, turns = M.run(" ".join(moves), st), turns + len(moves)
            if hit["do"] == "case":
                r = hit["rule"]
                bad = referee(step, st, now, hit, way, rounds > 0) or simple_rules(step, moves, r, way)
                used.append(" ".join([r["case"], r.get("at", ""), r.get("shows", ""), r.get("to", ""), r.get("top", "")]).strip() or r["case"])
                if bad:
                    return f"{step}: {r['case']}: {bad}", used, turns
                rounds = rounds + 1 if r["case"] == "places" else 0
                if rounds > 2:
                    return "places: played too often", used, turns
            st = now
        if not done(step, st):
            return f"{step}: over, but the goal is not reached", used, turns
    return "finished", used, turns


BOT = {}


def job(a):
    page, way, seed, i = a
    if (page, way) not in BOT:
        BOT[page, way] = Solution(page, way)
    rng = random.Random(f"{seed}:{i}")
    st = M.run(" ".join(rng.choice("UDLRFB") + rng.choice(["", "'", "2"]) for _ in range(30)))
    try:
        return way, i, *solve(BOT[page, way], st, way)
    except json.JSONDecodeError:                                # the page can't be read: the app says so too
        del BOT[page, way]
        return way, i, "the page can't be read", [], 0


def run(pool, page, seed, n, ways=("guide", "simple")):
    return pool.map(job, [(page, w, seed, i) for i in range(n) for w in ways], chunksize=4)


def swapped(a, b):
    return lambda s: s.replace(a, "\0").replace(b, a).replace("\0", b)


SPOILS = [                                                      # (what, how): each must make the test fail
    ("step 1: F and F' mixed up", swapped('data-case="cross-in" data-at="FR" data-shows="white R"', 'data-case="cross-in" data-at="FL" data-shows="white L"')),
    ("step 1: white down and white in front mixed up", swapped('data-at="DF" data-shows="white D"', 'data-at="DF" data-shows="white F"')),
    ("step 1: R and R' mixed up, front right", lambda s: s.replace("data-case=\"cross-in\" data-at=\"FR\" data-shows=\"white F\">U' R U<", "data-case=\"cross-in\" data-at=\"FR\" data-shows=\"white F\">U' R' U<")),
    ("step 1: R' and R mixed up, back right", lambda s: s.replace("data-case=\"cross-in\" data-at=\"BR\" data-shows=\"white B\">U' R' U<", "data-case=\"cross-in\" data-at=\"BR\" data-shows=\"white B\">U' R U<")),
    ("step 1: B and B' mixed up, back right", lambda s: s.replace("data-case=\"cross-in\" data-at=\"BR\" data-shows=\"white R\">U2 B U2<", "data-case=\"cross-in\" data-at=\"BR\" data-shows=\"white R\">U2 B' U2<")),
    ("step 1: B' and B mixed up, back left", lambda s: s.replace("data-case=\"cross-in\" data-at=\"BL\" data-shows=\"white L\">U2 B' U2<", "data-case=\"cross-in\" data-at=\"BL\" data-shows=\"white L\">U2 B U2<")),
    ("step 1, Beginner: the cube is turned the wrong way", lambda s: s.replace("data-case=\"cross-turn\" data-at=\"BR\" data-shows=\"white R\"><code>y</code>", "data-case=\"cross-turn\" data-at=\"BR\" data-shows=\"white R\"><code>y'</code>")),
    ("step 1, Beginner: the cube is not turned back", lambda s: s.replace("<code>U2 L' U2</code>, and turn the cube back: <code>y</code>", "<code>U2 L' U2</code>")),
    ("step 1, Beginner: only the back moves are there", lambda s: s.replace('data-case="cross-turn" data-at="BR" data-shows="white R"', "")),
    ("step 1: the last turn of the top left out, front left", lambda s: s.replace("data-case=\"cross-in\" data-at=\"FL\" data-shows=\"white F\">U L' U'<", "data-case=\"cross-in\" data-at=\"FL\" data-shows=\"white F\">U L'<")),
    ("step 1: the last turn of the top left out, back", lambda s: s.replace("data-case=\"cross-in\" data-at=\"BR\" data-shows=\"white R\">U2 B U2<", "data-case=\"cross-in\" data-at=\"BR\" data-shows=\"white R\">U2 B<")),
    ("step 1: R instead of R' takes the edge down", lambda s: s.replace("data-to=\"FR\">R'<", "data-to=\"FR\">R<")),
    ("step 1: the second part of the bottom case left out", lambda s: s.replace("</code> takes it to the front right, then <code>U' R U</code>", "</code> takes it to the front right")),
    ("step 2: a move left out", lambda s: s.replace("data-shows=\"white F\">D' R' D R<", "data-shows=\"white F\">D' R' D<")),
    ("step 2: the back right corner is not taken down", lambda s: s.replace("B' D' B<", "B' D B'<")),
    ("step 2: white facing down gone", lambda s: s.replace('data-case="corner-in" data-at="DFR" data-shows="white D"', "")),
    ("step 3: left and right mixed up", swapped('data-at="UF" data-to="FR"', 'data-at="UF" data-to="FL"')),
    ("step 3: the stuck edge gone", lambda s: s.replace('data-case="middle-out" data-at="FR"', "")),
    ("step 4a: the line with a wrong turn", lambda s: s.replace("data-top=\"UL UR\"><code>F R U R' U' F'", "data-top=\"UL UR\"><code>F R U R' U F'")),
    ("step 4a: the L held wrong", lambda s: s.replace('data-top="UB UL"', 'data-top="UF UR"')),
    ("step 4b: the swap without its last move", lambda s: s.replace("U2 R' U</pre>", "U2 R'</pre>")),
    ("step 4b: left and front mixed up", swapped('data-case="sides" data-at="UL"', 'data-case="sides" data-at="UF"')),
    ("step 5: the sequence with a wrong turn", lambda s: s.replace("data-case=\"places\" data-at=\"UFR\">U R U' L' U R' U' L", "data-case=\"places\" data-at=\"UFR\">U R U' L' U R' U L")),
    ("step 5: the reverse sequence instead of the right one", lambda s: s.replace("data-case=\"places\" data-at=\"UFR\">U R U' L' U R' U' L", "data-case=\"places\" data-at=\"UFR\">L' U R U' L U R' U'")),
    ("step 5: the reverse sequence when no corner is in its place", lambda s: s.replace("data-case=\"places-none\">U R U' L' U R' U' L", "data-case=\"places-none\">L' U R U' L U R' U'")),
    ("step 6: yellow in front only once", lambda s: s.replace('data-times="2"', 'data-times="1"')),
]


def broken(pool):
    html, ok = open(PAGE, encoding="utf-8").read(), all(x[2] == "finished" for x in run(pool, PAGE, "broken", 40))
    print("the real page:", "all finished" if ok else "FAILED")
    for what, spoil in SPOILS:
        bad = spoil(html)
        assert bad != html, f"couldn't spoil the page: {what}"
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
            f.write(bad)
        ends = Counter(x[2] for x in run(pool, f.name, "broken", 25) if x[2] != "finished")
        os.unlink(f.name)
        ok &= bool(ends)
        print(f"{'found' if ends else 'NOT FOUND'} {sum(ends.values())} of 50: {what} ({ends.most_common(1)[0][0] if ends else ''})", flush=True)
    return ok


if __name__ == "__main__":
    t0 = time.time()
    with mp.Pool() as pool:
        if sys.argv[1] == "broken":
            sys.exit(0 if broken(pool) else 1)
        got = run(pool, PAGE, sys.argv[1], int(sys.argv[2]))
    bad = [x for x in got if x[2] != "finished"]
    for way, name in (("guide", "the guide's cases"), ("simple", "beginner mode")):
        mine = [x for x in got if x[0] == way]
        t = [x[4] for x in mine]
        print(f"{name}: {len(mine)} cubes, {sum(x[2] == 'finished' for x in mine)} solved | turns {sum(t) / len(t):.0f} on average, {min(t)} to {max(t)} | cases {sum(len(x[3]) for x in mine) / len(mine):.1f} on average")
    uses = Counter(u for x in got for u in x[3])
    print(len(uses), "different cases played:", ", ".join(f"{k} {v}" for k, v in sorted(uses.items())))
    for x in bad[:10]:
        print("FAILED:", *x[:3])
    print(f"{time.time() - t0:.0f} s")
    sys.exit(1 if bad else 0)
