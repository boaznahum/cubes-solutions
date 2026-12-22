"""Makes a video that solves step 2 on YOUR cube, picture by picture. No Claude needed.

    python3 my_cube.py                    # reads my-cube.txt (how to fill it in: see there)
    python3 my_cube.py other.txt          # another cube
    python3 my_cube.py other.txt --check  # only prints the solution
    python3 my_cube.py --tiles "F12 F22 blue; ..."    # the 8 tiles as one line, from the tap page (tap_page.py)
    python3 my_cube.py --test 200         # checks this tool on 200 test scrambles

Follows the guide's step 2 list (model.STEP2_LIST): always the first picture from the top that fits with no
red spot taken, and of its holds the one with the least turning. Writes <name>-step2.txt (a script for
make.py, which can be edited like the others) and <name>-step2.mp4.
"""
import contextlib
import io
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ARGS, sys.argv = sys.argv[1:], [sys.argv[0], os.devnull]
import make  # noqa: E402  (its folder settings; nothing is drawn here)
from make import M  # noqa: E402
import solve_test as T  # noqa: E402

YS = ["", "y", "y'", "y2"]
TURN = {"y": "the right face comes to the front.", "y'": "the left face comes to the front.",
        "y2": "the back comes to the front."}
ID = {cid: f"{num}-{cid[-1]}" for num, _, _, opts in M.STEP2_LIST for cid, _, _ in opts}
FACES = {"F": "blue", "R": "red", "B": "green", "L": "orange"}


def read(lines):
    tiles = [ln.split("#")[0].strip() for ln in lines]
    tiles = [" ".join(t.replace(",", " ").split()) for t in tiles if t]
    seen = {}
    for t in tiles:
        w = t.split()
        if len(w) != 3 or w[2].lower() not in FACES.values() or \
                any(len(c) != 3 or c[0].upper() not in "FBRLUD" or not set(c[1:]) <= set("12345") for c in w[:2]):
            sys.exit(f'"{t}": write two squares and a colour (blue, red, green, orange), like  F12 F22 blue')
        for c in w[:2]:
            p = M.grid_sticker(c[0].upper(), int(c[1]), int(c[2]))[0]
            if p in seen:
                sys.exit(f'"{t}" lies on the same piece as "{seen[p]}"')
            seen[p] = t
    tiles = [" ".join((t.split()[0].upper(), t.split()[1].upper(), t.split()[2].lower())) for t in tiles]
    if len(tiles) != 8:
        sys.exit(f"{len(tiles)} long tiles written; there are 8")
    for c in FACES.values():
        n = sum(t.endswith(c) for t in tiles)
        if n != 2:
            sys.exit(f"{n} {c} tiles written; there are 2 of each colour")
    return tiles


def options(st):
    """(turning, picture number, id, whole-cube turn and Dw set-up, moves, all of it) that match now."""
    order = {cid: i for i, cid in enumerate(T.step2_order())}
    found = {}
    for cid, seq in T.candidates(st, "2"):
        found.setdefault(cid, set()).add(seq)
    out = []
    for c in T.step_algs("2"):
        sets = [""]
        for fam in c["conditions"]["setup"]:
            sets = [T.join(x, q) for x in sets for q in [""] + T.powers(fam)]
        for y in YS:
            for su in sets:
                if T.join(y, su, c["moves"], T.inv(y)) in found.get(c["id"], ()):
                    out.append((order[c["id"]], len(su.split()) + (y != ""), c["id"], y, su, c["moves"]))
    return sorted(out)


def solve(st):
    """[(id, y turn, set-up, moves, pictures above it with a red spot taken, tiles down after it)]"""
    seen, steps = {st}, []
    while T.down(st):
        blocked = []
        for _, _, cid, y, su, mv in options(st):
            seq = T.join(y, su, mv)
            num = ID[cid].split("-")[0]
            if not M.legal(seq, st, M.BARS):
                blocked.append(num)
                continue
            after = M.run(seq, st, M.BARS, check=True)
            if any(M.run(t, after) in seen for t in ["", "y", "y2", "y'"]):
                continue                   # the cube was like this before
            break
        else:
            return None
        if not any(T.yellow_ok(M.run(t, after)) for t in ["", "y", "y2", "y'"]):
            raise AssertionError(f"{cid} broke the yellow layer")
        st = after
        seen.add(st)
        steps.append((cid, y, su, mv, sorted({b for b in blocked if b != num}, key=int), len(T.down(st))))
    return steps


def tiles_word(n):
    return "1 long tile is" if n == 1 else f"{n} long tiles are"


