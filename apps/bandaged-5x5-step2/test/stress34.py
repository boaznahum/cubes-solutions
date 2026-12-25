"""The stress test of steps 3 and 4: the app's own solution (src/engine34.js) against the guide's model of the cube.
The solution gets only the page's cases and the colours that a reader sees. The model turns the cube, and after EVERY case a referee checks
that the case did what the page says: no blocked turn; step 3: the orange tile is on the face of its colour and no tile that was home left it; step 4: the cyan
place is yellow now and nothing yellow left the top; both: the 3x3's pieces (corners, edge middles, centres) are where they were; step 4: the 8 long tiles too.
It fails too when no case fits, or after 40 cases (a circle).
    python3 test/stress34.py SEED N [OUT.txt]      # N cubes after steps 1 and 2 of a full scramble, N where everything that steps 1 and 2 leave open is mixed
    python3 test/stress34.py broken                # is the test strict? Spoils the cases in several ways: each must be found
Big runs (1000+) are the watcher's job."""
import json
import multiprocessing as mp
import os
import random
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
FRAME = [i for p in M.POSITIONS if M.kind(p) in ("corner", "midge", "centre") for i in M.PIECE_ST[p]]
Y, UW = ["", "y", "y2", "y'"], ["", "Uw", "Uw2", "Uw'"]


def face(st, i):
    return M.FACE_OF[M.STICKERS[st[i]][1]]


def turn(st, seq):
    return M.run(seq, st, M.BARS, check=True) if seq else st


def colours(st):
    return "".join("BRGOYW"["FRBLUD".index(face(st, k))] for k in ORDER)


NAME = {v: k for k, v in C.AT.items()}                              # "F12" -> the model's number of that square


def at(st, name):
    return face(st, NAME[name])


def home(st):                                                       # the squares of tiles that are on the face of their colour
    return {f + k for f in "FRBL" for k in ("12", "14") if at(st, f + k) == at(st, f + "33")}


def on_top(st):
    return sum(at(st, "U" + k) == "U" for k in ("22", "23", "24", "32", "34", "42", "43", "44"))


class Solution:
    def __init__(self, page, algs):
        self.p = subprocess.Popen(["node", os.path.join(HERE, "ask34.mjs"), page, algs], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

    def ask(self, step, st):
        self.p.stdin.write(json.dumps({"step": step, "colours": colours(st)}) + "\n")
        self.p.stdin.flush()
        return json.loads(self.p.stdout.readline())


def referee(step, st, hit):
    """Plays one case; returns the cube and what is wrong, or ''."""
    st = turn(turn(st, Y[hit["side"]]), UW[hit["uw"]])
    tiles = home(st) if step == 3 else M.where(st)
    try:
        now = turn(st, hit["moves"])
    except M.Blocked:
        return st, "blocked"
    if [st[i] for i in FRAME] != [now[i] for i in FRAME]:
        return now, "the 3x3 changed"
    if step == 3:
        there = {b.split(" ")[0] for _, b in hit["pairs"]}
        if not there <= home(now):
            return now, "the orange tile is not home"
        return now, "" if tiles <= home(now) else "a tile left its home"
    loc = M.where(now)
    if any(loc[q] != tiles[q] for b in M.BARS for q in b):
        return now, "a long tile moved"
    if at(now, hit["pairs"][0][1]) != "U" or on_top(now) != on_top(st) + 1:
        return now, "the yellow piece is not on top"
    return now, ""


def solve(bot, name, st):
    used, end = [], ""
    for step in (3, 4):
        while not end:
            if len(used) == 40:
                end = "in a circle"
                break
            hit = bot.ask(step, st)
            if not hit:
                end = f"step {step}: no case fits"
            elif hit.get("done"):
                break
            elif "line" in hit:
                st = turn(st, UW[hit["line"]])
            else:
                st, end = referee(step, st, hit)
                used.append(hit["case"])
    if not end and not (len(home(st)) == 8 and on_top(st) == 8 and all(at(st, f + k) == at(st, f + "33") for f in "FRBL" for k in ("11", "13", "15"))):
        end = "not done at the end"
    return f"{name} | {end or 'finished'} | " + "; ".join(used), end or "finished", used


def mixed(rng):
    """Steps 1 and 2 done; the 8 tiles on any faces, every small piece and the 3x3 below yellow mixed by the guide's own moves; Uw anywhere."""
    st = T.tiles_up_mix(rng)
    run = T.Run(st)
    T.step1(run)
    return turn(run.st, " ".join(m for m in (rng.choice(Y), rng.choice(UW)) if m))


BOT = {}


def job(a):
    files, seed, i = a
    if files not in BOT:
        BOT[files] = Solution(*files)
    if i > 0:
        run = T.Run(T.make("full", seed, i))
        T.step1(run)
        T.step2(run)
        name, st = f"cube {seed}:{i}", run.st
    else:
        name, st = f"mixed {seed}:{-i}", mixed(random.Random(f"{seed}:{i}"))
    return solve(BOT[files], name, st)


def run(pool, files, seed, n):
    return list(pool.imap(job, [(files, seed, i) for k in range(1, n + 1) for i in (k, -k)], chunksize=4))


def broken(pool):
    page, algs = (open(f, encoding="utf-8").read() for f in FILES)
    spoils = [                                                      # (what, the old and the new text, in both files)
        ("a move left out in a swap", ["F2 l2 F2"], ["F2 l2"]),
        ("a wrong turn in step 4", ["D M' D' f D M D' f'"], ["D M' D' f' D M D' f'"]),
        ("the piece in the wrong row", ['"F44 = U"'], ['"F43 = U"']),
        ("the yellow spot not looked at", ['"U43 != U"'], ['"U43 = U"']),
        ("back and left mixed up", ['"F12 = B"'], ['"F12 = L"']),
    ]
    good = run(pool, FILES, "broken", 40)
    ok = all(x[1] == "finished" for x in good)
    print("the real cases:", "all finished" if ok else "FAILED")
    for what, old, new in spoils:
        p, a = page, algs
        for o, n in zip(old, new):
            p, a = p.replace(o, n), a.replace(o, n)
        assert a != algs, f"couldn't spoil: {what}"
        names = []
        for text, end in ((p, ".html"), (a, ".json")):
            with tempfile.NamedTemporaryFile("w", suffix=end, delete=False, encoding="utf-8") as f:
                f.write(text)
                names.append(f.name)
        ends = Counter(x[1] for x in run(pool, tuple(names), "broken", 40))
        for f in names:
            os.unlink(f)
        found = sum(v for k, v in ends.items() if k != "finished")
        ok &= bool(found)
        print(f"{what}: {'found' if found else 'NOT FOUND'} {dict(ends)}")
    return ok


FILES = (os.path.join(GUIDE, "index.html"), os.path.join(GUIDE, "algs.json"))
if __name__ == "__main__":
    with mp.Pool() as pool:
        if ARGS[0] == "broken":
            sys.exit(0 if broken(pool) else 1)
        got = run(pool, FILES, ARGS[0], int(ARGS[1]))
    if len(ARGS) > 2:
        open(ARGS[2], "w", encoding="utf-8").write("\n".join(x[0] for x in got) + "\n")
    print(len(got), "cubes:", dict(Counter(x[1] for x in got)), f"| cases a cube {sum(len(x[2]) for x in got) / len(got):.1f}, most {max(len(x[2]) for x in got)}")
    print("cases:", dict(sorted(Counter(c for x in got for c in x[2]).items())))
    bad = [x[0] for x in got if x[1] != "finished"]
    print("\n".join("FAILED: " + x for x in bad[:20]))
    sys.exit(1 if bad else 0)
