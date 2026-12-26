"""The stress test of step 1: the app's own solution (src/engine1.js) against the guide's model of the cube.
The solution gets only the two pages' cases and the colours that a reader sees. The model turns the cube, and after EVERY answer a referee checks:
no blocked turn; only the turns that the guide allows (every letter with a w, and y; step by step none on the back); what was done stays done; and the case did what the page says.
At the end the yellow layer must be done, on top, and match the centres. It fails too when no case fits, or after 60 answers in one part (a circle).
    python3 test/stress1.py SEED N [OUT.txt]      # N full scrambles, half of them step by step, half advanced
    python3 test/stress1.py broken                # is the test strict? Spoils the cases in several ways: each must be found
Big runs (1000+) are the watcher's job."""
import json
import multiprocessing as mp
import os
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
EDGES = {"UF": "U53 F13", "UR": "U35 R13", "UB": "U13 B13", "UL": "U31 L13"}
CORNERS = {"UFR": "U55 F15 R11", "UBR": "U15 R15 B11", "UBL": "U11 B15 L11", "UFL": "U51 L15 F11"}
OTHER = {"FR": "F35 R31", "DFR": "D15 F55 R51"}


def face(st, i):
    return M.FACE_OF[M.STICKERS[st[i]][1]]


def turn(st, seq):
    return M.run(seq, st, M.BARS, check=True) if seq else st


def at(st, name):
    return face(st, NAME[name])


def colours(st):
    return "".join("BRGOYW"["FRBLUD".index(face(st, k))] for k in ORDER)


def piece(st, squares):
    return frozenset(at(st, s) for s in squares.split())


def right(st, places):
    """The pieces that are in their places, turned right: by their colours, so that a turn of the whole cube changes nothing."""
    return {piece(st, p) for p in places.values() if all(at(st, s) == at(st, s[0] + "33") for s in p.split())}


class Solution:
    def __init__(self, page, three):
        self.p = subprocess.Popen(["node", os.path.join(HERE, "ask1.mjs"), page, three], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

    def ask(self, **q):
        self.p.stdin.write(json.dumps(q) + "\n")
        self.p.stdin.flush()
        return json.loads(self.p.stdout.readline())


def referee(stage, st, now, hit):
    """What is wrong after this case, or ''."""
    name, mine = hit["case"].split(" ")[0], frozenset("FRBLUD"["BRGOYW".index(c)] for c in hit["piece"])
    e0, e1, c0, c1 = right(st, EDGES), right(now, EDGES), right(st, CORNERS), right(now, CORNERS)
    if not e1 >= e0:
        return "an edge that was done left its place"
    if stage == "cross":
        if name == "cross-in" and e1 != e0 | {mine}:
            return "the edge is not in its place"
        if name == "cross-out" and piece(now, OTHER["FR"]) != mine:
            return "the edge is not at the front right"
    else:
        if len(e1) != 4 or not c1 >= c0:
            return "something that was done left its place"
        down = name == "corner-in" and "D" in hit["case"].split(" ")[-1]
        if name == "corner-in" and not down and c1 != c0 | {mine}:
            return "the corner is not in its place"
        if down and not (piece(now, OTHER["DFR"]) == mine and at(now, "D15") != "U"):
            return "yellow still faces down"
        if name == "corner-out" and mine in {piece(now, c) for c in CORNERS.values()}:
            return "the corner is still on top"
    return ""


def solve(bot, name, st, way):
    used, end, turns = [], "", 0
    for stage in ("cross", "corners"):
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
            seq = [*hit.get("before", []), *hit["moves"], *hit.get("after", [])]
            good = {"hold": r"y['2]?", "set": r"Dw['2]?", "case": r"([UDLRF]w|y)['2]?" if way == "learn" else r"[UDLRFB]w['2]?"}[hit["do"]]      # step by step: nothing on the back (#102)
            if not seq or not all(re.fullmatch(good, m) for m in seq):
                end = f"{stage}: a turn that the guide doesn't have: {' '.join(seq)}"
                break
            try:
                now = turn(st, " ".join(seq))
            except M.Blocked:
                end = f"{stage}: blocked"
                break
            if hit["do"] == "case":
                if way == "learn" and hit["case"].startswith("corner-out") and hit["case"] != "corner-out UFR":
                    end = "step by step takes a corner down at another place than the front right"
                    break
                used.append(hit["case"])
                wrong = referee(stage, st, now, hit)
                end = wrong and f"{stage}: {wrong}"
            turns += len(seq)
            st = now
    if not end and not (at(st, "U33") == "U" and len(right(st, EDGES)) == 4 and len(right(st, CORNERS)) == 4):
        end = "the yellow layer is not done"
    return f"{name} {way} | {end or 'finished'} | {turns} turns | " + "; ".join(used), end or "finished", used, turns


BOT = {}


def job(a):
    files, seed, i = a
    if files not in BOT:
        BOT[files] = Solution(*files)
    run = T.Run(T.make("full", seed, i))
    T.hold_by_centres(run)                                          # the app holds every cube so: yellow on top, blue in front
    return solve(BOT[files], f"cube {seed}:{i}", run.st, "learn" if i % 2 else "quick")


def run(pool, files, seed, n):
    return list(pool.imap(job, [(files, seed, i) for i in range(1, n + 1)], chunksize=4))


def broken(pool):
    page, three = (open(f, encoding="utf-8").read() for f in FILES)
    spoils = [                                                      # what, in the page of the 3x3: the old and the new text
        ("an edge the other way up", ">U' R U</code>", ">U' R' U</code>"),
        ("the top not turned back", ">U L' U'</code>", ">U L' U</code>"),
        ("left and right mixed up", 'data-at="FR" data-shows="white R"', 'data-at="FL" data-shows="white R"'),
        ("a corner put in wrongly", ">D' R' D R</code>", ">D R' D' R</code>"),
        ("a corner with white down", ">R' D2 R D</code>", ">R' D R D</code>"),
        ("a corner taken down wrongly", ">R' D' R</code>", ">R' D' R'</code>"),
        ("an edge taken down to the wrong side", 'data-to="FR">R\'</code>', 'data-to="FR">R</code>'),
    ]
    ok = all(x[1] == "finished" for x in run(pool, FILES, "broken", 40))
    print("the real cases:", "all finished" if ok else "FAILED")
    for what, old, new in spoils:
        assert old in three, f"couldn't spoil: {what}"
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
            f.write(three.replace(old, new))
        ends = Counter(x[1] for x in run(pool, (FILES[0], f.name), "broken", 40))
        os.unlink(f.name)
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
