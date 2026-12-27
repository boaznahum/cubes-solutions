"""The stress test of step 2: the app's own solution (src/engine.js) against the guide's model of the cube.
The solution gets only the page and where the 8 long tiles lie. The model turns the cube, and after EVERY case a referee checks that the
case did what the page says: no blocked turn; the orange tile stands in the cyan slot (case 10: in the purple one) and no tile came down
(case 10: only the purple one); cases without a slot: the orange tile lies flat on white now, nothing came down;
every other tile that was up is still in its own slot; the yellow layer is whole. It fails too when no case fits, or after 60 cases (a circle).
    python3 test/stress.py SEED N [OUT.txt] [--page PAGE.html]      # Boaz's stuck cube, the 4 stuck cubes, then N fresh cubes
    python3 test/stress.py broken                                   # is the test strict? Spoils the page in several ways: each must be found
OUT.txt: one line a cube, as step2_robot.py writes it (step2_case_counts.py reads it). Big runs (1000+) are the watcher's job."""
import json
import multiprocessing as mp
import os
import re
import subprocess
import sys
import tempfile
import time
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
PAGE = os.path.join(ROOT, "guides", "bandaged-5x5", "index.html")
ARGS, sys.argv = [os.path.abspath(a) if a.endswith((".txt", ".html")) else a for a in sys.argv[1:]], [sys.argv[0], "none"]
sys.path.insert(0, os.path.join(ROOT, "tools", "bandaged-5x5"))
import step2_robot as B  # noqa: E402  (only its cube in the hand, its fresh cubes; not its Robot)
T, M = B.T, B.M
UP = {f"{f}1{c} {f}2{c}" for f in "FRBL" for c in "24"}
LIES = {9: "D", 11: "D"}                                # the cases without a slot: "the orange tile turns and lies flat on white"


