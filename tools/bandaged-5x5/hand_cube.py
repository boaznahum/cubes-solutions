"""A bandaged 5x5 "in the hand", to test the guide as a person would (Boaz, 2026-12-22: "do what the tester was supposed
to do: scramble a cube, reach step 2 and see if you humanly can follow the guide"). The player reads the live page,
looks at pictures of the cube and decides by eye. The tool says nothing the real cube wouldn't: no list of tiles, no
hint which picture fits; a turn that a long tile blocks is refused and the turns before it stay done.

    python3 tools/bandaged-5x5/hand_cube.py DIR new SEED      # scrambled, then step 1 done (yellow on top)
    python3 tools/bandaged-5x5/hand_cube.py DIR photo         # or Boaz's stuck cube of 2026-12-22
    python3 tools/bandaged-5x5/hand_cube.py DIR turn "y Dw"   # turns, whole-cube turns too
    python3 tools/bandaged-5x5/hand_cube.py DIR look          # DIR/look.svg: the cube as held, the same cube seen
                                                              # from behind (turned y2), the bottom (top tipped away)
    python3 tools/bandaged-5x5/hand_cube.py DIR undo          # take back the last "turn"
Then a screenshot: IMG_DIR=DIR NODE_PATH=$(npm root -g) node tools/bandaged-5x5/shot.js DIR look
Every turn is written to DIR/log.txt. Run from anywhere."""
import json
import os
import sys

DIR, CMD, ARG = os.path.abspath(sys.argv[1]), sys.argv[2], " ".join(sys.argv[3:])
sys.argv = sys.argv[:1]
G_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")
os.chdir(G_DIR)
sys.path.insert(0, ".")
import figures as G  # noqa: E402
import model as M  # noqa: E402

os.makedirs(DIR, exist_ok=True)
FILE = os.path.join(DIR, "cube.json")


def load():
    return [tuple(s) for s in json.load(open(FILE))]


def save(hist, line):
    json.dump(hist, open(FILE, "w"))
    open(os.path.join(DIR, "log.txt"), "a").write(line + "\n")
    print(line)


if CMD == "new":
    import solve_test as T
    r = T.Run(T.make("full", ARG, 0))
    T.step1(r)
    open(os.path.join(DIR, "log.txt"), "w").close()
    save([r.st], f"cube {ARG}: scrambled, step 1 done, yellow on top")
elif CMD == "photo":                       # Boaz's stuck cube of 2026-12-22, green in front as in his photo
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import step2_photo_cube as P
    open(os.path.join(DIR, "log.txt"), "w").close()
    save([M.run("y2", P.build(["B12 B22 green", "B44 B54 orange", "L14 L24 orange", "F14 F24 red", "F12 F22 blue",
                               "R12 R22 red", "R14 R24 green", "U21 U22 blue"]))], "Boaz's cube, green in front")
elif CMD == "turn":
    hist = load()
    st, did = hist[-1], []
    for mv in ARG.split():
        if not M.legal(mv, st, M.BARS):
            save(hist + [st], f"turned: {' '.join(did) or '-'}   then {mv} is BLOCKED")
            break
        st = M.run(mv, st)
        did.append(mv)
    else:
        save(hist + [st], f"turned: {ARG}")
elif CMD == "undo":
    hist = load()
    save(hist[:-1], "undone: the last turn")
elif CMD == "look":
    st = load()[-1]
    f = G.Fig(880, 760, "The cube in the hand")
    G.cube(f, st, 215, 215, 38)
    G.cube(f, M.run("y2", st), 650, 215, 38, front=False)
    f.text(215, 18, "as you hold it", 15, True)
    f.text(650, 18, "from behind (back = left half)", 15, True)
    f.text(440, 455, "bottom, top tipped away", 15, True)
    G.bottom(f, st, 310, 480, 52)
    G.OUT = DIR
    f.save("look.svg")
