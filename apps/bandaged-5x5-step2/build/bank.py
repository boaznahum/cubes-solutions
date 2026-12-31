"""Makes ../cubes.json, the ready cubes that a reader can choose instead of taking photos.   python3 build/bank.py
Every cube is a real one: scrambled, step 1 done by the guide. Only "All three colours" was not scrambled: it was reached by
legal turns backwards from a scrambled one (all_colours.mjs), and test/bank.mjs plays it forward without a blocked turn. PICKS: name, seed, number, the cases it needs (m = the mirror). Six are
those of the videos "step 2 cases, advanced" (tools/bandaged-5x5/step2_advanced_cubes.txt), the others come from the 34,000 cubes of the
watcher's run on c443c72. Together they use every case, also of steps 3 to 5 (LATER). The app solves them itself, live; test/bank.mjs says when the cases aren't these any more."""
import json, os, sys  # noqa: E401
HERE, ARGS, sys.argv = os.path.dirname(os.path.abspath(__file__)), sys.argv[1:], [sys.argv[0], "1"]
sys.path[:0] = [os.path.join(HERE, "../test"), os.path.join(HERE, "../../../tools/bandaged-5x5")]
import cube_model as C  # noqa: E402  (its names of the squares)
import step2_robot as B  # noqa: E402
M, T = B.M, B.T
PICKS = [
    ("An easy one to start", "w5000", 1874, "6 4m"),
    ("Blue first", "w1000", 1650, "9m 4m 4m"),
    ("Blue first, then a tile that lies across", "w2000", 823, "9 6m 4"),
    ("Blue three times", "w5000", 9601, "9 9 4m 6 9m 6 4m"),
    ("Grey: one up, one down", "w5000", 5117, "4 10m 4 6m"),
    ("Two up at once, then grey", "w2000", 2418, "3m 10 4m 6"),
    ("All three colours: green, blue and grey", "all_colours.json", 1, "8m 9 6m 4 10m 4 6m"),
    ("Six tiles to place, seven different cases", "w5000", 2575, "8m 5m 7 9m 6m 1 4m"),
    ("All eight tiles to place", "w5000", 4132, "6 7m 5 3 9m 5m 3m 2m 2"),
    ("All eight tiles, the long way", "x2000", 3971, "3 1m 6m 4 8 9 9m 6 2 4m"),
    ("The rarest: case 11", "w5000", 8340, "8 11 4 4m 1m"),
    ("All eight tiles, and case 11", "x5000", 2506, "7m 3 6m 7 11 3 4m 2 4m"),
    # of the 34,000: the most cases (10, only 5 cubes need so many) and the most blue ones (3)
    ("The hardest: ten cases, three of them blue", "w2000", 403, "8m 8 9 9 4m 6 9m 6 4m 6"),
]


# cubes on which step 2 (3, 4, 5) is done already, or no step at all: name, seed, number, the last step that is done, the cases of the first step to do
LATER = [
    ("Step 3: one swap, then step 4", "k", 7, 2, "s3-left-front-and-back"),
    ("Step 3: two swaps at once, then two more", "k", 10, 2, "s3-two-swaps s3-left-front-and-back s3-right-front-and-right-face"),
    ("Step 3: four times", "k", 4, 2, "s3-two-swaps s3-left-front-and-left-face s3-left-front-and-back s3-right-front-and-back"),
    ("Step 4: only three pieces", "k", 25, 3, "s4-t-row3-L s4-x-row4-R s4-x-row4-L"),
    ("Step 4: all seven cases", "m", 95, 3, "s4-t-white s4-x-row4-L s4-t-row3-R s4-x-row4-R s4-t-row4 s4-x-white s4-t-row3-L"),
    ("Step 5: a short one", "f", 12, 4, "middle-in middle-in middle-in cross-up swap"),
    ("Step 5: nearly every case", "f", 51, 4, "middle-in middle-in middle-out middle-in middle-in cross-up sides swap places-none places places twist twist"),
    ("Step 6: a short one", "s6", 8, 5, "s6a-right s6a-left s6b-B2 s6b-Bm2 s6b-Am s6b-S s6c-t-row-3 s6c-x-mirror s6c-x s6c-t-row-3-mirror s6c-t-row-2 s6c-t-row-3 s6c-x-mirror s6c-t-row-3 s6c-x-mirror s6c-t-row-3 s6c-t-row-3-mirror s6c-t-row-3-mirror s6c-x s6c-t-row-2"),
    ("Step 6: with two swapped halves", "s6", 59, 5, "s6a-left s6a-left s6a-right s6a-left s6b-A2 s6b-Bm2 s6b-Bm2 s6b-B2 s6a-right s6a-left s6a-right s6a-left s6a-right s6b-Am s6b-B s6b-Am s6b-Sm2 s6c-x s6c-t-row-2 s6c-x s6c-x-mirror s6c-t-row-3 s6c-t-row-2 s6c-t-row-3-mirror s6c-x-mirror s6c-x-mirror s6c-x-mirror s6c-t-row-3 s6c-x s6c-x s6c-t-row-3 s6c-x-mirror"),
    ("From the start: a full scramble", "full", 37, 0, "in FRF in BRB in BRR corner-in corner-in corner-in corner-in corner-in"),
    ("From the start: a long first step", "full", 25, 0, "out UB in FRR in FRF in BLL in DFD corner-out corner-in corner-out corner-in corner-out corner-in corner-out corner-in"),
]


