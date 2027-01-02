"""The stress test of step 5: the app's own solution (src/engine5.js) against the guide's model of the cube.
The solution gets only the two pages' cases and the colours that a reader sees. The model turns the cube, and after EVERY answer a referee checks:
no blocked turn; only the turns that the guide allows (every letter with a w, and y; one z2 at the start; no whole-cube turn while the corners are turned);
the yellow side's two rows are as they were (while the corners are turned: at the end); what was done stays done; and the case did what the page says.
It fails too when no case fits, or after 60 answers in one part (a circle).
    python3 test/stress5.py SEED N [OUT.txt]      # N cubes after steps 1 to 4 of a full scramble, N where all that step 5 has to do is mixed
    python3 test/stress5.py broken                # is the test strict? Spoils the cases in several ways: each must be found
Big runs (1000+) are the watcher's job."""
import multiprocessing as mp
import json
import os
import random
import re
import subprocess
import sys
import tempfile
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
GUIDE = os.path.join(ROOT, "guides", "bandaged-5x5")
ARGS, sys.argv = [os.path.abspath(a) if a.endswith(".txt") else a for a in sys.argv[1:]], [sys.argv[0], "1"]
sys.path[:0] = [HERE, os.path.join(ROOT, "tools", "bandaged-5x5")]
import cube_model as C  # noqa: E402
import step2_robot as B  # noqa: E402
T, M = B.T, B.M
ORDER = sorted(C.AT, key=C.AT.get)
NAME = {v: k for k, v in C.AT.items()}                              # "F12" -> the model's number of that square
STAGES = ["middle", "up", "sides", "places", "twist"]
LOW = [i for p in M.POSITIONS if p[1] < 0 for i in M.PIECE_ST[p]]    # held with white on top: the yellow side's two rows
SLOTS, EDGES = ["F35 R31", "R35 B31", "B35 L31", "L35 F31"], ["U53 F13", "U35 R13", "U13 B13", "U31 L13"]
CORNERS = ["U55 F15 R11", "U15 R15 B11", "U11 B15 L11", "U51 L15 F11"]


def face(st, i):
    return M.FACE_OF[M.STICKERS[st[i]][1]]


def turn(st, seq):
    return M.run(seq, st, M.BARS, check=True) if seq else st


def at(st, name):
    return face(st, NAME[name])


def colours(st):
    return "".join("BRGOYW"["FRBLUD".index(face(st, k))] for k in ORDER)


def fits(st, squares):
    return all(at(st, s) == at(st, s[0] + "33") for s in squares.split())


def right(st, places):
    return {p for p in places if fits(st, p)}


def belongs(st, squares):
    return {at(st, s) for s in squares.split()} == {at(st, s[0] + "33") for s in squares.split()}


def up(st):
    return sum(at(st, e.split()[0]) == at(st, "U33") for e in EDGES)


def middle_done(st):
    return len(right(st, SLOTS)) == 4


