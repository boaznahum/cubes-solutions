"""The stress test of step 6: the app's own solution (src/engine6.js) against the guide's model of the cube.
The solution gets only the page's cases and the colours that a reader sees. The model turns the cube, and after EVERY answer a referee checks:
no blocked turn; only the turns that the guide allows (z2 once, y, U, and the cases' rows); the 3x3, the long tiles and the yellow side are where they were;
6a, 6b: the half is home and no half that was done left its place (6b: the store may change); 6c: the spot has its face's colour and no other square of the sides changed.
At the end the cube is solved. It fails too when no case fits, or after 300 answers (a circle).
    python3 test/stress6.py SEED N [OUT.txt]      # N cubes after steps 1 to 5 of a full scramble, N where all that step 6 has to do is mixed
    python3 test/stress6.py broken                # is the test strict? Spoils the cases in several ways: each must be found
Big runs (1000+) are the watcher's job."""
import json
import multiprocessing as mp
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
FRAME = [i for p in M.POSITIONS if M.kind(p) in ("corner", "midge", "centre") for i in M.PIECE_ST[p]]
LOW = [i for p in M.POSITIONS if p[1] < 0 for i in M.PIECE_ST[p]]    # held with white on top: the yellow side's two rows, all long tiles in them
SPOTS = [f + k for f in "FRBL" for k in ("22", "23", "24", "32", "34")]
SIDE = ["F25 R21", "R25 B21", "B25 L21", "L25 F21"]
WHITE = ["U54 F14", "U52 F12", "U14 B12", "U12 B14", "U41 L14", "U21 L12", "U45 R12", "U25 R14"]
ROWS = {"side": "6a", "white": "6b", "centres": "6c"}


def face(st, i):
    return M.FACE_OF[M.STICKERS[st[i]][1]]


def turn(st, seq):
    return M.run(seq, st, M.BARS, check=True) if seq else st


def at(st, name):
    return face(st, NAME[name])


def colours(st):
    return "".join("BRGOYW"["FRBLUD".index(face(st, k))] for k in ORDER)


def home(st, places):
    return {p for p in places if all(at(st, s) == at(st, s[0] + "33") for s in p.split())}


def right(st):                                                      # the small side centres that have their face's colour
    return {s for s in SPOTS if at(st, s) == at(st, s[0] + "33")}


