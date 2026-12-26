"""Plays a video script of whole step 2 cubes on the model, and prints beside every text where the tiles that are down lie then.
For reading a script against the cube: "two tiles lie flat on yellow", "the tile that came down shows in front", "two went up at once".

    python3 tools/bandaged-5x5/step2_script_replay.py SCRIPT.txt [CUBE]      # CUBE: only that cube, for example adv1-3 or 1-R:2

A script is as in tools/bandaged-5x5/video/ (show step2 NAME, cube NAME, do MOVES, text, match, nofit, outline). NAME is a line of
step2_advanced_cubes.txt or the number of a scramble full:1:N with step 1 done; after "cube", the N-th line 1-R of step2_video_cubes.txt.
Each tile keeps its letter (a, b, ...) from the start of its cube to the end; * = it shows in front. "match" and "nofit" say which tile it is
about and why it doesn't fit, and which cases of the same colour do take that tile here; "do" says which tiles went up or came down and, after a case, how many still stand, lie across or lie flat."""
import os
import sys

ARGS, sys.argv = sys.argv[1:], sys.argv[:1]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import step2_video_cases as V  # noqa: E402
M, T = V.M, V.T
CUBES = {ln.split()[0]: ln.split(" ; ")[0].split()[2:] for ln in open(os.path.join(HERE, "step2_advanced_cubes.txt"), encoding="utf-8") if ln[0] != "#"}
VIDEO = {}
for ln in open(os.path.join(HERE, "step2_video_cubes.txt"), encoding="utf-8"):
    if ln[0] != "#":
        VIDEO.setdefault(ln.split()[0], []).append(ln.split(" ; ")[0].split()[2:])
CELL = {M.grid_sticker(f, r, c): f"{f}{r}{c}" for f in "UDFBLR" for r in range(1, 6) for c in range(1, 6)}
SOURCE = {k: next(c for c in check if c.startswith("tile")).split()[1:] for k, _, _, check in V.CASES}


def cell(pos, face):
    return next(n for (p, _), n in CELL.items() if p == pos and n[0] == face)


def lie(st):
    """home -> (how it lies, its two cells, shows in front)."""
    loc, out = M.where(st), {}
    for p, q in M.EDGE_TILES:
        w, x = loc[p], loc[q]
        face = next(n[0] for (pos, _), n in CELL.items() if pos == x)
        a = cell(w, face)
        r, c = a[1], a[2]
        how = {"U": "flat on yellow", "D": "flat on white"}.get(face) or ("UP" if r == "1" else "standing" if r == "5" else "across")
        front = any(pos == w and n[0] == "F" for (pos, _), n in CELL.items())
        out[M.tile_place(p)] = (how, f"{a} {cell(x, face)}", front)
    return out


def say(st, names):
    return "  ".join(f"{names[h]}{'*' if f else ''}: {how} {at}" for h, (how, at, f) in lie(st).items() if how != "UP") or "all up"


def begin(cmd, arg):
    """The cube that a line "show step2 NAME [turns]" or "cube NAME[:n] [turns] [source]" starts with, and its name."""
    name, *turns = [w for w in arg.replace("step2 ", "", 1).split() if w != "source"]
    if cmd == "show" and name not in CUBES:
        return name, M.run(" ".join(turns), V.start(int(name))[0], M.BARS, check=True)
    key, _, n = name.partition(":")
    scr, *moves = CUBES[name] if cmd == "show" else VIDEO[key][int(n or 1) - 1]
    return name, M.run(" ".join(moves + turns), T.make("full", scr.split(":")[1], int(scr.split(":")[2])), M.BARS, check=True)


def fitting(st, cid):
    """The cases of the same colour that take the same tile here."""
    colour = next(c for k, c, _, _ in V.CASES if k == cid)
    return [k for k, c, _, check in V.CASES if c == colour and SOURCE[k] == SOURCE[cid] and not V.why_not(st, check)]


names, st, case, on = {}, None, "", True
for no, ln in enumerate(open(ARGS[0], encoding="utf-8"), 1):
    cmd, _, arg = ln.strip().partition(" ")
    if cmd == "show" and arg.startswith("step2 ") or cmd == "cube":
        name, st = begin(cmd, arg)
        on = len(ARGS) < 2 or ARGS[1] == name
        names = {h: chr(97 + i) for i, h in enumerate([h for h, v in lie(st).items() if v[0] != "UP"] + [h for h, v in lie(st).items() if v[0] == "UP"])}
        case = ""
        print(f"\n=== {name}\n") if on else None
    elif cmd == "show":
        st = None
    if st is None or not on:
        continue
    if cmd in ("match", "nofit"):
        src = " ".join(SOURCE[arg])
        who = next((names[h] for h, v in lie(st).items() if v[1] == src), "?")
        print(f"{no:4}  {cmd} {arg}: tile {who}" + (f"; fails: {', '.join(V.why_not(st, dict((k, c) for k, _, _, c in V.CASES)[arg]))}" if cmd == "nofit" else "") + f"; fits here: {', '.join(fitting(st, arg)) or 'none'}")
        case = arg if cmd == "match" else ""
    elif cmd == "outline" and arg.startswith("tile "):
        print(f"{no:4}  outline {arg[5:]}: tile {next((names[h] for h, v in lie(st).items() if set(v[1].split()) == set(arg.split()[1:])), '?')}")
    elif cmd == "text":
        print(f"{no:4}  \"{arg}\"\n          {say(st, names)}")
    elif cmd == "do":
        old, st = lie(st), M.run(arg, st, M.BARS, check=True)
        new = lie(st)
        ch = [f"{names[h]} went up" for h in new if new[h][0] == "UP" != old[h][0]] + [f"{names[h]} came down" for h in new if old[h][0] == "UP" != new[h][0]]
        print(f"{no:4}  do {arg}" + (f"   >> {', '.join(ch)}" if ch else ""))
        if case:
            hows = [v[0] for v in new.values()]
            print(f"          left: {8 - hows.count('UP')}; standing {hows.count('standing')}, across {hows.count('across')}, "
                  f"flat on white {hows.count('flat on white')}, flat on yellow {hows.count('flat on yellow')}")
        case = ""
