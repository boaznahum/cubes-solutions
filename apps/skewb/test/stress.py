"""The stress test: the app's own solution (src/engine.js) against the guide's model.py.
The solution gets only the page, the step, and the 30 colours. The model turns the Skewb, and after EVERY case a referee checks that the
case did what the guide says, and that everything that was done is still done. It fails too when no case fits, or after 60 answers (a circle).
    python3 test/stress.py SEED N          # N random Skewbs, a third of them with the first step done
    python3 test/stress.py broken          # is the test strict? Spoils the page in many ways: each must be found"""
import json, multiprocessing as mp, os, random, subprocess, sys, tempfile, time  # noqa: E401
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cube_model import M, squares  # noqa: E402

PAGE = os.path.join(HERE, "..", "..", "..", "guides", "skewb", "index.html")
STEPS = ["white", "yellow", "top", "sides"]
LETTER = {c: f for f, c in zip((M.U, M.D, M.F, M.B, M.R_, M.L_), "YWBGRO")}
SIDES, WHOLE = (M.F, M.R_, M.B, M.L_), {"y", "y'", "y2", "side"}


def corners(st):
    """Every corner with its place and how it is turned."""
    return {p: c for p, c in st.items() if p[0] != p[1]}


def right(st, faces):
    """The faces whose centre has the colour of the corners round it."""
    return [f for f in faces if len({st[(c, f)] for c in M.CORNERS if M.dot(c, f) > 0}) == 1 and st[(f, f)] == M.f_colour(st, f)]


def done(step, st):
    """Is this step's goal reached, and those of all steps before it?"""
    if step == "sides":
        return M.is_solved(st)
    return M.white_face_done(st) and (step == "white" or M.yellow_up(st) == 4) and (step != "top" or st[(M.U, M.U)] == M.U)


def white_row(st):
    """The white corners that are down and match the one beside them, as sets of colours."""
    ok = [c for c in M.BOTTOM if st[(c, M.D)] == M.D]
    return {frozenset(M.colours_of(st, c)) for c in ok}


def referee(step, was, now, hit):
    """One case was played: what is wrong, or ''."""
    case = hit["rule"]["case"]
    if step == "white":
        piece = {LETTER[c] for c in hit["piece"]}
        at = M.piece_at(now, piece)
        if now[(M.D, M.D)] != M.D:
            return "the white centre is not at the bottom"
        side = was[(M.DLF, M.F)]                                    # the corner beside the empty place must stay
        if hit["done"] and (now[(M.DLF, M.D)] != M.D or now[(M.DLF, M.F)] != side):
            return "the corner that was done is broken"
        if hit["done"] > 1 and not {frozenset(M.colours_of(was, c)) for c in (M.DLF, M.DLB, M.DRB)[:hit["done"]]} <= white_row(now):
            return "a corner that was done is broken"
        if case == "back":
            return "" if at in M.TOP else "the corner is not on top"
        if at != M.DRF:
            return "the corner is not at the bottom front right"
        if case == "bring":
            return ""
        if now[(M.DRF, M.D)] != M.D:
            return "white does not face down"
        return "" if not hit["done"] or now[(M.DRF, M.F)] == side else "the side colours do not match"
    if step == "yellow":
        if not M.white_face_done(now):
            return "the white face is broken"
        return "" if M.yellow_up(now) == {"two-up": 0, "none-up": 4}[case] else "not two, none, all four"
    # steps 3 and 4: no corner may move. After the star the Skewb is turned half round, so turn it back
    back = M.run("y2", now)
    if corners(back) != corners(was):
        return "a corner has moved"
    if step == "top":
        return "" if now[(M.U, M.U)] == M.U else "the yellow centre is not on top"
    if case == "star-one":
        return "" if M.is_solved(now) else "not solved"
    n = len(right(M.run("side", now), SIDES))
    return "" if n == 1 else f"{n} centres match, not one"


class Solution:
    def __init__(self, page):
        self.p = subprocess.Popen(["node", os.path.join(HERE, "ask.mjs"), page], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)

    def ask(self, step, st, mine):
        try:
            self.p.stdin.write(json.dumps({"step": step, "squares": squares(st), "mine": mine}) + "\n")
            self.p.stdin.flush()
        except BrokenPipeError:
            pass
        return json.loads(self.p.stdout.readline())


def solve(bot, st):
    """-> (end, the cases that were played, number of turns)"""
    used, turns, asked = [], 0, 0
    st = M.hold_white_down(st)
    for step in STEPS:
        mine = None
        while True:
            hit, asked = bot.ask(step, st, mine), asked + 1
            if asked > 60:
                return f"{step}: in a circle", used, turns
            if hit["do"] == "none":
                return f"{step}: no case fits", used, turns
            if hit["do"] == "done":
                break
            mine, moves = hit.get("mine"), hit["moves"]
            if not moves or hit["do"] == "hold" and (len(moves) > 1 or moves[0] not in WHOLE or moves[0] == "side" and step != "sides"):
                return f"{step}: {hit['do']} with {moves}", used, turns
            now = M.run(" ".join(moves), st)
            turns += sum(m not in WHOLE for m in moves)
            if hit["do"] == "case":
                r = hit["rule"]
                used.append(" ".join(r.get(k, "") for k in ("case", "at", "shows")).strip())
                bad = referee(step, st, now, hit)
                if bad:
                    return f"{step}: {r['case']}: {bad}", used, turns
            st = now
        if not done(step, st):
            return f"{step}: over, but the goal is not reached", used, turns
    return "finished", used, turns


BOT = {}