class Solution:
    def __init__(self, page, algs):
        self.p = subprocess.Popen(["node", os.path.join(HERE, "ask6.mjs"), page, algs], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

    def ask(self, **q):
        self.p.stdin.write(json.dumps(q) + "\n")
        self.p.stdin.flush()
        line = self.p.stdout.readline()
        return json.loads(line) if line else {"do": "dead", "part": "side"}


def referee(st, now, hit):
    """What is wrong after this case, or ''."""
    part, kind = hit["part"], hit["kind"]
    if any(st[i] != now[i] for i in FRAME + LOW):
        return "the 3x3, a long tile or the yellow side changed"
    whole = lambda s: {p.split()[0] for p in home(s, WHITE)}  # noqa: E731
    if part == "side":
        if kind == "in" and not (home(now, SIDE) > home(st, SIDE) and hit["to"] in " ".join(home(now, SIDE))):
            return "the half is not home"
        if kind == "out" and not home(now, SIDE) >= home(st, SIDE):
            return "a side edge broke"
    if part == "white" and kind != "swapped":
        keep = whole(st) if hit["last"] else {p for p in whole(st) if p in ("U54", "U52", "U14", "U12")}
        if kind == "in" and not (keep < whole(now) and hit["to"] in whole(now)) or kind == "out" and not keep <= whole(now):
            return "the half is not home"
        if home(now, SIDE) != home(st, SIDE):
            return "a side edge broke"
    if part == "centres":
        if home(now, WHITE) != home(st, WHITE) or len(home(now, SIDE)) != 4:
            return "an edge broke"
        spot = hit["to"] if kind == "in" else hit["at"]
        if any(at(st, s) != at(now, s) for s in SPOTS if s != spot) or kind == "in" and at(now, spot) != at(now, "F33"):
            return "the spot doesn't have its colour"
        if kind == "out" and sum(at(now, "U" + k) == at(st, spot) for k in "22 23 24 32 34 42 43 44".split()) <= sum(at(st, "U" + k) == at(st, spot) for k in "22 23 24 32 34 42 43 44".split()):
            return "the piece is not on top"
    return ""


def solve(bot, name, st):
    used, end, turns, mine, n, parity = [], "", 0, None, 0, 0
    while not end:
        n += 1
        if n > 300:
            end = "in a circle"
            break
        hit = bot.ask(colours=colours(st), mine=mine)
        mine = hit.get("piece") or hit.get("face")
        if hit["do"] in ("done", "none", "dead"):
            end = "" if hit["do"] == "done" else f"{hit['part']}: no case fits"
            break
        seq = hit["moves"]
        if hit.get("over"):
            good = n == 1 and seq == ["z2"]
        elif hit["do"] == "case":
            good = " ".join(seq) in {c["moves"] for c in T.DB["cases"] if c["step"] == ROWS[hit["part"]]} or bot.spoiled
        else:
            good = len(seq) == 1 and re.fullmatch({"hold": r"y['2]?", "set": r"U['2]?"}[hit["do"]], seq[0])
        if not good:
            end = f"a turn that the guide doesn't have: {' '.join(seq)}"
            break
        try:
            now = turn(st, " ".join(seq))
        except M.Blocked:
            end = f"{hit['part']}: blocked"
            break
        if hit["do"] == "case":
            used.append(hit["case"] + ("" if hit["kind"] == "in" else " " + hit["kind"]))
            parity += hit["kind"] == "swapped"
            wrong = referee(st, now, hit)
            end = wrong and f"{hit['part']}: {wrong}" or ("parity twice" if parity > 1 else "")
        if not hit.get("over") and hit["do"] != "hold":
            turns += len(seq)
        st = now
    if not end and not all(face(st, i) == at(st, C.AT[i][0] + "33") for i in range(150)):
        end = "not solved at the end"
    return f"{name} | {end or 'finished'} | {turns} turns | " + "; ".join(used), end or "finished", used, turns


def mixed(rng, st):
    """The small pieces mixed by the page's own rows, from any side; white on top."""
    rows = [c["moves"] for c in T.DB["cases"] if c["step"] in ("6a", "6b", "6c")]
    st = turn(st, M.HOLD5B)
    for _ in range(60):
        u = rng.choice(["", "U", "U2", "U'"])
        st = turn(turn(turn(turn(st, rng.choice(["", "y", "y2", "y'"])), u), rng.choice(rows)), {"U": "U'", "U'": "U"}.get(u, u))
    return st


BOT = {}


def job(a):
    files, seed, i = a
    if files not in BOT:
        BOT[files] = Solution(*files)
        BOT[files].spoiled = files != FILES
    run = T.Run(T.make("full", seed, abs(i)))
    for f in (T.step1, T.step2, T.step3, T.step5a, T.step4):
        f(run)
    st = run.st if i > 0 else mixed(random.Random(f"{seed}:{i}"), run.st)
    return solve(BOT[files], f"{'cube' if i > 0 else 'mixed'} {seed}:{abs(i)}", st)


def run(pool, files, seed, n):
    return list(pool.imap(job, [(files, seed, i) for k in range(1, n + 1) for i in (k, -k)], chunksize=2))


def broken(pool):
    page, algs = (open(f, encoding="utf-8").read() for f in FILES)
    algs = json.dumps(json.loads(algs), ensure_ascii=False)          # each list in one line
    spoils = [                                                      # (what, the old and the new text, in both files)
        ("a wrong turn in 6a", ["U' f U F' U' f' U F"], ["U' f U F' U' f' U F'"]),
        ("the top colour not looked at", ['"U52 = R"'], ['"U52 = L"']),
        ("a move left out in 6b", ["R' F R f R' F' R f'"], ["R' F R f R' F' R"]),
        ("white on the side taken for white on top", ['"R12 = U", "U45 = F"'], ['"U45 = U", "R12 = F"']),
        ("the good half on the other side", ['"U14 = U", "B12 = B", "U41 = U"'], ['"U12 = U", "B14 = B", "U41 = U"']),
        ("a wrong spot in 6c", ['"F22 != F", "U42 = F"'], ['"F22 != F", "U44 = F"']),
        ("6c the wrong way round", ["U S u' S' U' S u S'"], ["U S u' S' U' S u S"]),
    ]
    good = run(pool, FILES, "broken", 10)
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
        ends = Counter(x[1] for x in run(pool, tuple(names), "broken", 10))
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
    print(len(got), "cubes:", dict(Counter(x[1] for x in got)), f"| turns {sum(x[3] for x in got) / len(got):.0f}, most {max(x[3] for x in got)}; cases a cube {sum(len(x[2]) for x in got) / len(got):.1f}, most {max(len(x[2]) for x in got)}")
    print("cases:", dict(sorted(Counter(c for x in got for c in x[2]).items())))
    bad = [x[0] for x in got if x[1] != "finished"]
    print("\n".join("FAILED: " + x[-600:] for x in bad[:12]))
    sys.exit(1 if bad else 0)