class Solution:
    def __init__(self, page, three):
        self.p = subprocess.Popen(["node", os.path.join(HERE, "ask5.mjs"), page, three], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

    def ask(self, **q):
        self.p.stdin.write(json.dumps(q) + "\n")
        self.p.stdin.flush()
        return json.loads(self.p.stdout.readline())


def referee(stage, st, now, hit, way):
    """What is wrong after this case, or ''."""
    name = hit["case"].split(" ")[0]
    if stage != "twist" and [st[i] for i in LOW] != [now[i] for i in LOW]:
        return "the yellow side changed"
    if stage not in ("middle", "twist") and not middle_done(now):
        return "a middle edge left its place"
    if stage == "middle":
        was, is_ = right(st, SLOTS), right(now, SLOTS)
        if name == "middle-in" and not (is_ > was and len(is_) == len(was) + 1):
            return "the edge is not in its place"
        if name == "middle-out" and not (is_ >= was and any(at(now, "U33") not in {at(now, s) for s in e.split()} for e in EDGES)):
            return "no edge came to the top"
    if stage == "up":
        want = 4 if way == "quick" or hit["shape"] == "L" else 2      # Step by step: a dot becomes a line, a line an L, an L the cross (#278)
        if up(now) != want:
            return f"{hit['shape']}: {up(now)} white edges on top, not {want}"
    if stage == "sides" and (up(now) != 4 or not fits(now, EDGES[1]) or hit.get("to") == "UL" and len(right(now, EDGES)) != 4 or hit.get("to") == "UB" and not fits(now, EDGES[2])):
        return "the edge is not in its place"
    if stage == "places":
        if len(right(now, EDGES)) != 4:
            return "the cross broke"
        good = [c for c in CORNERS if belongs(st, c)]
        if good and not all(belongs(now, c) for c in good) or not any(belongs(now, c) for c in CORNERS):
            return "no corner in its place"
    if stage == "twist":
        if at(now, "U55") != at(now, "U33"):
            return "the corner doesn't show white on top"
        rest = [NAME[s] for e in EDGES + CORNERS[1:] for s in e.split()]
        if [st[i] for i in rest] != [now[i] for i in rest]:
            return "another piece of the top changed"
    return ""


def solve(bot, name, st, way):
    used, end, turns = [], "", 0
    for stage in STAGES:
        mine, n = None, 0
        while not end:
            n += 1
            if n > 60:
                end = f"{stage}: in a circle"
                break
            hit = bot.ask(stage=stage, colours=colours(st), mine=mine, way=way)
            mine = hit.get("piece")
            if hit["do"] == "done":
                break
            if hit["do"] == "none":
                end = f"{stage}: no case fits"
                break
            seq = hit["moves"]
            good = r"y['2]?" if hit["do"] == "hold" else r"[UDLRFB]w['2]?"
            if hit.get("over"):
                if stage != "middle" or n != 1 or seq != ["z2"]:
                    end = "turned over in the middle"
            elif not seq or not all(re.fullmatch(good, m) for m in seq) or hit["do"] == "hold" and stage == "twist" or hit["do"] == "set" and not all(m.startswith("Uw") for m in seq):
                end = f"{stage}: a turn that the guide doesn't have: {' '.join(seq)}"
            if end:
                break
            try:
                now = turn(st, " ".join(seq))
            except M.Blocked:
                end = f"{stage}: blocked"
                break
            if hit["do"] == "case":
                used.append(hit["case"])
                wrong = referee(stage, st, now, hit, way)
                end = wrong and f"{stage}: {wrong}"
            turns += len(seq)
            st = now
    yellow = all(face(st, i) == at(st, "D33") for i in range(150) if C.AT[i][0] == "D")
    if not end and not (yellow and middle_done(st) and len(right(st, EDGES)) == 4 and len(right(st, CORNERS)) == 4 and at(st, "U33") == "D"
                        and all(at(st, f + "4" + c) == at(st, f + "5" + c) == at(st, f + "33") for f in "FRBL" for c in "1245")):
        end = "not done at the end"
    return f"{name} {way} | {end or 'finished'} | {turns} turns | " + "; ".join(used), end or "finished", used, turns


def mixed(rng, st):
    """Everything above the yellow side's two rows mixed, by the page's own sequences."""
    st = turn(st, "z2")
    rows = [c["moves"] for c in T.DB["cases"] if c["step"] == "5" and "twist" not in c["id"]]
    for _ in range(25):
        st = turn(turn(turn(st, rng.choice(["", "y", "y2", "y'"])), rng.choice(["", "Uw", "Uw2", "Uw'"])), rng.choice(rows))
    return turn(turn(st, rng.choice(["", "y", "y2", "y'"])), "z2")


BOT = {}


def job(a):
    files, seed, i = a
    if files not in BOT:
        BOT[files] = Solution(*files)
    run = T.Run(T.make("full", seed, abs(i)))
    for f in (T.step1, T.step2, T.step3, T.step5a):
        f(run)
    st = run.st
    if i < 0:
        st = mixed(random.Random(f"{seed}:{i}"), st)
    return solve(BOT[files], f"{'cube' if i > 0 else 'mixed'} {seed}:{abs(i)}", st, "learn" if i % 2 else "quick")


def run(pool, files, seed, n):
    return list(pool.imap(job, [(files, seed, i) for k in range(1, n + 1) for i in (k, -k)], chunksize=4))


def broken(pool):
    page, three = (open(f, encoding="utf-8").read() for f in FILES)
    W = {c: c + "w" for c in "UDLRFB"}
    wide = lambda s: " ".join(W[m[0]] + m[1:] for m in s.split(" "))  # noqa: E731
    row = lambda a, b: (a, b, wide(a), wide(b))  # noqa: E731
    spoils = [                                                      # what, in the page of the 3x3: the old and the new text; in the page of the bandaged cube the same
        ("a move left out in the swap", *row("R U R' U R U2 R' U", "R U R' U R U2 R'")),
        ("a wrong turn in the middle layer", *row("U R U' R' U' F' U F", "U R U' R' U' F U F'")),
        ("the corners the other way round", *row("U R U' L' U R' U' L", "U R U' L' U R' U L")),
        ("left and right mixed up", 'data-case="middle-in" data-at="UF" data-to="FR"', 'data-case="middle-in" data-at="UF" data-to="FL"', "", ""),
        ("the corner turned the wrong way", {'data-shows="yellow R"': 'data-shows="yellow F"', 'data-shows="yellow F"': 'data-shows="yellow R"', "twist UFR yellow R": "twist UFR yellow F"}, None, "", ""),
        ("the L held wrongly", 'data-top="UB UL"', 'data-top="UF UL"', "", ""),
    ]
    good = run(pool, FILES, "broken", 30)
    ok = all(x[1] == "finished" for x in good)
    print("the real cases:", "all finished" if ok else "FAILED")
    for what, old3, new3, old, new in spoils:
        change = old3 if isinstance(old3, dict) else {old3: new3}
        p, t = page.replace(old, new) if old else page, re.sub("|".join(map(re.escape, change)), lambda m: change[m[0]], three)      # all at once: two marks can change places
        assert t != three and (not old or p != page), f"couldn't spoil: {what}"
        names = []
        for text in (p, t):
            with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
                f.write(text)
                names.append(f.name)
        ends = Counter(x[1] for x in run(pool, tuple(names), "broken", 30))
        for f in names:
            os.unlink(f)
        found = sum(v for k, v in ends.items() if k != "finished")
        ok &= bool(found)
        print(f"{what}: {'found' if found else 'NOT FOUND'} {dict(ends)}")
    return ok


FILES = (os.path.join(GUIDE, "index.html"), os.path.join(ROOT, "guides", "beginner-3x3", "index.html"))
if __name__ == "__main__":
    with mp.Pool() as pool:
        if ARGS[0] == "broken":
            sys.exit(0 if broken(pool) else 1)
        got = run(pool, FILES, ARGS[0], int(ARGS[1]))
    if len(ARGS) > 2:
        open(ARGS[2], "w", encoding="utf-8").write("\n".join(x[0] for x in got) + "\n")
    print(len(got), "cubes:", dict(Counter(x[1] for x in got)), f"| turns {sum(x[3] for x in got) / len(got):.0f}, most {max(x[3] for x in got)}")
    print("cases:", dict(sorted(Counter(c for x in got for c in x[2]).items())))
    bad = [x[0] for x in got if x[1] != "finished"]
    print("\n".join("FAILED: " + x for x in bad[:20]))
    sys.exit(1 if bad else 0)