def job(a):
    page, seed, i = a
    if page not in BOT:
        BOT[page] = Solution(page)
    rng = random.Random(f"{seed}:{i}")
    st = M.run(M.scramble(rng, 30))
    if i % 3 == 0:                                                   # partly solved: the steps after the first are seen more often
        for _ in range(8):
            st = M.run(rng.choice(M.TURNS) + " " + rng.choice([M.SLEDGE, M.STAR]), M.step1(M.hold_white_down(st)))
    try:
        return i, *solve(BOT[page], st)
    except json.JSONDecodeError:                                     # the page can't be read: the app says so too
        del BOT[page]
        return i, "the page can't be read", [], 0


def run(pool, page, seed, n):
    return pool.map(job, [(page, seed, i) for i in range(n)], chunksize=4)


ROW, STAR = "R' L R L'", "<code>R' L R L'</code>, turn half round, <code>R' L R L'</code>"


def of(mark, a, b):
    """In the element with this mark, a becomes b."""
    def spoil(s):
        i = s.index(mark)
        j = s.index(a, i)
        assert j - i < 200, (mark, a)
        return s[:j] + b + s[j + len(a):]
    return spoil


SPOILS = [                                                           # (what, how): each must make the test fail
    ("step 1: Right up instead of Right down brings the corner", of('data-case="bring" data-at="ULF"', "Right down", "Right up")),
    ("step 1: Right down instead of Right up brings the corner", of('data-case="bring" data-at="URB"', "Right up", "Right down")),
    ("step 1: a Left turn brings the corner", of('data-case="bring" data-at="ULF"', "Right down", "Left down")),
    ("step 1: the two places on top mixed up", lambda s: s.replace('data-at="ULF"', "\0").replace('data-at="URB"', 'data-at="ULF"').replace("\0", 'data-at="URB"')),
    ("step 1: not turned back after the corner at the back", of('data-case="back"', ", turn half round back", "")),
    ("step 1: the corner at the back is gone", lambda s: s.replace(' data-case="back" data-at="DLB"', "")),
    ("step 1: white in front and on the right mixed up", lambda s: s.replace('data-shows="white F"', "\0").replace('data-shows="white R"', 'data-shows="white F"').replace("\0", 'data-shows="white R"')),
    ("step 1: a move of the twist left out, front", of('data-shows="white F"', "L R L' R'", "L R L'")),
    ("step 1: a move of the twist left out, right", of('data-shows="white R"', "R L R' L'", "L R' L'")),
    ("step 1: a twist with a wrong turn", of('data-shows="white F"', "L R L' R'", "L R' L' R")),
    ("step 2: no yellow on top, a wrong turn", of('data-case="none-up"', ROW, "R' L R' L'")),
    ("step 2: no yellow on top, the other way round", of('data-case="none-up"', ROW, "L R' L' R")),
    ("step 2: two on top, the other way round", of('data-case="two-up"', ROW, "L R' L' R")),
    ("step 2: two on top, a move left out", of('data-case="two-up"', ROW, "R' L R")),
    ("step 2: two on top is gone", lambda s: s.replace(' data-case="two-up" data-shows="yellow F"', "")),
    ("step 3: no half round between", of('data-case="star-top"', STAR, STAR.replace(", turn half round,", ","))),
    ("step 3: only the first four moves", of('data-case="star-top"', STAR, f"<code>{ROW}</code>")),
    # (not L R' L' R: twice, with the half round between, it does the same as the star; model.py checks that)
    ("step 3: a wrong turn", of('data-case="star-top"', STAR, STAR.replace(ROW, "L R L' R'"))),
    ("step 4, one matches: a wrong turn", of('data-case="star-one"', STAR, STAR.replace(ROW, "L R L' R'"))),
    ("step 4, one matches: gone", lambda s: s.replace(' data-case="star-one"', "")),
    ("step 4, none match: only the first four moves", of('data-case="star-none"', STAR, f"<code>{ROW}</code>")),
    ("step 4, none match: gone", lambda s: s.replace(' data-case="star-none"', "")),
]


def broken(pool):
    html, ok = open(PAGE, encoding="utf-8").read(), all(x[1] == "finished" for x in run(pool, PAGE, "broken", 60))
    print("the real page:", "all finished" if ok else "FAILED")
    for what, spoil in SPOILS:
        bad = spoil(html)
        assert bad != html, f"couldn't spoil the page: {what}"
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
            f.write(bad)
        ends = Counter(x[1] for x in run(pool, f.name, "broken", 40) if x[1] != "finished")
        os.unlink(f.name)
        ok &= bool(ends)
        print(f"{'found' if ends else 'NOT FOUND'} {sum(ends.values())} of 40: {what} ({ends.most_common(1)[0][0] if ends else ''})", flush=True)
    return ok


if __name__ == "__main__":
    t0 = time.time()
    with mp.Pool() as pool:
        if sys.argv[1] == "broken":
            sys.exit(0 if broken(pool) else 1)
        got = run(pool, PAGE, sys.argv[1], int(sys.argv[2]))
    bad, t = [x for x in got if x[1] != "finished"], [x[3] for x in got]
    print(f"{len(got)} Skewbs, {len(got) - len(bad)} solved | turns {sum(t) / len(t):.0f} on average, {min(t)} to {max(t)} | cases {sum(len(x[2]) for x in got) / len(got):.1f} on average")
    uses = Counter(u for x in got for u in x[2])
    print(len(uses), "different cases played:", ", ".join(f"{k} {v}" for k, v in sorted(uses.items())))
    for x in bad[:10]:
        print("FAILED:", *x[:2])
    print(f"{time.time() - t0:.0f} s")
    sys.exit(1 if bad or len(uses) < 10 else 0)