def script(show, steps, n):
    """The lines for make.py. Few different sentences: each is spoken once and then kept (voice.py)."""
    names = {cid: (num, name) for num, _, name, opts in M.STEP2_LIST for cid, _, _ in opts}
    out = ["# Written by my_cube.py: step 2 on this cube. You can edit it; then: python3 make.py THIS-FILE", "",
           "voice af_heart", "speed 1.5", "", "title Step 2 on your cube", "colour step2", f"show {show}",
           "text This is your cube: yellow on top, blue in front.|The small pieces are grey: they don't matter now.",
           "wait 0.5", "text Three faces are hidden. They float next to the cube:|we see them through it.",
           "shadows on", "wait 0.5",
           f"text {tiles_word(n)} still down.|We look for the first picture that fits, from Picture 1.",
           "outline tiles down", "wait 1"]
    for i, (cid, y, su, mv, blocked, left) in enumerate(steps, 1):
        num, name = names[cid]
        out += ["", f"title {i}. Picture {num}: {name[0].lower() + name[1:]}"]
        if num == "1":
            out.append("text Picture 1 fits.")
        else:
            why = f"Picture {blocked[0]} looks right, but a red spot is taken." if len(blocked) == 1 else \
                f"Pictures {', '.join(blocked[:-1])} and {blocked[-1]} look right, but a red spot is taken." if blocked \
                else "Look from Picture 1 down."
            out.append(f"text {why}|The first picture that fits is Picture {num}.")
        out += ["outline tiles down", "wait 0.5"]
        if y:
            out += [f"text Turn the whole cube:|{TURN[y]}", "outline tiles down", f"do {y}"]
        if su:
            out += ["text Turn the two bottom layers.", "outline tiles down", f"do {su}"]
        out += [f"match {ID[cid]}",
                "text Your cube looks like the picture now.|No red spot is taken. These are the moves.",
                f"do {mv}", "alone"]
        gone = n - left
        if left:
            what = {0: "This cleared the way. Now look again, from Picture 1.", 1: "One more tile is up."}.get(
                gone, f"{gone} more tiles are up.")
            out += [f"text {what}|{tiles_word(left)} still down.", "outline tiles down", "wait 0.5"]
        n = left
    return out + ["", "title Step 2 is done", "text All 8 long tiles are up.|Next, step 3: each long tile to the face of its own colour.",
                  "wait 3", ""]


def one(i):
    """A test scramble after step 1: solved by this tool, and each step looks like its picture."""
    import solve as V
    r = V.Rec(T.make("full", 1, i))
    T.hold_by_centres(r)
    V.beginner(r, ["cross", "corners"], T.yellow_ok)
    steps, st = solve(r.st), r.st
    if steps is None:
        return i, "no picture fits"
    for cid, y, su, mv, _, left in steps:
        if y or su:
            st = M.run(T.join(y, su), st)
        try:
            make.match(dict(state=st), ID[cid])
        except SystemExit as e:
            return i, str(e)
        st = M.run(mv, st, M.BARS, check=True)
    return i, len(steps)


if __name__ == "__main__":
    if "--test" in ARGS:
        import multiprocessing
        with multiprocessing.Pool() as pool:
            got = pool.map(one, range(int(ARGS[-1])), chunksize=4)
        bad = [g for g in got if not isinstance(g[1], int)]
        print(f"{len(got) - len(bad)} of {len(got)} cubes solved; pictures used, at most {max(g[1] for g in got if g not in bad)}")
        print(*bad, sep="\n")
        sys.exit(bool(bad))
    path = os.path.abspath(next((a for a in ARGS if a[0] != "-"), os.path.join(HERE, "my-cube.txt")))
    if "--tiles" in ARGS:
        path, lines = os.path.join(HERE, "tapped-cube.txt"), ARGS[ARGS.index("--tiles") + 1].split(";")
    else:
        lines = open(path, encoding="utf-8").read().splitlines()
    show = "tiles " + "; ".join(read(lines))
    said = io.StringIO()
    try:
        with contextlib.redirect_stdout(said):
            cube = make.start(show)
    except ValueError as e:
        sys.exit(f"{e}. Look at that tile again.")
    if said.getvalue():                    # e.g. two blue tiles left of centre: the cube has one on each side
        sys.exit(said.getvalue().split(";")[0].replace("note: ", "") + ". Look at the tiles of that colour again.")
    if not T.yellow_ok(cube):
        sys.exit("a long tile lies inside the yellow layer: look at the squares again, or finish step 1 first")
    if not T.down(cube):
        sys.exit("all 8 long tiles are up already: go to step 3")
    steps = solve(cube)
    if steps is None:
        sys.exit("no picture of the list fits this cube: the guide has a gap here. Keep my-cube.txt and tell Claude.")
    for i, (cid, y, su, mv, _, left) in enumerate(steps, 1):
        print(f"{i}. Picture {ID[cid].split('-')[0]:3} {T.join(y, su):8} {mv:24} still down: {left}")
    if "--check" not in ARGS:
        out = os.path.splitext(path)[0] + "-step2.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write("\n".join(script(show, steps, len(T.down(cube)))))
        sys.exit(subprocess.call([sys.executable, os.path.join(HERE, "make.py"), out]))
