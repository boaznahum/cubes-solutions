"""Interesting real cubes for the videos "step 2 cases, advanced" (Boaz, 2026-12-24: "a special video only for step 2 cases even more
then one video we will add cases when we find interesting one"; the first one: cubes "where grey and blue are used").

    python3 tools/bandaged-5x5/step2_advanced_cubes.py find [N]     # what the cubes need, and the best of each kind; N: also N new
                                                                  # scrambles full:adv:0 ... (about 5000 a minute)
    python3 tools/bandaged-5x5/step2_advanced_cubes.py write        # writes step2_advanced_cubes.txt from PICKS below: add a cube there
    python3 tools/bandaged-5x5/step2_advanced_cubes.py tell SEED N  # one cube, loop by loop: what the reader sees and why it doesn't fit
    python3 tools/bandaged-5x5/step2_advanced_cubes.py check        # plays every line of step2_advanced_cubes.txt again on the model

Looks at the cubes of the watcher's runs (guides/bandaged-5x5/test-runs/step2-recipe-021f103, 34,000 scrambles) that needed a grey case, two blue ones, or a
blue one in a short solve, and plays them again by today's page (step2_video_cases.recipe: colour, side, Dw, then the cases from the top). A line of the file:
    NAME DOWN full:SEED:N MOVES ; HOLD : CASE : MOVES | ... ; WHY       (as whole-4 in step2_video_cubes.txt; WHY = why it is interesting)
Run from anywhere."""
import glob
import json
import multiprocessing as mp
import os
import re
import sys
from collections import Counter

ARGS, sys.argv = sys.argv[1:], sys.argv[:1]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import step2_video_cases as V  # noqa: E402
M, T = V.M, V.T
OUT = os.path.join(HERE, "step2_advanced_cubes.txt")
RUNS = os.path.join(HERE, "..", "..", "guides", "bandaged-5x5", "test-runs", "step2-recipe-021f103", "*.txt")
COLOUR = {k: c for k, c, _, _ in V.CASES}
# the cubes of the videos, easy to hard: name (video-cube), seed, number, why it is interesting
PICKS = [
    ("adv1-1", "w1000", 1650, "Two tiles down and no green case: start with blue. After it, both tiles go up with case 4."),
    ("adv1-2", "w2000", 823, "Blue first again. The next tile up lies across, with case 6; then the orange one, with case 4."),
    ("adv1-3", "w5000", 9601, "Blue twice in a row, because after the first blue no green case fits yet. Later a third blue: the hardest cube here."),
    ("adv1-4", "w5000", 5117, "Grey, case 10: one tile up, the purple one down, and case 4 puts it back up."),
    ("adv1-5", "w2000", 2418, "The first move takes two tiles up at once. Then case 10 on the other side, and again case 4 after it."),
    ("adv1-6", "w5000", 8340, "The rarest: grey, case 11. Nothing goes up, the tile only turns, and then green fits again. The last moves take two tiles up at once."),
]


def play(a):
    """One cube by the recipe: (seed, i, tiles down, moves to the start, [(hold, case, moves, tiles down before, near misses)])."""
    seed, i = a
    st, log = V.start(i, seed)
    down, told = len(T.down(st)), []
    while T.down(st):
        n = len(T.down(st))
        (y, d, key, mv), passed = V.recipe(st)
        pre = T.join(y, d)
        told.append((pre or "-", key, mv, n, len({(y1, d1, k) for _, y1, d1, k, _ in passed})))
        st = M.run(T.join(pre, mv), st, M.BARS, check=True)
        assert len(told) < 60
    return seed, i, down, log, told


def candidates():
    out = []
    for f in sorted(glob.glob(RUNS)):
        for ln in open(f, encoding="utf-8"):
            m = re.match(r"cube (\w+):(\d+) \| \d down \| finished \| (.*)", ln)
            if m and ("grey" in m[3] or m[3].count("blue") > 1 or "blue" in m[3] and m[3].count("; after") < 4):
                out.append((m[1], int(m[2])))
    return out