class Solution:
    def __init__(self, page):
        self.p = subprocess.Popen(["node", os.path.join(HERE, "ask.mjs"), page], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

    def ask(self, cube):
        views, st = [], cube.st
        for side in range(4):
            for dw in range(4):
                c = B.Cube(st)
                assert c.turn(" ".join(["y"] * side + ["Dw"] * dw)), "a turn while looking was blocked"
                views.append(sorted(c.look()))
        self.p.stdin.write(json.dumps(views) + "\n")
        self.p.stdin.flush()
        return json.loads(self.p.stdout.readline())


def yellow(st):
    return any(T.yellow_ok(M.run(y, st) if y else st) for y, _ in B.R.F.HOLDS)


def tiles(c):
    """Where each of the 8 tiles lies: {tile: place}. The solution never sees which tile is which; the referee does."""
    loc = M.where(c.st)
    return {t: B.SEEN_AS[loc[t[0]], loc[t[1]]] for t in M.EDGE_TILES}


def referee(c, hit):
    """Plays one case; returns what is wrong, or ''."""
    assert c.turn(" ".join(["y"] * hit["side"] + ["Dw"] * hit["dw"]))
    was = tiles(c)
    orange, slot = next(t for t, at in was.items() if at == hit["tile"]), hit["free"] or hit["occupied"]
    if not c.turn(hit["moves"]):
        return "blocked"
    now = tiles(c)
    fell = [was[t] for t in was if was[t] in UP and now[t] not in UP]
    if slot and now[orange] != slot:
        return "the orange tile is not in its slot"
    if fell != ([slot] if hit["occupied"] else []):
        return "a tile came down that should stay"
    if any(now[t] != was[t] for t in was if t != orange and was[t] in UP and now[t] in UP):
        return "a tile that is up went to another slot"
    if not slot and (now[orange] in UP or now[orange] == was[orange]):
        return "the orange tile did not just turn"
    if hit["number"] in LIES and now[orange][0] != LIES[hit["number"]]:
        return "the orange tile is not where the case puts it"
    return "" if yellow(c.st) else "yellow broken"


def solve(bot, name, st):
    c, used, end = B.Cube(st), [], ""
    down = 8 - len(c.look() & UP)
    while not end and c.look() != UP:
        if len(used) == 60:
            end = "in a circle"
            break
        hit = bot.ask(c)
        if not hit:
            end = "no case fits"
            break
        end = referee(c, hit)
        used.append(hit)
    end = end or "finished"
    line = f"{name} | {down} down | {end} | " + "; ".join(
        f"after {h['side']} y, {h['dw']} Dw: {h['colour']} {h['number']}{'m' if h['mirror'] else ''}: {h['moves']}" for h in used)
    return line + ("" if end == "finished" else " | tiles now at " + ", ".join(sorted(c.look()))), end, used


BOT = {}


def job(a):
    page, seed, i = a
    if page not in BOT:
        BOT[page] = Solution(page)
    if i == 0:
        import step2_photo_cube as P
        name, st = "Boaz's stuck cube of 2026-12-22", P.build(B.MINE)
    elif i < 0:
        name, st = f"stuck cube {-i}", tuple(json.load(open(os.path.join(ROOT, "tools", "bandaged-5x5", "step2_stuck_cubes.json")))[-i - 1])
    else:
        run = T.Run(T.make("full", seed, i))
        T.step1(run)
        name, st = f"cube {seed}:{i}", run.st
    return solve(BOT[page], name, st)


def run(pool, page, seed, n):
    todo, got, t0 = [(page, seed, i) for i in [0, -1, -2, -3, -4, *range(1, n + 1)]], [], time.time()
    for k, x in enumerate(pool.imap(job, todo, chunksize=2), 1):
        got.append(x)
        if n >= 500 and (k % (len(todo) // 20) == 0 or k == len(todo)):
            print(f"[{'#' * (20 * k // len(todo)):20}] {100 * k // len(todo)}%, {(time.time() - t0) / k * (len(todo) - k):.0f} s left, "
                  f"failed so far {sum(y[1] != 'finished' for y in got)}", flush=True)
    return got


SPOILS = [                                              # (what, old, new): each must make the test fail
    ("a move left out in case 4", lambda s: re.sub(r'data-moves="Fw d Fw(&#x27;|\')"', 'data-moves="Fw d"', s)),
    ("case 4 with the wrong turn", lambda s: re.sub(r'data-moves="Fw d Fw(&#x27;|\')"', r'data-moves="Fw d2 Fw\1"', s)),
    ("red outlines gone", lambda s: re.sub(r'data-red="[^"]*"', 'data-red=""', s)),
    ("case 2 gone", lambda s: re.sub(r'<section class="s2-case[^>]*>(?:(?!</section>).)*id="step2-p2".*?</section>', "", s, flags=re.S)),
    ("case 11 gone", lambda s: re.sub(r'<section class="s2-case[^>]*>(?:(?!</section>).)*id="step2-p11".*?</section>', "", s, flags=re.S)),
    ("cyan and purple mixed up", lambda s: re.sub(r'data-free="([^"]*)" data-alsofree="([^"]*)"', r'data-free="\2" data-alsofree="\1"', s)),
]


def broken(pool):
    html, ok = open(PAGE, encoding="utf-8").read(), all(x[1] == "finished" for x in run(pool, PAGE, "broken", 60))
    print("the real page:", "all finished" if ok else "FAILED")
    for what, spoil in SPOILS:
        bad = spoil(html)
        assert bad != html, f"couldn't spoil the page: {what}"
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
            f.write(bad)
        ends = Counter(x[1] for x in run(pool, f.name, "broken", 60))
        os.unlink(f.name)
        found = sum(v for k, v in ends.items() if k != "finished")
        ok &= bool(found)
        print(f"{what}: {'found' if found else 'NOT FOUND'} {dict(ends)}")
    return ok


if __name__ == "__main__":
    page = ARGS[ARGS.index("--page") + 1] if "--page" in ARGS else PAGE
    with mp.Pool() as pool:
        if ARGS[0] == "broken":
            sys.exit(0 if broken(pool) else 1)
        got = run(pool, page, ARGS[0], int(ARGS[1]))
    if len(ARGS) > 2 and ARGS[2].endswith(".txt"):
        # Boaz's cube first, then only the fresh cubes: the form that step2_case_counts.py expects
        open(ARGS[2], "w", encoding="utf-8").write("\n".join(x[0] for x in [got[0], *got[5:]]) + "\n")
    print(got[0][0])
    print(len(got), "cubes:", dict(Counter(x[1] for x in got)), f"| cases a cube {sum(len(x[2]) for x in got) / len(got):.1f}, most {max(len(x[2]) for x in got)}")
    print("cases:", dict(sorted(Counter(h["number"] for x in got for h in x[2]).items())))
    bad = [x[0] for x in got if x[1] != "finished"]
    print("\n".join("FAILED: " + x for x in bad))
    sys.exit(1 if bad else 0)