def cube(seed, i, done=1):
    if seed.endswith(".json"):                                      # found by build/all_colours.mjs
        return json.load(open(os.path.join(HERE, seed), encoding="utf-8"))[i]
    run = T.Run(T.make("full", seed, i))
    if not done:                                                    # as it comes from the scramble, only held right: yellow on top
        T.hold_by_centres(run)
    for step in (T.step1, T.step2, T.step3, T.step5a, T.step4)[:done]:      # step5a, step4: the script's names of the guide's steps 4 and 5
        step(run)
    assert not done or T.yellow_ok(run.st), (seed, i)
    face = {k: M.FACE_OF[M.STICKERS[run.st[k]][1]] for k in range(150)}
    return {"colours": "".join("BRGOYW"["FRBLUD".index(face[k])] for k in sorted(C.AT, key=C.AT.get)), "tiles": " ".join("-".join(p.split(" ")) for p in C.pairs(run.st))}


if __name__ == "__main__" and ARGS[:1] == ["grey"]:                  # for build/all_colours.mjs
    import re
    lines = [ln for f in ARGS[1:] for ln in open(f, encoding="utf-8") if ln.startswith("cube ") and "grey" in ln]
    print(json.dumps([cube(*(lambda a: (a[0], int(a[1])))(re.match(r"cube (\w+):(\d+)", ln).groups())) for ln in lines]))
elif __name__ == "__main__" and ARGS[:1] == ["later"]:                # to choose from:  python3 build/bank.py later SEED N 2 (0: full scrambles) | node build/later_cubes.mjs
    for k in range(1, int(ARGS[2]) + 1):
        print(json.dumps({"name": f"{ARGS[1]}:{k}", **cube(ARGS[1], k, int(ARGS[3]))}))
elif __name__ == "__main__":
    # a cube that is there stays as it is: step 1 is the 3x3 guide's, and since its rules changed (2026-12-25) the same seed gives another cube
    have = {c["from"]: c for c in json.load(open(os.path.join(HERE, "../cubes.json"), encoding="utf-8"))}
    out, free = [], (f"c{k:02d}" for k in range(1, 100) if f"c{k:02d}" not in {c["id"] for c in have.values()})      # an id never changes (#219, test/link.mjs)
    for name, seed, i, done, needs in [(*p[:3], 1, p[3]) for p in PICKS] + LATER:
        key = f"{seed}:{i}" + ("" if done == 1 else f" after step {done}" if done else " as scrambled")
        out.append({**(have.get(key) or {"id": next(free), "name": name, "from": key, **cube(seed, i, done)}), "name": name, "needs": needs})
    with open(os.path.join(HERE, "../cubes.json"), "w", encoding="utf-8") as f:
        f.write("[\n" + ",\n".join(json.dumps(c) for c in out) + "\n]\n")
    print(len(out), "cubes written")