def hard(row):
    """The blue and grey cases of a cube, in order: ("9", "10")."""
    return tuple(k.split("-")[0] for _, k, *_ in row[4] if COLOUR[k] != "green")


if __name__ == "__main__":
    if ARGS[0] == "tell":
        st, log = V.start(int(ARGS[2]), ARGS[1])
        print(f"full:{ARGS[1]}:{ARGS[2]} {log}\n{len(T.down(st))} tiles down")
        while T.down(st):
            (y, d, key, mv), passed = V.recipe(st)
            for c, y1, d1, k1, bad in passed:
                print(f"    {c}, side {y1 or 'as it is'}, {d1 or 'no Dw'}: looks like {k1}, but {', '.join(b.replace('not tile', 'red taken') for b in bad)}")
            print(f"  {y or '-'} {d or '-'}: {COLOUR[key]} case {key}: {mv}")
            st = M.run(T.join(y, d, mv), st, M.BARS, check=True)
        sys.exit()
    if ARGS[0] == "check":
        n = 0
        for ln in open(OUT, encoding="utf-8"):
            if ln[0] == "#":
                continue
            head, told, _ = ln.strip().split(" ; ")
            name, down, scr, *moves = head.split(" ")
            _, seed, i = scr.split(":")
            row = play((int(seed) if seed.isdigit() else seed, int(i)))
            assert (row[2], row[3].split()) == (int(down), moves), name
            assert " | ".join(f"{h} : {k} : {mv}" for h, k, mv, *_ in row[4]) == told, name
            st = M.run(" ".join(moves), T.make("full", seed, int(i)), M.BARS, check=True)
            for part in told.split(" | "):
                h, _, mv = part.split(" : ")
                st = M.run(T.join("" if h == "-" else h, mv), st, M.BARS, check=True)
            assert not T.down(st), name
            n += 1
        print(f"ok  {n} advanced cubes play as the recipe says")
        sys.exit()
    if ARGS[0] == "write":
        with mp.Pool() as p:
            rows = p.map(play, [(s, i) for _, s, i, _ in PICKS])
        with open(OUT, "w", encoding="utf-8") as f:
            f.write("# Written by step2_advanced_cubes.py (what a line says: see there). Every cube is real: scrambled, step 1 done.\n")
            for (name, *_, why), (s, i, down, log, told) in zip(PICKS, rows):
                f.write(f"{name} {down} full:{s}:{i} {log} ; " + " | ".join(f"{h} : {k} : {mv}" for h, k, mv, *_ in told) + f" ; {why}\n")
        print(len(PICKS), "cubes written")
        sys.exit()
    todo = candidates() + [("adv", i) for i in range(int(ARGS[1]) if len(ARGS) > 1 else 0)]
    with mp.Pool() as p:
        rows = p.map(play, todo, chunksize=5)
    print(len(rows), "cubes played; blue and grey cases needed:", dict(Counter(hard(r) for r in rows).most_common(20)))
    json.dump(rows, open(KEEP, "w")) if (KEEP := os.environ.get("KEEP")) else None
    kinds = {}
    for r in rows:
        for k in set(hard(r)):
            kinds.setdefault((k, hard(r).count(k)), []).append(r)
    for k, rs in sorted(kinds.items(), key=lambda x: (int(x[0][0]), x[0][1])):
        print(f"case {k[0]}, {k[1]} times: {len(rs)} cubes; tiles down at the start {dict(sorted(Counter(r[2] for r in rs).items()))}")
        for r in sorted(rs, key=lambda r: (len(r[4]), sum(x[4] for x in r[4])))[:6]:
            print(f"    full:{r[0]}:{r[1]} {r[2]} down, {len(r[4])} cases: " + " | ".join(f"{h} : {c}" for h, c, *_ in r[4]))
